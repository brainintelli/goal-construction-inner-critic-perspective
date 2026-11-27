"""Build the illustrated edition from perspective.md. Requires Pandoc, python-docx and pdfLaTeX."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import re
import shutil
import subprocess
import zipfile

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'perspective.md'
FIG = re.compile(r'^!\[(.*)\]\((figures/[\w.-]+\.png)\)$')
CAPTION = re.compile(r'^\*\*(Figure|Table) (\d+)\. (.+?)\*\*(.*)$')
CITE = re.compile(r'\[(\d+(?:[–,\-]\d+)*)\]')

AUTHOR_NAMES = [
    'Haoman Chen', 'Qingzu He', 'Fanxuan Chen',
    'Xinyu Chen', 'Yang Liu', 'Jianwei Shuai$^{*}$',
]
AUTHOR_EMAILS = [
    'chenhm@brainintelli', 'heqz@brainintelli',
    'chenfx@brainintelli.com', 'chenxy@brainintelli',
    'liuy@brainintelli',
]
CORRESPONDING_EMAIL = 'research@brainintelli'
AFFILIATION = 'Brainintelli Research Lab, Brainintelli, Shanghai, China'
ADDRESS = 'No. 55 Shuiyun Road, Lin-gang Special Area, China (Shanghai) Pilot Free Trade Zone'


def author_tex():
    names = r' \quad '.join(AUTHOR_NAMES[:3]) + r'\\[-1pt]' + '\n'
    names += r' \quad '.join(AUTHOR_NAMES[3:])
    email_tex = [r'\texttt{' + plain_tex(email) + '}' for email in AUTHOR_EMAILS]
    emails = r' \quad '.join(email_tex[:3]) + r'\\[-1pt]' + '\n\\small ' + r' \quad '.join(email_tex[3:])
    return r'''\begin{tabular}{c}
''' + names + r'''\\[2pt]
\small\textit{''' + plain_tex(AFFILIATION) + r'''}\\[-1pt]
\small ''' + plain_tex(ADDRESS).replace('No. ', r'No.~') + r'''\\[-1pt]
\small ''' + emails + r'''\\[-1pt]
\small $^{*}$Corresponding author: \texttt{''' + plain_tex(CORRESPONDING_EMAIL) + r'''}
\end{tabular}'''


def insert_after(paragraph, text, style=None, alignment=None):
    from docx.text.paragraph import Paragraph
    new_p = OxmlElement('w:p')
    paragraph._p.addnext(new_p)
    new_para = Paragraph(new_p, paragraph._parent)
    if style:
        new_para.style = style
    if alignment is not None:
        new_para.alignment = alignment
    new_para.add_run(text)
    return new_para


def pandoc(executable, data, options):
    return subprocess.run([executable, '-f', 'markdown-implicit_figures+tex_math_single_backslash-smart', *options],
                          cwd=ROOT, input=data, encoding='utf-8', stdout=subprocess.PIPE, check=True).stdout


def plain_tex(value):
    return value.replace('&',r'\&').replace('%',r'\%').replace('–','--')


def citations(text):
    def cite(match):
        nums=[]
        for part in match[1].split(','):
            bounds = re.split(r'[–-]', part)
            nums.extend(range(int(bounds[0]), int(bounds[-1])+1))
        return 'CITESTART'+'N'.join(str(n) for n in nums)+'CITEEND'
    return CITE.sub(cite,text)


def tex_body_ref(match):
    numbers=match[1].split('N')
    return r'\cite{'+','.join('ref'+v for v in numbers)+'}'


def restore_tex(text):
    text=re.sub(r'CITESTART([\dN]+)CITEEND',tex_body_ref,text)
    return re.sub(r'\b(Figure|Table) (\d+)\b',lambda m: m[1]+r'~\ref{'+m[1].lower()+m[2]+'}',text)


def table_tex(block, n, title):
    rows=[[plain_tex(c.strip()) for c in line.strip('|').split('|')] for line in block.splitlines() if '---' not in line]
    assert all(len(row)==3 for row in rows)
    output=[r'\begin{table}[!htb]',r'\centering\small',r'\caption{'+title+r'}\label{table'+n+'}',
            r'\renewcommand{\arraystretch}{1.23}',r'\begin{tabularx}{\linewidth}{@{}p{.18\linewidth}p{.32\linewidth}X@{}}\hline',
            ' & '.join(r'\textbf{'+x+'}' for x in rows[0])+r'\\ \hline']
    output.extend(' & '.join(row)+r'\\[2pt]' for row in rows[1:])
    output.extend([r'\hline\end{tabularx}',r'\end{table}'])
    return '\n'.join(output)


def prepare_tex(md, pandoc_bin):
    body, references = md.split('\n## References\n')
    blocks=body.strip().split('\n\n')
    title=blocks.pop(0)[2:]
    placeholders={}
    out=[]
    first_section=True
    index=0
    while index<len(blocks):
        block=blocks[index]; index+=1
        if block=='## Perspective':
            continue
        if block=='### Abstract':
            out.append('OPENABSTRACT')
            continue
        if block.startswith('### '):
            if first_section:
                out.append('CLOSEABSTRACT')
                first_section=False
            out.append('# '+block[4:])
            continue
        if block.startswith('#### '):
            out.append('## '+block[5:])
            continue
        fig=FIG.match(block)
        if fig:
            cap=CAPTION.match(blocks[index]); index+=1
            _,n,head,tail=cap.groups()
            asset=Path(fig[2]).with_suffix('.pdf').as_posix()
            key='ARTBLOCK'+n+'FIG'
            placement = 'H' if n in {'2','4','5'} else '!htb'
            placeholders[key]='\n'.join([r'\begin{figure}['+placement+']',r'\centering',
                r'\includegraphics[width=\linewidth]{'+asset+'}',r'\caption{\textbf{'+plain_tex(head)+'}'+plain_tex(tail)+r'}\label{figure'+n+'}',r'\end{figure}'])
            out.append(key);continue
        cap=CAPTION.match(block)
        if cap and cap[1]=='Table':
            key='ARTBLOCK'+cap[2]+'TAB'
            placeholders[key]=table_tex(blocks[index],cap[2],plain_tex(cap[3]));index+=1
            out.append(key);continue
        out.append(block.replace('γ',r'\(\gamma\)').replace('ρ',r'\(\rho\)'))
    latex=pandoc(pandoc_bin,citations('\n\n'.join(out)),['-t','latex','--wrap=none'])
    for k,v in placeholders.items():
        assert latex.count(k)==1,k
        latex=latex.replace(k,citations(v))
    latex=restore_tex(latex).replace('OPENABSTRACT',r'\begin{abstract}').replace('CLOSEABSTRACT',r'\end{abstract}')
    bib=[]
    for line in references.strip().splitlines():
        if not line:continue
        m=re.fullmatch(r'(\d+)\. (.+) (https?://\S+)',line)
        n,s,url=m.groups()
        bib.append(r'\bibitem{ref'+n+'} '+plain_tex(s)+r' \url{'+url+'}')
    pre=r'''\documentclass[10pt,letterpaper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,amsmath,amssymb}
\usepackage{graphicx,tabularx,longtable,caption,flafter,float}
\usepackage[margin=1in]{geometry}
\usepackage[hidelinks,unicode]{hyperref}
\urlstyle{same}
\captionsetup{font=small,labelfont=bf,justification=raggedright,singlelinecheck=false}
\setlength{\emergencystretch}{3em}
\setlength{\textfloatsep}{12pt plus 3pt minus 2pt}
\setlength{\intextsep}{12pt plus 3pt minus 2pt}
\renewcommand{\topfraction}{.90}
\renewcommand{\bottomfraction}{.75}
\renewcommand{\textfraction}{.10}
\renewcommand{\floatpagefraction}{.87}
\raggedbottom
'''
    tex=pre+r'\title{\small\textsc{Perspective}\par\medskip\LARGE '+plain_tex(title)+r'}'+'\n'+r'\author{'+author_tex()+r'}'+'\n'+r'\date{}'+'\n'+r'\begin{document}'+'\n'+r'\maketitle'+'\n'+latex+'\n'+r'\begin{thebibliography}{99}'+'\n'+'\n'.join(bib)+'\n'+r'\end{thebibliography}'+'\n'+r'\end{document}'+'\n'
    (ROOT/'perspective.tex').write_text(tex,encoding='utf-8')


def make_word(md, exe):
    body, refs=md.split('\n## References\n')
    title,body=body.split('\n\n',1)
    body=body.replace('## Perspective\n\n','')
    body=re.sub(r'^### ', '# ',body,flags=re.M)
    body=re.sub(r'^#### ', '## ',body,flags=re.M)
    body=re.sub(r'^(!\[.*?\]\(figures/[\w.-]+\.png\))$',r'\1{width=6.45in}',body,flags=re.M)
    refs=re.sub(r'^(\d+)\. ',r'&#91;\1&#93; ',refs,flags=re.M)
    wordpath=ROOT/'perspective.docx'
    pandoc(exe,body+'\n\n# References\n\n'+refs,['-M','title='+title[2:],'-t','docx','-o',str(wordpath)])
    doc=Document(wordpath)
    sec=doc.sections[0]
    sec.page_width=Inches(8.5);sec.page_height=Inches(11)
    sec.left_margin=sec.right_margin=Inches(1.02)
    sec.top_margin=Inches(.85);sec.bottom_margin=Inches(.82)
    for name,size in [('Normal',10.5),('Title',21),('Heading 1',14),('Heading 2',11.5)]:
        style=doc.styles[name];style.font.name='Times New Roman';style.font.size=Pt(size);style.font.color.rgb=RGBColor.from_string('193347' if name!='Normal' else '182027')
    normal=doc.styles['Normal'].paragraph_format
    normal.space_after=Pt(5);normal.line_spacing=1.06
    titlep=next(p for p in doc.paragraphs if p.style.name=='Title')
    titlep.alignment=WD_ALIGN_PARAGRAPH.CENTER
    genre=titlep.insert_paragraph_before('Perspective'); genre.alignment=WD_ALIGN_PARAGRAPH.CENTER; genre.paragraph_format.keep_with_next=True
    author_names = [name.replace('$^{*}', '') for name in AUTHOR_NAMES]
    doc.core_properties.author='; '.join(author_names)
    doc.core_properties.title=title[2:]
    word_author_lines = [
        'Haoman Chen, Qingzu He, Fanxuan Chen',
        'Xinyu Chen, Yang Liu, Jianwei Shuai*',
        AFFILIATION,
        ADDRESS,
        'chenhm@brainintelli, heqz@brainintelli, chenfx@brainintelli.com',
        'chenxy@brainintelli, liuy@brainintelli',
        '* Corresponding author: research@brainintelli',
    ]
    anchor = titlep
    for line in word_author_lines:
        anchor = insert_after(anchor, line, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        anchor.paragraph_format.keep_with_next = True
        anchor.paragraph_format.space_after = Pt(1)
        for run in anchor.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(8.5 if line not in word_author_lines[:2] else 9.5)
            if line.startswith('*'):
                run.italic = True
    footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
    field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');footer._p.append(field)
    for p in doc.paragraphs:
        if p._element.xpath('.//w:drawing'):
            p.alignment=WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next=True;p.paragraph_format.space_before=Pt(8);p.paragraph_format.space_after=Pt(2)
        if p.text.startswith(('Figure ','Table ')) and re.match(r'^(Figure|Table) \d+\.',p.text):
            p.paragraph_format.keep_together=True;p.paragraph_format.keep_with_next=p.text.startswith('Table ')
            p.paragraph_format.space_after=Pt(7)
            for run in p.runs:run.font.size=Pt(9.25)
        if re.match(r'^\[\d+\] ',p.text):
            p.paragraph_format.left_indent=Inches(.27);p.paragraph_format.first_line_indent=Inches(-.27)
            p.paragraph_format.keep_together=True;p.paragraph_format.space_after=Pt(3)
            for run in p.runs:run.font.size=Pt(9)
    for table in doc.tables:
        table.alignment=WD_TABLE_ALIGNMENT.CENTER;table.autofit=False
        for col,sz in zip(table.columns,[1.16,2.18,3.09]):col.width=Inches(sz)
        for i,row in enumerate(table.rows):
            row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
            if i==0:row._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
            for j,cell in enumerate(row.cells):
                cell.width=table.columns[j].width
                cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
                if i%2==0:
                    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'E5EFF0' if i==0 else 'F4F7F7');cell._tc.get_or_add_tcPr().append(sh)
                for p in cell.paragraphs:
                    p.paragraph_format.keep_with_next=i<len(table.rows)-1
                    p.paragraph_format.space_before=Pt(2);p.paragraph_format.space_after=Pt(2);p.paragraph_format.line_spacing=1.0
                    for run in p.runs:run.font.size=Pt(9);run.bold=i==0 or j==0
    doc.save(wordpath)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--pandoc',default='pandoc');p.add_argument('--pdflatex',default='pdflatex')
    args=p.parse_args();md=SRC.read_text(encoding='utf-8')
    prepare_tex(md,args.pandoc)
    make_word(md,args.pandoc)
    figure_paths=[ROOT/Path(m[2]).with_suffix('.pdf') for line in md.splitlines() if (m:=FIG.match(line))]
    with zipfile.ZipFile(ROOT/'arxiv_source.zip','w',zipfile.ZIP_DEFLATED) as z:
        for path in [ROOT/'perspective.tex',*figure_paths]:z.write(path,path.relative_to(ROOT))
    with TemporaryDirectory() as td:
        temp=Path(td)
        with zipfile.ZipFile(ROOT/'arxiv_source.zip') as z:z.extractall(temp)
        for attempt in range(4):
            result=subprocess.run([args.pdflatex,'-interaction=nonstopmode','-halt-on-error','perspective.tex'],cwd=temp,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            if result.returncode:raise RuntimeError(result.stdout[-3600:].decode('utf-8','replace'))
            log=(temp/'perspective.log').read_text(errors='replace')
            if attempt and 'Rerun' not in log and 'undefined references' not in log:break
        if re.search(r'Overfull|LaTeX Warning:|undefined references',log):print('\n'.join(s for s in log.splitlines() if 'Warning:' in s or 'Overfull' in s))
        shutil.copyfile(temp/'perspective.pdf',ROOT/'perspective.pdf')
    with zipfile.ZipFile(ROOT/'editable_figures.zip','w',zipfile.ZIP_DEFLATED) as z:
        for path in sorted((ROOT/'figures').iterdir()):
            if path.suffix in ('.pdf','.svg','.png','.py'):z.write(path,path.relative_to(ROOT))
    print('Built illustrated PDF, editable Word, source bundle and figure archive.')


if __name__=='__main__':main()


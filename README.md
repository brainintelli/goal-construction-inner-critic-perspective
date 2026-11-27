# Give the Evaluator a Body
**Goal Construction and Inner Critics Beyond Objective-Closed Reinforcement Learning**
This repository contains the reproducibility and source materials for the Perspective by Haoman Chen, Qingzu He, Fanxuan Chen, Xinyu Chen, Yang Liu, and Jianwei Shuai (corresponding author), Brainintelli Research Lab, Brainintelli, Shanghai, China.
- Zenodo record: https://zenodo.org/records/24565017
- DOI: https://doi.org/10.5281/zenodo.24565017
- Published version: `perspective.pdf`
## Perspective in one paragraph
The paper argues that canonical reinforcement learning begins after an external objective, criterion, or evaluative interface has been specified well enough for policy optimization. Open-world autonomy adds a prior problem. An agent must construct, compose, and revise the evaluator that determines which outcomes matter. The Perspective distinguishes normative value from a value function, reward from a criterion, and evaluator construction from better reward modelling. It develops a causal definition of an inner critic, a minimal executable model, typed estimands for evaluator causal depth, a matched-budget alignment comparison, and a preregistered MiniGrid pressure test. Neural interfaces are discussed as a conditional information source when behaviourally hidden variables remain necessary. No wetware capability gain is claimed.
## Repository contents
- `perspective.pdf` is the published manuscript.
- `perspective.tex` and `perspective.md` are the LaTeX and Markdown source.
- `editable_figures.zip` contains the editable SVG, PDF, PNG, and plotting sources for all figures.
- `arxiv_source.zip` contains the complete arXiv source bundle.
- `reproducibility_package.zip` contains the executable toy model, benchmark protocol, literature map, validation scripts, and supporting files.
- `build.py`, `README_repro.md`, and `reproducibility_manifest.json` provide build instructions and integrity checks.
## Reproducibility
The build uses Python, Pandoc, and pdfLaTeX. The manuscript build command is:
```powershell
python build.py --pandoc <path-to-pandoc.exe> --pdflatex <path-to-pdflatex.exe>
```
The citation-order check is:
```powershell
python check_cite.py
```
The smoke manifest checks the MiniGrid environment import, reset, and step path. It does not train a policy or report a benchmark effect. The Acrobot kappa estimate remains a preregistered future run.
The package integrity check is:
```powershell
python validate_package.py
```
## Evidence boundary
The accompanying toy simulation is a constructive illustration: under a manually injected criterion signal, criterion-state updates and forecast updates can produce different action rankings while other simulated quantities are held fixed. This simulation is not empirical evidence and does not identify a biological mechanism or establish action-contingent inner-critic causality. LIVE-CAT denotes a proposed digital trajectory proxy rather than a measured neural signal. Neural interfaces are discussed only as a conditional future measurement route. No neural-interface, benchmark, or capability result is reported here.
## Citation
If you use this repository, cite the Zenodo record:

Chen, H., He, Q., Chen, F., Chen, X., Liu, Y., & Shuai, J. (2026). *Give the Evaluator a Body: Goal Construction and Inner Critics Beyond Objective-Closed Reinforcement Learning*. Zenodo. https://doi.org/10.5281/zenodo.24565017
## License
The manuscript and figures are released under `LICENSE` (CC BY 4.0). Code is released under `LICENSE-CODE` (MIT).

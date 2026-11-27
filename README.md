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
- `figures/` contains the editable SVG, PDF, PNG, and plotting sources for all figures.
- `t1_formal/` contains the executable toy model, deterministic simulation outputs, and typed kappa reports.
- `t4_protocol/` contains the complete MiniGrid protocol, preregistration template, smoke manifest, and semi-protocols.
- `t2_literature/` contains the verified bibliography and literature map used for the manuscript.
- `build.py`, `check_cite.py`, `renumber_citations.py`, `package_repro.py`, and `validate_package.py` provide build, citation, packaging, and integrity checks.
- `reproducibility_manifest.json` records SHA-256 hashes for the reproducibility materials.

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

The toy model demonstrates an observable separation under an externally controlled criterion intervention. It does not identify a unique biological mechanism or establish action-contingent inner-critic causality. LIVE-CAT is a digital trajectory proxy. A neural interface is a conditional measurement route that requires incremental information, causal utility, matched controls, and transfer beyond behavioural, synthetic, and replay baselines.

## Citation

If you use this repository, cite the Zenodo record:

> Chen, H., He, Q., Chen, F., Chen, X., Liu, Y., & Shuai, J. (2026). *Give the Evaluator a Body: Goal Construction and Inner Critics Beyond Objective-Closed Reinforcement Learning*. Zenodo. https://doi.org/10.5281/zenodo.24565017

## License

The manuscript and figures are released under `LICENSE` (CC BY 4.0). Code is released under `LICENSE-CODE` (MIT).

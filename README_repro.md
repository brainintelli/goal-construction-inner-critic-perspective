# Reproducibility package

This directory contains the tier-1 Perspective source, editable figures, formal toy model, kappa estimation plan, literature provenance, benchmark protocol and review records.

## Build

Use the locked or verified executables recorded in the run manifest. From this directory run:

PowerShell:

    python build.py --pandoc PATH_TO_PANDOC --pdflatex PATH_TO_PDFLATEX

The build regenerates perspective.tex, perspective.docx, perspective.pdf, arxiv_source.zip and editable_figures.zip. The five figure source scripts can be run independently with a Python environment that includes matplotlib.

## Formal model

Run t1_formal/formal_model.py. It writes the deterministic CSV and PNG outputs used in Appendix A. The fixed seed is 1729. These outputs are simulation results and are not empirical performance data.

## Benchmark smoke test

Run the complete commands in t4_protocol/smoke_manifest.json after installing its locked environment. The smoke test checks import, reset and step for MiniGrid Dynamic Obstacles. It does not train a policy and does not estimate a performance effect.

## Benchmark protocol

The confirmatory protocol is in t4_protocol/protocol_full.md. It requires pre-registration of the final seed table, minimum important difference, standard deviation estimate, stopping thresholds and analysis-script hash. The DoorKey and MultiRoom documents are semi-protocols with their unfinished wrapper smoke checks marked explicitly.

## Evidence boundary

The manuscript separates verified primary literature, preprints, simulations, smoke tests and future experiments. Neural-interface access is conditional on incremental information, causal utility and transfer beyond matched behavioural, synthetic and replay controls.

## Package integrity

After copying or rebuilding the package, run `python validate_package.py`. The script checks every manifest hash and confirms that every manifest entry is present in `reproducibility_package.zip`.

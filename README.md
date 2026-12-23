🚀 A Harmonic Field Model of Consciousness in the Human Brain
Code, Figures, and Reproducible Materials

This repository accompanies the paper:

Lee Smart (2025).
A Harmonic Field Model of Consciousness in the Human Brain.
Independent Researcher, Vibrational Field Dynamics Project.

The paper presents a unified, mathematically grounded account of consciousness based on connectome harmonics, oscillatory gating, and mode-wide integration, resolving the long-standing delta paradox and integrating recent advances in population coding and mixed selectivity (MillerLab, 2024–2025).

This repository contains the full reproducible workflow:

Python scripts for generating all five figures

Synthetic harmonic-mode simulations

Example “brain graph” Laplacians

Consciousness functional evaluation (H_mode, PR, R(t), Ṡ, κ)

LaTeX source for the full manuscript

Optional extensions for real-data examples (EEG/MEG using MNE)

🔬 Reproducibility

All figures in the paper can be reproduced by running:

python figures/generate_figures.py

This single script regenerates all five figures
(`fig1_harmonic_modes.png` ... `fig5_oscillatory_gating.png`)
deterministically in the `figures/` directory.


The scripts require only standard Python scientific libraries:

NumPy

SciPy

Matplotlib

NetworkX

(Optional real-data examples require mne).

🧠 About the Paper

The model formalizes consciousness as a global field configuration across the connectome:

The connectome Laplacian eigenmodes (ψₖ) form the natural harmonic basis.

Dynamics follow modewise second-order oscillators with nonlinear coupling.

Consciousness corresponds to a state with:

high harmonic richness

high mode participation ratio

high phase coherence

positive entropy production

a stable but metastable criticality index

This approach resolves the Delta Paradox by showing that frequency bands do not determine conscious state —
global field configuration and oscillatory gating do.

The framework is substrate-agnostic (biological, artificial, hybrid) and geometry-agnostic (any Laplace-type operator).

📬 Contact

Author: Lee Smart
Independent Researcher
Vibrational Field Dynamics Project

Email:
📧 contact@vibrationalfielddynamics.org

Twitter/X:
🔗 @vfd_org

📄 Citation

If you use this work, please cite:

Smart, L. (2025).
A Harmonic Field Model of Consciousness in the Human Brain.
Vibrational Field Dynamics Project.
https://github.com/vfd-org/harmonic-field-consciousness


(Once an arXiv DOI is available, we can update this block.)

🎯 Goals of This Repository

Enable transparent reproducibility of all figures

Provide a clean scientific baseline for further extensions

Support researchers studying:

connectome harmonics

population coding

mixed selectivity

oscillatory gating

consciousness metrics

large-scale neural dynamics

Offer a foundation for future publications and more advanced models

🔗 License

MIT License — open for academic and scientific use.

⭐ Final Note

This repository represents the “public scientific layer” of a larger ongoing research program exploring harmonic field dynamics and large-scale integrative neuroscience. Contributions, discussions, and collaborations are welcome.

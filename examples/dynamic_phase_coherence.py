#!/usr/bin/env python3
"""
Dynamic phase coherence R(t) and metastability across brain states.

Figure 3 of the paper treats the phase-coherence component R of the
consciousness functional as a static synthetic constant per brain state.
This example instead *simulates* R(t) from the model's own mode dynamics:
under the diagonal approximation, each harmonic mode k behaves as a damped,
stochastically driven oscillator (the paper's linearized approximation is a
multivariate Ornstein-Uhlenbeck process). We integrate those mode amplitudes
directly and compute:

  - R(t)   : Kuramoto-style order parameter over mode phases,
             weighted by instantaneous modal power
  - Var R  : metastability, the temporal variance of R(t), proposed here as
             a dynamical companion to the static R in the functional
  - H_mode, PR : mode entropy and participation ratio, recomputed from the
             simulated power spectra using the same formulas as
             figures/generate_figures.py

The four brain states use the same mode-power target profiles as Figure 2
(wake, NREM unconscious, NREM dreaming, anesthesia). The simulation is
deterministic given the seed.

Requires only: numpy, scipy, matplotlib (plus networkx for the toy graph).

Run with:
    python examples/dynamic_phase_coherence.py
"""

from __future__ import annotations

import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent

plt.rcParams.update({
    "font.size": 10,
    "font.family": "serif",
    "axes.labelsize": 11,
    "axes.titlesize": 12,
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

N_MODES = 20
DT = 0.01
N_STEPS = 20_000          # 200 time units
GAMMA = 0.2               # uniform modal damping (diagonal approximation)
SEED = 42


def toy_graph_eigenvalues(n_nodes: int = 24, seed: int = 42) -> np.ndarray:
    """Laplacian eigenvalues of the paper's toy small-world graph."""
    G = nx.watts_strogatz_graph(n_nodes, k=4, p=0.3, seed=seed)
    A = nx.adjacency_matrix(G).toarray().astype(float)
    L = np.diag(A.sum(axis=1)) - A
    evals = np.linalg.eigvalsh(L)
    return np.sort(evals)[1: N_MODES + 1]  # drop trivial zero mode


def mode_frequencies(eigenvalues: np.ndarray, omega_min: float = 1.0) -> np.ndarray:
    """omega_k = sqrt(lambda_k) with a small offset so all modes oscillate."""
    return np.sqrt(eigenvalues) + omega_min


# Target mode-power profiles, identical in form to figure 2 of the paper.
STATE_TARGETS = {
    "Wake": lambda k: 0.3 + 0.4 * np.exp(-k / 8) + 0.15 * np.random.rand(len(k)),
    "NREM Unconscious": lambda k: np.exp(-k / 2) + 0.03 * np.random.rand(len(k)),
    "NREM Dreaming": lambda k: 0.35 * np.exp(-k / 3)
        + 0.25 * np.exp(-(k - 5) ** 2 / 10) + 0.08 * np.random.rand(len(k)),
    "Anesthesia": lambda k: np.exp(-k / 1.5) + 0.02 * np.random.rand(len(k)),
}
STATE_COLORS = {
    "Wake": "forestgreen",
    "NREM Unconscious": "navy",
    "NREM Dreaming": "purple",
    "Anesthesia": "darkred",
}


def simulate_state(target_power: np.ndarray, omega: np.ndarray, seed: int):
    """
    Integrate complex mode amplitudes da_k = (i*omega_k - gamma) a_k dt
    + sqrt(q_k) dW_k, with noise intensity q_k chosen so the stationary
    power matches the target profile: < |a_k|^2 > = q_k / (2*gamma).
    Returns R(t) time series and time-averaged mode power.
    """
    rng = np.random.default_rng(seed)
    q = 2.0 * GAMMA * target_power            # stationary power = target
    a = np.zeros(len(omega), dtype=complex)

    R_t = np.empty(N_STEPS)
    power_t = np.empty((N_STEPS, len(omega)))

    noise_scale = np.sqrt(q * DT / 2.0)
    for t in range(N_STEPS):
        dW = (rng.standard_normal(len(omega))
              + 1j * rng.standard_normal(len(omega))) * noise_scale
        a = a + (1j * omega - GAMMA) * a * DT + dW
        p = np.abs(a) ** 2
        power_t[t] = p
        w = p / p.sum()
        R_t[t] = np.abs(np.sum(w * np.exp(1j * np.angle(a))))

    return R_t, power_t.mean(axis=0)


def mode_entropy(power: np.ndarray) -> float:
    p = power / power.sum()
    p = p[p > 0]
    return float(-np.sum(p * np.log(p)))


def participation_ratio(power: np.ndarray) -> float:
    p = power / power.sum()
    return float(1.0 / np.sum(p ** 2))


def main() -> None:
    k = np.arange(1, N_MODES + 1)
    omega = mode_frequencies(toy_graph_eigenvalues())

    print("=" * 62)
    print("DYNAMIC PHASE COHERENCE: R(t) AND METASTABILITY BY STATE")
    print("=" * 62)
    print(f"{'State':<18} {'H_mode':>7} {'PR':>6} {'mean R':>8} {'Var R':>9}")
    print("-" * 62)

    results = {}
    for i, (state, target_fn) in enumerate(STATE_TARGETS.items()):
        np.random.seed(SEED)               # same target profile per state
        target = target_fn(k.astype(float))
        target = target / target.sum()
        R_t, mean_power = simulate_state(target, omega, seed=SEED + 1000 * i)
        H = mode_entropy(mean_power)
        PR = participation_ratio(mean_power)
        results[state] = (R_t, mean_power)
        print(f"{state:<18} {H:>7.3f} {PR:>6.2f} {R_t.mean():>8.3f} "
              f"{R_t.var():>9.5f}")

    print("-" * 62)
    print("Note: like the paper's delta-paradox point, mean R alone does not")
    print("order the states; metastability (Var R) and spectral shape (H, PR)")
    print("carry the state information.")

    # Figure: R(t) traces + summaries
    fig, axes = plt.subplots(len(STATE_TARGETS), 1, figsize=(11, 7), sharex=True)
    t = np.arange(N_STEPS) * DT
    for ax, (state, (R_t, _)) in zip(axes, results.items()):
        ax.plot(t, R_t, lw=0.4, color=STATE_COLORS[state], alpha=0.5)
        smooth = np.convolve(R_t, np.ones(200) / 200, mode="same")
        ax.plot(t, smooth, lw=1.5, color=STATE_COLORS[state])
        ax.set_ylabel("R(t)")
        ax.set_title(f"{state}  (mean R={R_t.mean():.3f}, "
                     f"metastability Var R={R_t.var():.5f})", fontsize=10)
        ax.set_ylim(0, 1.05)
    axes[-1].set_xlabel("time")
    fig.suptitle("Simulated phase coherence R(t) per brain state", fontsize=12)
    fig.savefig(OUTPUT_DIR / "fig_dynamic_R.png")
    plt.close(fig)
    print(f"\nSaved: {OUTPUT_DIR / 'fig_dynamic_R.png'}")
    print("=" * 62)


if __name__ == "__main__":
    main()

import math
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "superconductivity"
RESULTS.mkdir(parents=True, exist_ok=True)

CM_TO_K = 1.438776877
MU_STAR = 0.115

def calculate_tc(lam: float, omega_cm: float, mu: float = MU_STAR) -> float:
    if lam <= 0 or omega_cm <= 0:
        raise ValueError("Invalid physical parameters")
    omega_kelvin = omega_cm * CM_TO_K
    denominator = lam - mu * (1.0 + 0.62 * lam)
    if denominator <= 0:
        raise ValueError("Formula outside valid domain")
    exponent = -1.04 * (1.0 + lam) / denominator
    return (omega_kelvin / 1.2) * math.exp(exponent)

if __name__ == "__main__":
    # Table 1 reference values from Profeta et al., Nature Physics 8, 131-134 (2012)
    materials = [
        ("Bulk CaC6", 0.68, 284.3, 11.5),
        ("Mono CaC6", 0.40, 309.9, 1.4),
        ("Bulk LiC6", 0.33, 715.7, 0.9),
        ("Mono LiC6", 0.61, 277.8, 8.1),
    ]

    rows = []
    for name, lam, omega_cm, paper_tc in materials:
        calc_tc = calculate_tc(lam, omega_cm)
        rows.append({
            "Material": name,
            "Lambda": lam,
            "Omega_log_cm-1": omega_cm,
            "Omega_log_K": round(omega_cm * CM_TO_K, 2),
            "Paper_Tc_K": paper_tc,
            "Calculated_Tc_K": round(calc_tc, 2),
            "Abs_Diff_K": round(abs(calc_tc - paper_tc), 2),
        })

    df = pd.DataFrame(rows)
    csv_path = RESULTS / "tc-comparison.csv"
    df.to_csv(csv_path, index=False)
    print(df.to_string(index=False))
    print(f"\nSaved CSV: {csv_path}")

    # Bar chart comparison
    fig, ax = plt.subplots(figsize=(8, 4.8))
    x = range(len(df))
    w = 0.36
    ax.bar([i - w/2 for i in x], df["Paper_Tc_K"], width=w, label="Paper Table 1 $T_c$ (K)", color="#4472c4")
    ax.bar([i + w/2 for i in x], df["Calculated_Tc_K"], width=w, label="Allen-Dynes Python $T_c$ (K)", color="#ed7d31")
    ax.set_xticks(list(x))
    ax.set_xticklabels(df["Material"], fontsize=10)
    ax.set_ylabel("Critical Temperature $T_c$ (K)", fontsize=11)
    ax.set_title("Superconducting Critical Temperature: Paper vs Simplified Allen-Dynes", fontsize=11, fontweight="bold")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    fig_path = RESULTS / "tc-comparison.png"
    fig.savefig(fig_path, dpi=300, bbox_inches="tight")
    print(f"Saved plot: {fig_path}")

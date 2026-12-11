from pathlib import Path
import re
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"
RESULTS = ROOT / "results" / "superconductivity"
RESULTS.mkdir(parents=True, exist_ok=True)

def load_bands_gnu(filepath):
    bands = []
    curr_k, curr_e = [], []
    for line in filepath.read_text().splitlines():
        s = line.strip()
        if not s:
            if curr_k:
                bands.append((np.array(curr_k), np.array(curr_e)))
                curr_k, curr_e = [], []
        else:
            parts = s.split()
            curr_k.append(float(parts[0]))
            curr_e.append(float(parts[1]))
    if curr_k:
        bands.append((np.array(curr_k), np.array(curr_e)))
    return bands

systems = [
    ("bulk-lic6", "Bulk LiC6 (a = 4.29 A, c = 3.66 A)"),
    ("mono-lic6", "Monolayer LiC6 (a = 4.26 A, c = 20.0 A)")
]

fig, axes = plt.subplots(
    2, 2,
    figsize=(11, 8.5),
    sharey=True,
    gridspec_kw={"width_ratios": [3, 1], "wspace": 0.08, "hspace": 0.25}
)

for i, (sys_dir, title) in enumerate(systems):
    folder = BASE / sys_dir
    scf_text = (folder / "scf.out").read_text()
    matches = re.findall(r"the Fermi energy is\s+([-+\d.]+)", scf_text)
    if not matches:
        raise ValueError(f"Fermi energy not found for {sys_dir}")
    ef = float(matches[-1])

    # Band structure (left panel)
    ax_b = axes[i, 0]
    bands = load_bands_gnu(folder / "lic6.bands.dat.gnu")
    for k_vals, e_vals in bands:
        ax_b.plot(k_vals, e_vals - ef, color="#1f4e78", lw=1.2)
    ax_b.axhline(0.0, color="#c00000", ls="--", lw=1.1, label="Fermi Level ($E_F$)")
    ax_b.set_ylim(-4.0, 4.0)
    ax_b.set_ylabel("Energy $E - E_F$ (eV)", fontsize=11)
    ax_b.set_title(title, fontsize=12, fontweight="bold")
    ax_b.grid(True, alpha=0.3)

    # High-symmetry k-point markers from bands_pp.out
    pp_text = (folder / "bands_pp.out").read_text()
    k_ticks = [float(x) for x in re.findall(r"high-symmetry point:.*x coordinate\s+([-+\d.]+)", pp_text)]
    if len(k_ticks) == 4:
        ax_b.set_xticks(k_ticks)
        ax_b.set_xticklabels([r"$\Gamma$", "M", "K", r"$\Gamma$"], fontsize=11)
        for kt in k_ticks:
            ax_b.axvline(kt, color="gray", ls=":", lw=0.9)
    ax_b.set_xlim(bands[0][0][0], bands[0][0][-1])
    if i == 0:
        ax_b.legend(loc="upper right", fontsize=9)

    # DOS (right panel)
    ax_d = axes[i, 1]
    dos_data = np.loadtxt(folder / "lic6.dos.dat", comments="#")
    e_dos = dos_data[:, 0] - ef
    dos_val = dos_data[:, 1]
    ax_d.plot(dos_val, e_dos, color="#2e75b6", lw=1.3)
    ax_d.fill_betweenx(e_dos, 0, dos_val, color="#2e75b6", alpha=0.2)
    ax_d.axhline(0.0, color="#c00000", ls="--", lw=1.1)
    ax_d.set_xlabel("DOS (states/eV)", fontsize=10)
    ax_d.set_xlim(0, max(dos_val[(e_dos >= -4.0) & (e_dos <= 4.0)]) * 1.15)
    ax_d.grid(True, alpha=0.3)

out_png = RESULTS / "lic6-band-dos.png"
fig.savefig(out_png, dpi=300, bbox_inches="tight")
print(f"Saved band+DOS plot: {out_png}")

# Bulk LiC6

- **Structure:** Periodic 3D AA-stacked $\sqrt{3}\times\sqrt{3}\;R30^\circ$ supercell (6 C + 1 Li at hollow site), $a = 4.29\text{ \AA}$, $h = 1.83\text{ \AA}$, $c = 2h = 3.66\text{ \AA}$.
- **Independent QE DFT Output:**
  - SCF converged in 7 iterations (`ecutwfc = 65 Ry`, LDA norm-conserving `C.pz-hgh.UPF`, `Li.pz-hgh.UPF`).
  - Fermi energy: $E_F = 8.3479\text{ eV}$.
  - Strong vertical quantum confinement keeps the [[interlayer-state]] above $E_F$ (unoccupied).
- **Literature Reference (Table 1, DOI: 10.1038/nphys2181):** $\lambda = 0.33$, $\omega_{\log} = 715.7\text{ cm}^{-1}$, $T_c = 0.9\text{ K}$ (Python Allen–Dynes reproduction: $0.63\text{ K}$).

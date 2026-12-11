# Monolayer LiC6

- **Structure:** Single graphene layer with Li at hollow site ($h = 1.83\text{ \AA}$), $a = 4.26\text{ \AA}$, vacuum cell height $c = 20.0\text{ \AA}$.
- **Independent QE DFT Output:**
  - SCF converged in 16 iterations (`ecutwfc = 65 Ry`, LDA norm-conserving pseudopotentials).
  - Fermi energy: $E_F = -1.0870\text{ eV}$.
  - Reduced quantum confinement lowers the [[interlayer-state]] so that it crosses $E_F$ near $\Gamma$, enhancing $N(E_F)$ and coupling to [[phonon]] modes.
- **Literature Reference (Table 1, DOI: 10.1038/nphys2181):** $\lambda = 0.61$, $\omega_{\log} = 277.8\text{ cm}^{-1}$, $T_c = 8.1\text{ K}$ (Python Allen–Dynes reproduction: $8.17\text{ K}$).

# Research Results Summary

1. **Independent DFT Calculations (Quantum ESPRESSO):**
   - Bulk $\text{LiC}_6$ SCF: Converged (7 iters), $E_F = 8.3479\text{ eV}$.
   - Monolayer $\text{LiC}_6$ SCF: Converged (16 iters), $E_F = -1.0870\text{ eV}$.
   - Band structures, orbital projections (`projwfc.x`), and dense-grid DOS (`dos.x`) plotted in `results/superconductivity/lic6-band-dos.png`.
2. **Numerical Reproduction (Allen–Dynes):**
   - Monolayer $\text{LiC}_6$: $8.17\text{ K}$ vs. Paper $8.1\text{ K}$ ($|\Delta T_c| = 0.07\text{ K}$).
   - Bulk $\text{LiC}_6$: $0.63\text{ K}$ vs. Paper $0.9\text{ K}$ ($|\Delta T_c| = 0.27\text{ K}$).
3. **Not Calculated Independently:** Full DFPT phonon dispersion and $\alpha^2 F(\omega)$ integrals (marked explicitly as literature inputs).

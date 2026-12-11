# Allen-Dynes Formula

$$T_c = \frac{\omega_{\log}}{1.2} \exp\left[-\frac{1.04(1 + \lambda)}{\lambda - \mu^*(1 + 0.62\lambda)}\right]$$

- **Parameters:** $\mu^* = 0.115$ (Coulomb pseudopotential), $1\text{ cm}^{-1} = 1.438776877\text{ K}$.
- **Implementation:** `scripts/calculate_tc.py` and verified by `tests/test_tc.py` (`3 passed`).

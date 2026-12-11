from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "runs" / "superconductivity"

# 6 нүүрстөрөгчийн атомын фракц координат (sqrt(3) x sqrt(3) R30 нэгж үүр)
CARBON = [
    (1/3, 0.0),
    (1/3, 1/3),
    (0.0, 1/3),
    (2/3, 0.0),
    (2/3, 2/3),
    (0.0, 2/3),
]

def make_input(calc, a, c, h, grid, is_bands=False):
    z_c = 0.5
    z_li = (z_c + h / c) % 1.0
    
    positions = "".join(
        f"  C  {x:.10f}  {y:.10f}  {z_c:.10f}\n"
        for x, y in CARBON
    )
    positions += f"  Li 0.0000000000  0.0000000000  {z_li:.10f}\n"

    if is_bands:
        kpoints_block = """K_POINTS {crystal_b}
4
  0.0000000000  0.0000000000  0.0000000000  30  ! Gamma
  0.5000000000  0.0000000000  0.0000000000  20  ! M
  0.3333333333  0.3333333333  0.0000000000  30  ! K
  0.0000000000  0.0000000000  0.0000000000   1  ! Gamma
"""
    else:
        kpoints_block = f"""K_POINTS {{automatic}}
  {grid[0]} {grid[1]} {grid[2]} 0 0 0
"""

    nbnd_line = "  nbnd = 28,\n" if calc in ("bands", "nscf") else ""
    occ_line = "  occupations = 'tetrahedra',\n" if calc == "nscf" else "  occupations = 'smearing',\n  smearing = 'mv',\n  degauss = 0.02,\n"

    return f"""&CONTROL
  calculation = '{calc}',
  prefix = 'lic6',
  outdir = './tmp',
  pseudo_dir = '../pseudo',
  verbosity = 'high',
/
&SYSTEM
  ibrav = 4,
  a = {a:.10f},
  c = {c:.10f},
  nat = 7,
  ntyp = 2,
  ecutwfc = 65.0,
  ecutrho = 260.0,
{nbnd_line}{occ_line}/
&ELECTRONS
  conv_thr = 1.0d-8,
  mixing_beta = 0.7,
/
ATOMIC_SPECIES
  C  12.011  C.pz-hgh.UPF
  Li  6.940  Li.pz-hgh.UPF
ATOMIC_POSITIONS {{crystal}}
{positions}{kpoints_block}"""

def prepare(name, a, c, h, scf_grid, nscf_grid):
    folder = BASE / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "tmp").mkdir(exist_ok=True)

    (folder / "scf.in").write_text(make_input("scf", a, c, h, scf_grid), encoding="utf-8")
    (folder / "bands.in").write_text(make_input("bands", a, c, h, scf_grid, is_bands=True), encoding="utf-8")
    (folder / "nscf.in").write_text(make_input("nscf", a, c, h, nscf_grid), encoding="utf-8")

    bands_pp = """&BANDS
  prefix = 'lic6',
  outdir = './tmp',
  filband = 'lic6.bands.dat',
/
"""
    (folder / "bands_pp.in").write_text(bands_pp, encoding="utf-8")

    dos_in = """&DOS
  prefix = 'lic6',
  outdir = './tmp',
  fildos = 'lic6.dos.dat',
  DeltaE = 0.02,
/
"""
    (folder / "dos.in").write_text(dos_in, encoding="utf-8")
    print(f"Prepared: {folder}")

if __name__ == "__main__":
    # Bulk LiC6: a = 4.29 A, h = 1.83 A, c = 2*h = 3.66 A
    prepare("bulk-lic6", a=4.29, c=3.66, h=1.83, scf_grid=(12, 12, 10), nscf_grid=(18, 18, 14))
    # Monolayer LiC6: a = 4.26 A, h = 1.83 A, c = 20.0 A (vacuum)
    prepare("mono-lic6", a=4.26, c=20.0, h=1.83, scf_grid=(14, 14, 1), nscf_grid=(24, 24, 1))

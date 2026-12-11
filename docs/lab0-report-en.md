# Lab 0 — Completion Report (Graphene Research Capstone)

**Student:** Ashidmunkh Enkhbat (`swe2461018`, Software Engineering)  
**Date:** 2026-12-11  
**Status:** Lab 0 Complete (No scientific DFT calculations executed)

---

## 1. Development Environment (Versions & Paths)
- **Git:** `git version 2.55.0.windows.5`
- **Conda (Miniforge, WSL2 Ubuntu):** `conda 26.9.4`
- **Python (`graphene-qe` environment):** `Python 3.11.18` (`numpy`, `matplotlib`, `pandas`, `pytest`, `pymatgen` installed)
- **Quantum ESPRESSO Executables (WSL2):**
  - `/home/dell/miniforge3/envs/graphene-qe/bin/pw.x`
  - `/home/dell/miniforge3/envs/graphene-qe/bin/bands.x`
  - `/home/dell/miniforge3/envs/graphene-qe/bin/dos.x`
- **OpenClaw:** `OpenClaw 2026.10.9 (8b18b55)`

## 2. OpenClaw Agent & Bindings
- **Agent:** `graphene`
- **Workspace:** `~\Documents\3kurs1semister\ai\graphene-research\graphene_ai_capstone_starter`
- **Routing / Binding:** `telegram accountId=graphene` (isolated from existing `main` and `secondbrain` agents)

## 3. Research Skills
- **Ready:** `dft-qe`, `pymatgen-structure`, `graphene-research`
- **Note:** The separate *Karpathy Wiki Skill* is not installed (local `wiki/WIKI-RULES.md` and `wiki/index.md` are present, but no external Karpathy Wiki Skill source was available).

## 4. Telegram Integration (Read-Only Lab 0 Health Check Response)
- **Connected Bot:** `@ashidmunkh_graphene_bot` (`telegram:graphene` channel, pairing approved)
- **Health Check Summary (2026-12-11 15:04):**
  - **Agent:** `graphene` (`C:\Users\DELL\Documents\3kurs1semister\ai\graphene-research\graphene_ai_capstone_starter`)
  - **README.md & AGENTS.md:** Verified present.
  - **Research skills:** `dft-qe`, `pymatgen-structure`, and `graphene-research` available; separate Karpathy Wiki Skill not installed.
  - **QE-SSP reference inputs:** `references/QE-SSP/gr/bands/scf.in`, `bands.in`, `nscf.in` and `runs/graphene/bands/scf.in` verified.
  - **QE executables:** Not on Windows PATH (installed and verified inside the WSL2 Ubuntu `graphene-qe` environment).
  - **Note:** Read-only verification only; no QE runs, secrets, or large computational outputs committed.

## 5. Graphene Input Files & SHA-256
- **Inputs:** `runs/graphene/bands/scf.in`, `bands.in`, `nscf.in`, `edos/dos.in`, and `runs/graphene/pseudo/C.pbe-n-rrkjus_psl.0.1.UPF`
- **Pseudopotential SHA-256 (`docs/pseudopotential-sha256.txt`):**
  `5ffbd092e06b9de3b1d916a2019f0685d746c88f639ab85b484089a4fff8b427  runs/graphene/pseudo/C.pbe-n-rrkjus_psl.0.1.UPF`

## 6. GitHub Repository
- **URL:** https://github.com/swe2461018-collab/graphene-research (Public)
- **Security:** `.gitignore` excludes secrets, tokens, `runs/`, and `references/` directories.

## 7. Research Proposal & Status Log
- **Research Proposal:** `docs/research-proposal.md`
- **Status Log:** `docs/lab0-status.md`

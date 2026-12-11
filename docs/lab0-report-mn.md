# Lab 0 — Гүйцэтгэлийн Тайлан (Graphene Research Capstone)

**Оюутан:** Ashidmunkh Enkhbat (`swe2461018`, Программ хангамж)  
**Огноо:** 2026-12-11  
**Төлөв:** Lab 0 бүрэн дууссан (Шинжлэх ухааны тооцоолол ажиллуулаагүй)

---

## 1. Хөгжүүлэлтийн орчин (Хувилбар ба Зам)
- **Git:** `git version 2.55.0.windows.5`
- **Conda (Miniforge, WSL2 Ubuntu):** `conda 26.9.4`
- **Python (`graphene-qe` орчин):** `Python 3.11.18` (`numpy`, `matplotlib`, `pandas`, `pytest`, `pymatgen` сангууд суусан)
- **Quantum ESPRESSO гүйцэтгэх файлууд (WSL2):**
  - `/home/dell/miniforge3/envs/graphene-qe/bin/pw.x`
  - `/home/dell/miniforge3/envs/graphene-qe/bin/bands.x`
  - `/home/dell/miniforge3/envs/graphene-qe/bin/dos.x`
- **OpenClaw:** `OpenClaw 2026.10.9 (8b18b55)`

## 2. OpenClaw Агент ба Bindings
- **Агент:** `graphene`
- **Workspace:** `~\Documents\3kurs1semister\ai\graphene-research\graphene_ai_capstone_starter`
- **Routing / Binding:** `telegram accountId=graphene` (өмнөх `main` болон `secondbrain` агентуудад нөлөөлөхгүйгээр тусад нь тохируулсан)

## 3. Судалгааны Skills
- **Бэлэн (`ready`):** `dft-qe`, `pymatgen-structure`, `graphene-research`
- **Тэмдэглэл:** *Karpathy Wiki Skill* тусдаа суулгагдаагүй байна (төслийн локал `wiki/WIKI-RULES.md` болон `wiki/index.md` файлууд бэлэн, тусдаа skill-ийн эх сурвалж тодорхойгүй тул дутуу гэж тэмдэглэсэн).

## 4. Telegram Харилцаа (Read-Only Lab 0 Health Check хариу)
- **Холбогдсон бот:** `@ashidmunkh_graphene_bot` (`telegram:graphene` суваг, pairing баталгаажсан)
- **Ботын хариу (2026-12-11 15:04):**
  - **Agent:** `graphene` (`C:\Users\DELL\Documents\3kurs1semister\ai\graphene-research\graphene_ai_capstone_starter`)
  - **README.md & AGENTS.md:** Хоёулаа бэлэн байгаа.
  - **Research skills:** `dft-qe`, `pymatgen-structure`, `graphene-research` идэвхтэй. *Karpathy Wiki Skill* тусдаа суулгагдаагүй.
  - **QE-SSP reference inputs:** `references/QE-SSP/gr/bands/scf.in`, `bands.in`, `nscf.in` болон `runs/graphene/bands/scf.in` бэлэн.
  - **QE executables:** Windows PATH дээр байхгүй (WSL2 Ubuntu-ийн `graphene-qe` орчинд суусан).
  - **Note:** Lab 0-д ямар ч QE тооцоолол ажиллуулаагүй, нууц файл болон тооцооллын өгөгдлийг GitHub-д оруулаагүй.

## 5. Графены Оролтын Файлууд ба SHA-256
- **Оролтууд:** `runs/graphene/bands/scf.in`, `bands.in`, `nscf.in`, `edos/dos.in`, болон `runs/graphene/pseudo/C.pbe-n-rrkjus_psl.0.1.UPF`
- **Pseudopotential SHA-256 (`docs/pseudopotential-sha256.txt`):**
  `5ffbd092e06b9de3b1d916a2019f0685d746c88f639ab85b484089a4fff8b427  runs/graphene/pseudo/C.pbe-n-rrkjus_psl.0.1.UPF`

## 6. GitHub Repository
- **URL:** https://github.com/swe2461018-collab/graphene-research (Public)
- **Аюулгүй байдал:** `.gitignore` файлаар нууц түлхүүрүүд, `runs/`, болон `references/` хавтаснууд хасагдсан.

## 7. Судалгааны Санал ба Явцын Бүртгэл
- **Судалгааны санал:** `docs/research-proposal.md`
- **Явцын бүртгэл:** `docs/lab0-status.md`

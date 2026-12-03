# YM Continuum Architecture v2 (`ARR-2026-1P88SB34HC8V492J` v2)

Companion verification repository for:

> **Projective-Limit $C^*$-Algebras, Finite-Temperature Transfer-Matrix Gap Extraction, Gaussian Perimeter Obstructions, and a Unified Diagonal Continuum Architecture for $\mathrm{SU}(N_c)$ Lattice Yang--Mills Theory**  
> Lluis Eriksson (Independent Researcher, Östersund, Sweden) — AIRR record `ARR-2026-1P88SB34HC8V492J` v2 (superseding v1 / `ai.viXra:2602.0063` v3).

## Verification Layers

1. **Layer 1 — Standalone Lean 4.36.0 (`lean/YMContinuumArchitecture.lean`):**
   - **28/28 machine-checked theorems** compiled under `lean -DwarningAsError=true` with zero `sorry`, zero `native_decide`, and zero custom axioms.
   - Axiom audit (`lean/AuditAxioms.lean`): 4 zero-axiom theorems, 10 `[propext, Quot.sound]` / `[propext]` theorems, 14 standard `[propext, Classical.choice, Quot.sound]` theorems.
2. **Layer 2 — AST-Audited Zero-Float Rational Verifier (`scripts/verify_ym_continuum_v2.py`):**
   - Pure Python stdlib (`int`, `fractions.Fraction`), verified `ZERO_FLOAT_AST_CLEAN` (0 violations).
   - Reproduces all 5 verification blocks and outputs deterministic digest `master_sha256: bffe795355ff62e9f70c8a8ce4a9dbaca5523cc8d01bd7789c7aef36219079c9`.

## Quick Reproduction

```bash
python scripts/verify_ym_continuum_v2.py
pytest -v tests/test_ym_continuum_v2.py
lean -DwarningAsError=true -o lean/YMContinuumArchitecture.olean lean/YMContinuumArchitecture.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
```

## Licenses

- Code and Lean 4 formalization: **MIT License** (`LICENSE`).
- Manuscript PDF/LaTeX: **CC-BY-4.0**.
- Metadata: **CC0-1.0**.

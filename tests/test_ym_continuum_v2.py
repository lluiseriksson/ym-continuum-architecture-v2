import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_zero_float_verifier_and_certificate() -> None:
    script = ROOT / "scripts" / "verify_ym_continuum_v2.py"
    proc = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, check=True)
    assert "ZERO_FLOAT_AST_CLEAN" in proc.stdout
    cert_path = ROOT / "results" / "verification_certificate.json"
    assert cert_path.is_file()
    cert = json.loads(cert_path.read_text(encoding="utf-8"))
    assert cert["ast_audit"]["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert cert["ast_audit"]["violations"] == 0
    assert cert["block_a_projective_cstar_creutz"]["su2_nonabelian_dyadic_gauge_covariance"] is True
    assert cert["block_a_projective_cstar_creutz"]["creutz_perimeter_corner_cancellation_cases"] == 128
    assert cert["block_b_thermal_trace_cosh_anisotropy"]["cosh_gap_exact"] == "13/12"
    assert cert["block_b_thermal_trace_cosh_anisotropy"]["cosh_ratios_monotone_decreasing"] is True
    assert cert["block_b_thermal_trace_cosh_anisotropy"]["hypercubic_4d_l2_sq_over_linf_sq_max"] == "4"
    assert cert["block_c_diagonal_window_corridor"]["su3_diagonal_alpha_1_verified_k0_to_25"] is True
    assert cert["block_d_gaussian_flux_dichotomy"]["strictly_below_4"] is True
    assert cert["block_d_gaussian_flux_dichotomy"]["d2_vs_d4_separation_verified"] is True
    assert cert["block_e_2d_closure_vs_4d_harmonic"]["su_nc_2d_sigma_over_g2"]["SU(2)"] == "3/8"
    assert cert["block_e_2d_closure_vs_4d_harmonic"]["su_nc_2d_sigma_over_g2"]["SU(3)"] == "2/3"
    assert cert["block_e_2d_closure_vs_4d_harmonic"]["geometric_4inv_verified_n0_to_14"] is True
    assert len(cert["master_sha256"]) == 64


def test_lean_source_has_no_sorry_or_custom_axioms() -> None:
    lean_src = (ROOT / "lean" / "YMContinuumArchitecture.lean").read_text(encoding="utf-8")
    for forbidden in ("sorry", "admit", "axiom ", "native_decide"):
        assert forbidden not in lean_src, f"Forbidden token {forbidden!r} found in Lean source"

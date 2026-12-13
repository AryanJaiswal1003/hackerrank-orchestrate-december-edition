from evaluation.complex_diagnostics import run_complex_diagnostics


def test_representative_complex_constraint_diagnostics_pass():
    result = run_complex_diagnostics()
    assert all(result.values()), result

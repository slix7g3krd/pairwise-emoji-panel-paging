import pytest
import mobile.emojipanel as mod

CASES = [
    ("emp_first_local", (1,)),
    ("emp_result_owner", (1,)),
    ("emp_recent_dedupe", (1,)),
    ("emp_height_remain", (1,)),
    ("emp_preview_dispose", (1,)),
    ("emp_keyboard_sync", (1,)),
    ("load_emojipanel", (1,)),
    ("build_emojipanel", (1,)),
    ("render_emojipanel", (1,)),
    ("validate_emojipanel", (1,)),
    ("metrics_emojipanel", (1,)),
    ("audit_emojipanel", (1,)),
    ("fallback_emojipanel", (1,)),
    ("determinism_emojipanel", (1,)),
    ("replay_emojipanel", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None

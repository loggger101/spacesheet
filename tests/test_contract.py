"""What the worksheet takes from economicspace, held to the list kept there.

economicspace's `verify_docs.py` check 18 resolves every name on its
`WORKSHEET_READS`, so a rename there fails there.  That only protects this
repository while the list is what the scripts really read, which is what these
tests say, in both directions.
"""
import ast
import os
import pathlib

import pytest

import roots
import worked_calculation as W

HERE = pathlib.Path(roots.HERE)
READERS = ("worked_calculation.py", "worked_calculation_doc.py", "verification_sheet.py")


def reads(module, sources=None):
    """Every attribute the scripts take from `module`, under any name they
    import it by, and every name they import out of it."""
    found = set()
    for text in sources or [(HERE / n).read_text(encoding="utf-8") for n in READERS]:
        tree = ast.parse(text)
        aliases = {a.asname or a.name for node in ast.walk(tree)
                   if isinstance(node, ast.Import)
                   for a in node.names if a.name == module}
        for node in ast.walk(tree):
            if (isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name)
                    and node.value.id in aliases):
                found.add(node.attr)
            if isinstance(node, ast.ImportFrom) and node.module == module:
                found |= {a.name for a in node.names}
    return found


def contract(path=None):
    """economicspace's `WORKSHEET_READS`, read without running the file."""
    path = path or os.path.join(roots.MODEL, "verify_docs.py")
    with open(path, encoding="utf-8") as handle:
        tree = ast.parse(handle.read())
    for node in tree.body:
        target = (node.target if isinstance(node, ast.AnnAssign) else
                  node.targets[0] if isinstance(node, ast.Assign) else None)
        if getattr(target, "id", None) == "WORKSHEET_READS":
            return ast.literal_eval(node.value)
    raise AssertionError("%s has no WORKSHEET_READS: this checkout is older "
                         "than the list, or has dropped it" % path)


@pytest.mark.parametrize("module", ["master", "ui_meta"])
def test_the_contract_is_what_is_read(module):
    """No name read and unlisted, and none listed and unread."""
    listed, read = set(contract()[module]), reads(module)
    assert read
    assert read - listed == set(), "read here and not on economicspace's list"
    assert listed - read == set(), "on economicspace's list and not read here"


def test_the_contract_names_no_other_module():
    """A key added there that nothing here checks would be a claim unread."""
    assert set(contract()) == {"master", "ui_meta"}


def test_an_absent_contract_fails(tmp_path):
    """A checkout without the list is an error and never a skip."""
    old = tmp_path / "verify_docs.py"
    old.write_text("OTHER = {}\n")
    with pytest.raises(AssertionError, match="no WORKSHEET_READS"):
        contract(str(old))


def test_reads_follows_an_alias():
    """`import master as _m` is still master."""
    assert reads("master", ["import master as _m\n_m.X\nmaster.Y\nm.Z\n"]) == {"X"}
    assert reads("master", ["from master import Q\n"]) == {"Q"}


def test_every_borrow_is_registered():
    """What the derivation borrows from the model is on `BORROWED`, and every
    row there is still borrowed.  Was economicspace's verify_docs check 16."""
    borrows, findings = W.model_borrows(str(HERE / "worked_calculation.py"))
    assert borrows
    assert findings == []


def test_every_constant_cited_in_calc_is_there():
    """The page cites a constant where calc assigns it, by name; a renamed one
    would quietly be cited here instead, as a value an older calc used."""
    import verification_sheet as V
    calc = V.model_module()
    missing = [n for n in V.MODEL_CONSTANTS.values() if not hasattr(calc, n)]
    assert missing == []

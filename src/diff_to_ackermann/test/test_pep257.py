import pytest
from ament_pep257.main import main


@pytest.mark.pep257
@pytest.mark.linter
def test_pep257():
    """Test source code for PEP 257 docstring compliance."""
    rc = main(argv=[])
    assert rc == 0, 'Found docstring style errors / warnings'

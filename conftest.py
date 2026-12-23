import sys

import pytest


def pytest_collectstart(collector):
    """Every folder has its own solution.py, so point `import solution` at the right one."""
    if isinstance(collector, pytest.Module):
        folder = str(collector.path.parent)
        sys.modules.pop("solution", None)
        sys.path[:] = [folder, *(path for path in sys.path if path != folder)]

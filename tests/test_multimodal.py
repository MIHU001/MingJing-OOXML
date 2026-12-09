import runpy
import sys
from types import SimpleNamespace
from unittest.mock import patch

import pytest


@pytest.mark.parametrize(
    ("has_cuda", "expected"),
    [(None, "cpu"), (False, "cpu"), (True, "cuda")],
    ids=["torch-missing", "cpu-only", "cuda-available"],
)
def test_device_selection(has_cuda, expected):
    torch_stub = None
    if has_cuda is not None:
        torch_stub = SimpleNamespace(cuda=SimpleNamespace(is_available=lambda: has_cuda))
    with patch.dict(sys.modules, {"torch": torch_stub}):
        config = runpy.run_module("src.config")
    assert config["DEVICE"] == expected

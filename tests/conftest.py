"""Load the standalone scripts in tools/ as modules (their file names have hyphens)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

TOOLS = Path(__file__).resolve().parents[1] / "tools"


def load(name: str) -> ModuleType:
    module_name = name.replace("-", "_")
    spec = importlib.util.spec_from_file_location(module_name, TOOLS / f"{name}.py")
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module  # dataclasses look the module up while it loads
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="session")
def check_preset() -> ModuleType:
    return load("check-preset")


@pytest.fixture(scope="session")
def render_recipe() -> ModuleType:
    return load("render-recipe")


@pytest.fixture(scope="session")
def reflow_markdown() -> ModuleType:
    return load("reflow-markdown")

"""pytest plugin (loaded via ``-p root_is_plugin`` in pytest.ini). The repo root is the Hermes plugin, so
it holds an ``__init__.py`` with relative imports; pytest would collect the root as a Package and import
that file standalone. Collect the root as a plain directory instead; tests/conftest.py loads the plugin
as ``teams_threads``. Must be a ``-p`` plugin: a root conftest.py cannot override how the root is collected."""
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def pytest_collect_directory(path, parent):
    if path == ROOT:
        return pytest.Dir.from_parent(parent, path=path)
    return None

import pytest
from pathlib import Path
from octatree.core.validate_path import validate_path

def test_validate_path(tmp_path):
    project_directory = tmp_path / "my_project"
    project_directory.mkdir()

    result = validate_path(str(project_directory))

    assert project_directory == result

def test_validate_path_with_point(tmp_path, monkeypatch):
    project_directory = tmp_path / "my_project"
    project_directory.mkdir()
    monkeypatch.chdir(project_directory)

    result = validate_path(".")

    assert result == project_directory
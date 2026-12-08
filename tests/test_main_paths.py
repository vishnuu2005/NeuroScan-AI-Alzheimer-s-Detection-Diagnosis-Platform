"""
Tests verifying main.py resolves project directories dynamically without hardcoded D: paths.
"""
import os
import py_compile


def test_main_py_compiles_without_hardcoded_drive_paths():
    py_compile.compile("main.py", doraise=True)
    content = open("main.py", "r", encoding="utf-8").read()
    assert "D:/AlzeigmersChatBot" not in content
    assert "NEUROSCAN_BASE_DIR" in content
    assert os.path.isfile("main.py")

#!/bin/bash
# Rebuild Documents/Thesis/luanvan.txt from the v2 parts, renumber the references, and run the consistency check.
# Run from the repository root in Git Bash:  bash tools/rebuild_thesis_v2.sh
PY=C:/Users/Admin/anaconda3/python.exe
$PY -I -X utf8 tools/build_thesis_v2.py && $PY -I -X utf8 tools/renumber_thesis_refs.py | tail -3

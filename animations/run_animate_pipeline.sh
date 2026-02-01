#!/usr/bin/env bash
set -euo pipefail

# Resolve the Python script from Bazel runfiles or co-located path
if [[ -n "${RUNFILES_DIR:-}" ]]; then
    PYTHON_SCRIPT="${RUNFILES_DIR}/tp_81/animations/animate_pipeline.py"
else
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    PYTHON_SCRIPT="${SCRIPT_DIR}/animate_pipeline.py"
fi

blender --background --python "${PYTHON_SCRIPT}" -- "$@"

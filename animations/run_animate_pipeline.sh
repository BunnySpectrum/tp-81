#!/usr/bin/env bash
set -euo pipefail

# Resolve the Python script from Bazel runfiles
RUNFILES_DIR="${RUNFILES_DIR:-${BASH_SOURCE[0]}.runfiles}"
PYTHON_SCRIPT="${RUNFILES_DIR}/_main/animations/animate_pipeline.py"

# Separate --background (Blender flag) from script args
BLENDER_ARGS=()
SCRIPT_ARGS=()
for arg in "$@"; do
    if [[ "$arg" == "--background" ]]; then
        BLENDER_ARGS+=("--background")
    else
        SCRIPT_ARGS+=("$arg")
    fi
done

blender "${BLENDER_ARGS[@]+"${BLENDER_ARGS[@]}"}" --python "${PYTHON_SCRIPT}" -- "${SCRIPT_ARGS[@]+"${SCRIPT_ARGS[@]}"}"

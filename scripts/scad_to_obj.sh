#!/bin/bash
#
# Convert all .scad files in a folder to .obj format (with .mtl for colors)
#
# This is a two-step process:
#   1. OpenSCAD exports to 3MF (which preserves colors)
#   2. trimesh converts 3MF to OBJ (with MTL for materials)
#
# Usage:
#   ./scad_to_obj.sh [input_folder] [output_folder]
#
# Arguments:
#   input_folder   Folder containing .scad files (default: current directory)
#   output_folder  Folder for .obj/.mtl output (default: ./renders)
#
# Requirements:
#   - OpenSCAD: brew install openscad
#   - Python with trimesh: pip install trimesh lxml

set -e

INPUT_DIR="${1:-./models}"
OUTPUT_DIR="${2:-./renders}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Verify input directory exists
if [[ ! -d "$INPUT_DIR" ]]; then
    echo "Error: Input directory '$INPUT_DIR' does not exist"
    exit 1
fi

# Check if OpenSCAD is installed
if ! command -v openscad &> /dev/null; then
    echo "Error: OpenSCAD not found. Install with: brew install openscad"
    exit 1
fi

# Check if trimesh is installed
if ! python3 -c "import trimesh" 2>/dev/null; then
    echo "Error: trimesh not installed. Install with: pip install trimesh lxml"
    exit 1
fi

# Create output directory and temp directory for 3MF files
mkdir -p "$OUTPUT_DIR"
TEMP_DIR=$(mktemp -d)
trap "rm -rf $TEMP_DIR" EXIT

# Find and convert all .scad files
count=0
for scad_file in "$INPUT_DIR"/*.scad; do
    # Check if any .scad files exist
    [[ -e "$scad_file" ]] || { echo "No .scad files found in '$INPUT_DIR'"; exit 0; }

    filename=$(basename "$scad_file" .scad)
    threemf_file="$TEMP_DIR/${filename}.3mf"
    obj_file="$OUTPUT_DIR/${filename}.obj"

    echo "Converting: $scad_file"

    # Step 1: OpenSCAD -> 3MF
    echo "  Step 1: SCAD -> 3MF"
    openscad -o "$threemf_file" "$scad_file"

    # Step 2: 3MF -> OBJ (using trimesh)
    echo "  Step 2: 3MF -> OBJ"
    python3 "$SCRIPT_DIR/convert_3mf_to_obj.py" "$threemf_file" "$obj_file"

    ((count++))
done

echo ""
echo "Done. Converted $count file(s) to $OUTPUT_DIR"
echo "Note: .mtl files with materials/colors are generated alongside .obj files"

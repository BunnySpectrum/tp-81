#!/usr/bin/env python3
"""
Convert 3MF files to OBJ format (with MTL for materials/colors).

Dependencies (trimesh, lxml) are managed by Bazel via pip.parse.

Usage:
    bazel run //scripts:convert_3mf_to_obj -- input.3mf output.obj
    bazel run //scripts:convert_3mf_to_obj -- input_folder/ output_folder/
"""

import sys
import argparse
from pathlib import Path

try:
    import trimesh
except ImportError:
    print("Error: trimesh not installed")
    print("Install with: pip install trimesh lxml")
    sys.exit(1)


def convert_3mf_to_obj(input_path: Path | str, output_path: Path | str) -> bool:
    """
    Convert a 3MF file to OBJ format.

    Args:
        input_path: Path to input .3mf file
        output_path: Path to output .obj file

    Returns:
        True if successful, False otherwise
    """
    input_path = Path(input_path)
    output_path = Path(output_path)
    try:
        # Load the 3MF file
        mesh = trimesh.load(input_path, force='mesh')

        # Export to OBJ (this also creates the .mtl file)
        mesh.export(output_path, file_type='obj')

        return True
    except Exception as e:
        print(f"  Error converting {input_path}: {e}")
        return False


def convert_folder(input_dir: Path | str, output_dir: Path | str) -> int:
    """
    Convert all 3MF files in a folder to OBJ format.

    Args:
        input_dir: Folder containing .3mf files
        output_dir: Folder for .obj output

    Returns:
        Number of files converted
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir)

    if not input_path.exists():
        print(f"Error: Input directory '{input_dir}' does not exist")
        return 0

    output_path.mkdir(parents=True, exist_ok=True)

    threemf_files = list(input_path.glob("*.3mf"))
    if not threemf_files:
        print(f"No .3mf files found in '{input_dir}'")
        return 0

    print(f"Converting {len(threemf_files)} 3MF file(s) to OBJ...")

    count = 0
    for threemf_file in sorted(threemf_files):
        obj_file = output_path / f"{threemf_file.stem}.obj"
        print(f"  {threemf_file.name} -> {obj_file.name}")

        if convert_3mf_to_obj(threemf_file, obj_file):
            count += 1

    return count


def main():
    parser = argparse.ArgumentParser(
        description="Convert 3MF files to OBJ format"
    )
    parser.add_argument(
        "input",
        help="Input .3mf file or folder containing .3mf files"
    )
    parser.add_argument(
        "output",
        help="Output .obj file or folder for .obj files"
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    if input_path.is_dir():
        # Convert all files in folder
        count = convert_folder(input_path, output_path)
        print(f"Converted {count} file(s)")
    elif input_path.is_file():
        # Convert single file
        if input_path.suffix.lower() != '.3mf':
            print(f"Warning: Input file does not have .3mf extension")

        # If output is a directory, create file with same name
        if output_path.is_dir() or str(output_path).endswith('/'):
            output_path.mkdir(parents=True, exist_ok=True)
            output_file = output_path / f"{input_path.stem}.obj"
        else:
            output_file = output_path

        print(f"Converting: {input_path} -> {output_file}")
        if convert_3mf_to_obj(input_path, output_file):
            print("Done")
        else:
            sys.exit(1)
    else:
        print(f"Error: '{args.input}' not found")
        sys.exit(1)


if __name__ == "__main__":
    main()

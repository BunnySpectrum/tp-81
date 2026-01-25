#!/usr/bin/env python3
"""
Convert OpenSCAD files to OBJ format via 3MF intermediate (preserving colors).

This uses a two-step conversion:
1. SCAD -> 3MF (via OpenSCAD CLI, preserves colors/materials)
2. 3MF -> OBJ (via convert_3mf_to_obj.py)

OpenSCAD output is logged to ./tmp/openscad.log for debugging.

Usage:
    python scripts/scad_to_obj.py input.scad output.obj
    python scripts/scad_to_obj.py models/ renders/
"""

import json
import sys
import argparse
import subprocess
import tempfile
from pathlib import Path
from datetime import datetime

# Import the 3MF to OBJ converter from sibling module
from convert_3mf_to_obj import convert_3mf_to_obj
from conversion_utils import ConversionResult, ConversionResultEncoder, parse_openscad_output

# Global list to collect conversion results
_conversion_results: list[ConversionResult] = []


def get_log_path() -> Path:
    """Get the path to the OpenSCAD log file, creating tmp dir if needed."""
    log_dir = Path("./tmp")
    log_dir.mkdir(parents=True, exist_ok=True)
    return log_dir / "openscad.log"


def log_openscad_output(scad_file: Path | str, stdout: str, stderr: str) -> None:
    """Append OpenSCAD output to the log file."""
    log_path = get_log_path()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with log_path.open("a") as f:
        f.write("=" * 80 + "\n")
        f.write(f"[{timestamp}] Converting: {scad_file}\n")
        f.write("=" * 80 + "\n")
        if stdout:
            f.write(stdout)
            if not stdout.endswith("\n"):
                f.write("\n")
        if stderr:
            f.write(stderr)
            if not stderr.endswith("\n"):
                f.write("\n")
        f.write("\n")


def convert_scad_to_3mf(scad_path: Path | str, threemf_path: Path | str) -> tuple[bool, str]:
    """
    Convert a SCAD file to 3MF format using OpenSCAD CLI.

    Args:
        scad_path: Path to input .scad file
        threemf_path: Path to output .3mf file

    Returns:
        Tuple of (success, openscad_output)
    """
    scad_path = Path(scad_path)
    threemf_path = Path(threemf_path)
    try:
        result = subprocess.run(
            ["openscad", "-o", str(threemf_path), str(scad_path)],
            capture_output=True,
            text=True
        )

        # Combine stdout and stderr for parsing
        output = result.stdout + result.stderr

        # Log the output regardless of success/failure
        log_openscad_output(scad_path, result.stdout, result.stderr)

        if result.returncode != 0:
            print(f"  OpenSCAD error (see tmp/openscad.log for details)")
            return False, output

        return True, output
    except FileNotFoundError:
        print("Error: OpenSCAD not found. Please install OpenSCAD and ensure it's in PATH.")
        return False, ""
    except Exception as e:
        print(f"  Error running OpenSCAD: {e}")
        return False, ""


def convert_scad_to_obj(scad_path: Path | str, obj_path: Path | str) -> bool:
    """
    Convert a SCAD file to OBJ format via 3MF intermediate.

    Args:
        scad_path: Path to input .scad file
        obj_path: Path to output .obj file

    Returns:
        True if successful, False otherwise
    """
    scad_path = Path(scad_path)
    obj_path = Path(obj_path)

    # Create a temporary 3MF file
    with tempfile.NamedTemporaryFile(suffix=".3mf", delete=False) as tmp:
        threemf_path = Path(tmp.name)

    try:
        # Step 1: SCAD -> 3MF
        scad_success, openscad_output = convert_scad_to_3mf(scad_path, threemf_path)

        if not scad_success:
            # Record failed conversion
            result = parse_openscad_output(scad_path, openscad_output, success=False)
            _conversion_results.append(result)
            return False

        # Step 2: 3MF -> OBJ
        if not convert_3mf_to_obj(threemf_path, obj_path):
            result = parse_openscad_output(scad_path, openscad_output, success=False)
            _conversion_results.append(result)
            return False

        # Record successful conversion
        result = parse_openscad_output(scad_path, openscad_output, success=True)
        _conversion_results.append(result)
        return True
    finally:
        # Clean up temp file
        threemf_path.unlink(missing_ok=True)


def convert_folder(input_dir: Path | str, output_dir: Path | str) -> int:
    """
    Convert all SCAD files in a folder to OBJ format.

    Args:
        input_dir: Folder containing .scad files
        output_dir: Folder for .obj output

    Returns:
        Number of files converted
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir)

    if not input_path.exists():
        print(f"Error: Input directory '{input_path}' does not exist")
        return 0

    output_path.mkdir(parents=True, exist_ok=True)

    scad_files = list(input_path.glob("*.scad"))
    if not scad_files:
        print(f"No .scad files found in '{input_path}'")
        return 0

    print(f"Converting {len(scad_files)} SCAD file(s) to OBJ...")

    count = 0
    for scad_file in sorted(scad_files):
        obj_file = output_path / f"{scad_file.stem}.obj"
        print(f"  {scad_file.name} -> {obj_file.name}")

        if convert_scad_to_obj(scad_file, obj_file):
            count += 1

    return count


def save_conversion_results() -> Path | None:
    """Save all conversion results to a timestamped JSON file."""
    if not _conversion_results:
        return None

    tmp_dir = Path("./tmp")
    tmp_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = tmp_dir / f"conversion_{timestamp}.json"

    data = [result.to_dict() for result in _conversion_results]

    with json_path.open("w") as f:
        json.dump(data, f, indent=2, cls=ConversionResultEncoder)

    print(f"Conversion results saved to: {json_path}")
    return json_path


def main():
    parser = argparse.ArgumentParser(
        description="Convert OpenSCAD files to OBJ format (via 3MF, preserving colors)"
    )
    parser.add_argument(
        "input",
        help="Input .scad file or folder containing .scad files"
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
        save_conversion_results()
    elif input_path.is_file():
        # Convert single file
        if input_path.suffix.lower() != '.scad':
            print(f"Warning: Input file does not have .scad extension")

        # If output is a directory, create file with same name
        if output_path.is_dir() or str(output_path).endswith('/'):
            output_path.mkdir(parents=True, exist_ok=True)
            output_file = output_path / f"{input_path.stem}.obj"
        else:
            # Ensure parent directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_file = output_path

        print(f"Converting: {input_path} -> {output_file}")
        if convert_scad_to_obj(input_path, output_file):
            print("Done")
            save_conversion_results()
        else:
            save_conversion_results()
            sys.exit(1)
    else:
        print(f"Error: '{args.input}' not found")
        sys.exit(1)


if __name__ == "__main__":
    main()

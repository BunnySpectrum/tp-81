#!/usr/bin/env python3
"""
Convert OpenSCAD files to OBJ format via 3MF intermediate (preserving colors).

This uses a two-step conversion:
1. SCAD -> 3MF (via OpenSCAD CLI, preserves colors/materials)
2. 3MF -> OBJ (via convert_3mf_to_obj.py)

OpenSCAD output is logged to ./tmp/openscad.log for debugging.

Usage:
    bazel run //scripts:scad_to_obj -- input.scad output.obj
    bazel run //scripts:scad_to_obj -- models/ renders/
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
from conversion_utils import (
    ConversionResult,
    ConversionResultEncoder,
    parse_openscad_output,
)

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


def convert_scad_to_3mf(
    scad_path: Path | str, threemf_path: Path | str
) -> tuple[bool, str]:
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
            text=True,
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
        print(
            "Error: OpenSCAD not found. Please install OpenSCAD and ensure it's in PATH."
        )
        return False, ""
    except Exception as e:
        print(f"  Error running OpenSCAD: {e}")
        return False, ""


def print_conversion_warnings(result: ConversionResult) -> None:
    """Print warnings if the conversion has issues."""
    if not result.is_simple:
        print(f"    ! Not a valid 2-manifold (is_simple=no)")
    for warning in result.warnings:
        print(f"    ! {warning}")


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
        result = parse_openscad_output(scad_path, openscad_output, success=scad_success)

        if not scad_success:
            _conversion_results.append(result)
            print_conversion_warnings(result)
            return False

        # Step 2: 3MF -> OBJ
        if not convert_3mf_to_obj(threemf_path, obj_path):
            result.success = False
            _conversion_results.append(result)
            print_conversion_warnings(result)
            return False

        # Record successful conversion
        _conversion_results.append(result)
        print_conversion_warnings(result)
        return True
    finally:
        # Clean up temp file
        threemf_path.unlink(missing_ok=True)


def build_conversion_queue(
    input_path: Path, output_path: Path
) -> list[tuple[Path, Path]]:
    """
    Build a queue of (scad_file, obj_file) pairs to convert.

    Args:
        input_path: Input .scad file or folder containing .scad files
        output_path: Output .obj file or folder for .obj files

    Returns:
        List of (source, destination) path tuples
    """
    queue = []

    if input_path.is_dir():
        scad_files = sorted(input_path.glob("*.scad"))
        for scad_file in scad_files:
            obj_file = output_path / f"{scad_file.stem}.obj"
            queue.append((scad_file, obj_file))
    elif input_path.is_file():
        # If output is a directory, create file with same name
        if output_path.is_dir() or str(output_path).endswith("/"):
            obj_file = output_path / f"{input_path.stem}.obj"
        else:
            obj_file = output_path
        queue.append((input_path, obj_file))

    return queue


def save_conversion_results(name: str | None = None) -> Path | None:
    """
    Save all conversion results to a JSON file.

    Args:
        name: Base name for the JSON file. If None, uses timestamp.
    """
    if not _conversion_results:
        return None

    tmp_dir = Path("./tmp")
    tmp_dir.mkdir(parents=True, exist_ok=True)

    if name:
        json_path = tmp_dir / f"{name}.json"
    else:
        raise Exception("XXX")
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
        "input", help="Input .scad file or folder containing .scad files"
    )
    parser.add_argument("output", help="Output .obj file or folder for .obj files")

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    # Validate input exists
    if not input_path.exists():
        print(f"Error: '{args.input}' not found")
        sys.exit(1)

    # Warn if single file doesn't have .scad extension
    if input_path.is_file() and input_path.suffix.lower() != ".scad":
        print(f"Warning: Input file does not have .scad extension")

    # Ensure output directory exists
    if (
        input_path.is_dir()
        or output_path.suffix == ""
        or str(output_path).endswith("/")
    ):
        output_path.mkdir(parents=True, exist_ok=True)
    else:
        output_path.parent.mkdir(parents=True, exist_ok=True)

    # Build queue of files to convert
    queue = build_conversion_queue(input_path, output_path)

    if not queue:
        print(f"No .scad files found in '{input_path}'")
        sys.exit(1)

    print(f"Converting {len(queue)} SCAD file(s) to OBJ...")

    # Process queue
    success_count = 0
    for scad_file, obj_file in queue:
        print(f"  {scad_file.name} -> {obj_file.name}")
        if convert_scad_to_obj(scad_file, obj_file):
            success_count += 1

    print(f"Converted {success_count}/{len(queue)} file(s)")

    # Save results - use input stem for single file, None for batch
    result_name = input_path.stem if len(queue) == 1 else None
    save_conversion_results(result_name)

    if success_count < len(queue):
        sys.exit(1)


if __name__ == "__main__":
    main()

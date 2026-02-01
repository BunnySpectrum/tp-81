#!/usr/bin/env python3
"""
Summarize OpenSCAD conversion results from JSON files in tmp/.

Usage:
    bazel run //scripts:summarize_conversions
"""

import json
from pathlib import Path


def load_results(tmp_dir: Path) -> list[dict]:
    """Load all conversion results from JSON files in tmp/."""
    results = []
    for json_file in sorted(tmp_dir.glob("*.json")):
        with json_file.open() as f:
            data = json.load(f)
            # Handle both single result and list of results
            if isinstance(data, list):
                results.extend(data)
            else:
                results.append(data)
    return results


def format_time(seconds: float) -> str:
    """Format seconds as MM:SS.s"""
    minutes = int(seconds // 60)
    secs = seconds % 60
    if minutes > 0:
        return f"{minutes}:{secs:04.1f}"
    return f"{secs:.1f}s"


def format_bytes(bytes_val: int) -> str:
    """Format bytes as human-readable."""
    if bytes_val >= 1_000_000:
        return f"{bytes_val / 1_000_000:.1f}MB"
    if bytes_val >= 1_000:
        return f"{bytes_val / 1_000:.1f}KB"
    return f"{bytes_val}B"


def main():
    tmp_dir = Path("./tmp")
    if not tmp_dir.exists():
        print("No tmp/ directory found")
        return

    results = load_results(tmp_dir)
    if not results:
        print("No conversion results found in tmp/")
        return

    # Print header
    print(
        f"{'File':<25} {'Time':>8} {'Verts':>7} {'Facets':>7} {'CGAL':>10} {'Simple':>6} {'Warnings'}"
    )
    print("-" * 85)

    # Print each result
    total_time = 0
    total_verts = 0
    total_facets = 0
    warnings_count = 0

    for r in results:
        name = Path(r["source_file"]).stem
        time_s = r.get("render_time", 0) or r.get("render_time_seconds", 0)
        verts = r.get("vertices", 0)
        facets = r.get("facets", 0)
        cgal_bytes = r.get("cgal_cache_bytes", 0)
        is_simple = r.get("is_simple", True)
        warnings = r.get("warnings", [])

        total_time += time_s
        total_verts += verts
        total_facets += facets
        if warnings:
            warnings_count += 1

        simple_str = "yes" if is_simple else "NO"
        warn_str = f"{len(warnings)} warning(s)" if warnings else ""

        print(
            f"{name:<25} {format_time(time_s):>8} {verts:>7} {facets:>7} {format_bytes(cgal_bytes):>10} {simple_str:>6} {warn_str}"
        )

    # Print totals
    print("-" * 85)
    print(
        f"{'TOTAL':<25} {format_time(total_time):>8} {total_verts:>7} {total_facets:>7} {'':>10} {'':>6} {warnings_count} file(s) with warnings"
    )
    print(f"\n{len(results)} file(s) processed")


if __name__ == "__main__":
    main()

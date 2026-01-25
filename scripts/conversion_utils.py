#!/usr/bin/env python3
"""
Utilities for OpenSCAD conversion pipeline.
"""

import re
import json
from dataclasses import asdict, dataclass
from datetime import timedelta
from pathlib import Path


@dataclass
class ConversionResult:
    """
    Result from a single OpenSCAD to OBJ conversion.

    Captures the output from OpenSCAD's rendering process including
    timing, mesh statistics, and any warnings.
    """

    # Input path
    source_file: Path

    # Timing
    render_time: timedelta

    # Cache statistics
    geometry_cache_count: int
    geometry_cache_bytes: int
    cgal_cache_count: int
    cgal_cache_bytes: int

    # Mesh statistics
    vertices: int
    halfedges: int
    edges: int
    halffacets: int
    facets: int
    volumes: int

    # Validation
    is_simple: bool  # False if not a valid 2-manifold
    warnings: list[str]

    # Status
    success: bool

    @property
    def needs_repair(self) -> bool:
        """True if the model may need mesh repair."""
        return not self.is_simple or any("repair" in w.lower() for w in self.warnings)

    @property
    def render_seconds(self) -> float:
        """Render time in seconds."""
        if self.render_time:
            return self.render_time.total_seconds()
        return 0.0

    def to_dict(self) -> dict:
        """Convert to dictionary using dataclasses.asdict()."""
        return asdict(self)


class ConversionResultEncoder(json.JSONEncoder):
    """JSON encoder that handles Path and timedelta objects."""

    def default(self, obj):
        if isinstance(obj, Path):
            return str(obj)
        if isinstance(obj, timedelta):
            return obj.total_seconds()
        return super().default(obj)


def parse_render_time(time_str: str) -> timedelta:
    """Parse OpenSCAD render time string (H:MM:SS.mmm) to timedelta."""
    match = re.match(r"(\d+):(\d+):(\d+\.?\d*)", time_str)
    if match:
        hours, minutes, seconds = match.groups()
        return timedelta(
            hours=int(hours),
            minutes=int(minutes),
            seconds=float(seconds)
        )
    return timedelta(0)


def parse_openscad_output(source_file: Path | str, output: str, success: bool) -> ConversionResult:
    """
    Parse OpenSCAD stderr output into a ConversionResult.

    Args:
        source_file: Path to the source .scad file
        output: Combined stdout/stderr from OpenSCAD
        success: Whether the conversion succeeded

    Returns:
        ConversionResult with parsed values
    """
    source_file = Path(source_file)

    # Helper to extract int value
    def extract_int(pattern: str, default: int = 0) -> int:
        match = re.search(pattern, output)
        return int(match.group(1)) if match else default

    # Helper to extract string value
    def extract_str(pattern: str, default: str = "") -> str:
        match = re.search(pattern, output)
        return match.group(1) if match else default

    # Parse render time
    render_time_str = extract_str(r"Total rendering time:\s*(\d+:\d+:\d+\.?\d*)")
    render_time = parse_render_time(render_time_str) if render_time_str else timedelta(0)

    # Parse is_simple
    simple_match = re.search(r"Simple:\s*(yes|no)", output)
    is_simple = simple_match.group(1) == "yes" if simple_match else True

    # Extract warnings
    warnings = re.findall(r"(WARNING:.*|EXPORT-WARNING:.*)", output)

    return ConversionResult(
        source_file=source_file,
        render_time=render_time,
        geometry_cache_count=extract_int(r"Geometries in cache:\s*(\d+)"),
        geometry_cache_bytes=extract_int(r"Geometry cache size in bytes:\s*(\d+)"),
        cgal_cache_count=extract_int(r"CGAL Polyhedrons in cache:\s*(\d+)"),
        cgal_cache_bytes=extract_int(r"CGAL cache size in bytes:\s*(\d+)"),
        vertices=extract_int(r"Vertices:\s*(\d+)"),
        halfedges=extract_int(r"Halfedges:\s*(\d+)"),
        edges=extract_int(r"Edges:\s*(\d+)"),
        halffacets=extract_int(r"Halffacets:\s*(\d+)"),
        facets=extract_int(r"Facets:\s*(\d+)"),
        volumes=extract_int(r"Volumes:\s*(\d+)"),
        is_simple=is_simple,
        warnings=warnings,
        success=success,
    )

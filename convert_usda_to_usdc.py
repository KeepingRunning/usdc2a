"""
Convert readable USD (.usda) files in a directory to binary USDC (.usdc).

Usage:
    python convert_usda_to_usdc.py --input data --output data --overwrite
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pxr import Usd


def convert_file(src: Path, dst: Path, overwrite: bool) -> bool:
    """Convert one USDA file to USDC. Returns True on success."""
    if dst.exists() and not overwrite:
        print(f"Skip (exists): {dst}")
        return False

    try:
        stage = Usd.Stage.Open(str(src))
        stage.Export(str(dst))
        print(f"Converted: {src} -> {dst}")
        return True
    except Exception as exc:  # noqa: BLE001
        print(f"Failed: {src} ({exc})", file=sys.stderr)
        return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert readable USDA files to binary USDC.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data"),
        help="Directory containing .usda files (default: data)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Directory for .usdc outputs (default: same as input)",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing .usdc files",
    )
    args = parser.parse_args()

    input_dir: Path = args.input
    output_dir: Path = args.output or input_dir

    if not input_dir.exists() or not input_dir.is_dir():
        print(f"Input directory not found: {input_dir}", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)

    usda_files = sorted(
        path for path in input_dir.iterdir() if path.suffix.lower() == ".usda"
    )
    if not usda_files:
        print(f"No .usda files found in {input_dir}")
        return 0

    success = True
    for src in usda_files:
        dst = output_dir / (src.stem + ".usdc")
        ok = convert_file(src, dst, overwrite=args.overwrite)
        success = success and ok

    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())

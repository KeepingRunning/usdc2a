# usdc2a

A Python toolkit for batch conversion between USD asset formats.

- `convert_usda_to_usdc.py`: Convert readable text `.usda` files to binary `.usdc`
- `convert_usdc_to_usda.py`: Convert binary `.usd/.usdc` files to readable text `.usda`

Built on Pixar USD Python API (`pxr.Usd`).

## Requirements

- Python 3.9+ (recommended)
- A USD Python runtime where `import pxr` works

Dependency file:

- `requirements.txt`
  - `usd-core`

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If `usd-core` cannot be installed in your environment (commonly due to platform/Python-version constraints), use the Python environment from your local USD distribution and verify `python -c "from pxr import Usd"` runs successfully.

## Usage

### 1) USDA -> USDC

```bash
python convert_usda_to_usdc.py --input data --output data --overwrite
```

Arguments:

- `--input`: Input directory, default: `data`
- `--output`: Output directory, default: same as input directory
- `--overwrite`: Overwrite existing output files (default: do not overwrite)

### 2) USDC/USD -> USDA

```bash
python convert_usdc_to_usda.py --input data --output data --overwrite
```

Arguments are the same as above.

## Examples

Convert files in `assets` and write to `converted` without overwriting existing files:

```bash
python convert_usda_to_usdc.py --input assets --output converted
```

Convert `.usd/.usdc` in `converted` back to `.usda` with overwrite enabled:

```bash
python convert_usdc_to_usda.py --input converted --output converted --overwrite
```

## Notes

- Scripts currently process only the **top-level files** in the input directory (non-recursive).
- If the input directory does not exist, scripts return a non-zero exit code.
- If the destination file exists and `--overwrite` is not provided, that file is skipped.

## License

MIT License. See `LICENSE` for details.

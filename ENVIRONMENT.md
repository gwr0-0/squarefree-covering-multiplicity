# Environment recorded at the checkpoint

The checkpoint's core verification was run on:

- platform: Darwin arm64 (macOS)
- Python: 3.15.3
- NumPy: 2.5.5
- SciPy: 1.18.1 (optional research dependency)
- OR-Tools: 10.0.0 (optional research dependency)
- `highspy`: not installed in the default Python environment at checkpoint time

The mathematical certificate scripts use Python's integers, `fractions.Fraction`, `decimal.Decimal` with directed rounding, and `math.isqrt`; their results are not floating-point dependent. The exact cover verifiers require NumPy because of memory efficiency. The C verifier sources/logs from the original search are not part of the core checkpoint; the NumPy/Python verifiers are sufficient for re-checking the two witnesses.

The copied solver/frontier code under `research/` is historical and may assume a working directory, particular package versions, more installed packages, or a machine with enough RAM to rebuild large models. It is included to avoid losing the research trail, not as a polished package. `scripts/verify_core.py` does not import it.

## Core install

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

If your Python version cannot install the latest NumPy wheel, use an available Python 3.11+ interpreter with NumPy 2.x or newer. Record any version change before making new numerical claims.

## Research replay

The [registered research checks](VERIFICATION.md#current-verification-commands) require Python 3.11+ with assertions enabled and use only the standard library. They run independently of optional optimization packages. Rebuilding a paper PDF is optional. The [fourth counting draft](research/strong_blockers_revision4/README.md) records its Tectonic version and build command. Use a separate output directory because PDF timestamps may change.

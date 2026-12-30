# Installation and runtime prerequisites

## Offline pattern

The bundled Sentinel scene metadata fixture is normalized with Python's standard library. No sentinelsat package, Copernicus account, credentials, or network access is required:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional sentinelsat 1.2.1

The README records sentinelsat 1.2.1 as an import- and version-verified historical package. For a local live-tool environment, create a dedicated virtual environment and install the exact package version:

Linux/macOS:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install "sentinelsat==1.2.1"
python -c "import sentinelsat; print(sentinelsat.__version__)"
```

Windows PowerShell:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install "sentinelsat==1.2.1"
python -c "import sentinelsat; print(sentinelsat.__version__)"
```

Live search/download requires a Copernicus account and credentials. Keep credentials outside the repository. The README says live use is not run against the account; this guide does not authorize downloads or validate current service/API compatibility. Use only data permitted by the relevant provider terms and record product identifiers and licensing.

**Status: package setup documented; Copernicus authentication, API availability, and live downloads remain unverified.**

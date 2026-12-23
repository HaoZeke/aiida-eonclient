# Changelog

All notable changes to this package are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the versions follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Version 0.1.0a0 was never tagged. It stands for everything before 0.1.0.

## [0.1.0] - 2026-12-23

The first tagged version. It is not on PyPI; the readme shows how to install it
from the repository.

### Changed

- **Breaking:** the package is the old name of
  [aiida-eon](https://github.com/HaoZeke/aiida-eon). It has no code of its own and
  loads the calculation, the parser, the data type and the `verdi data` commands of
  aiida-eon under the name `eonclient`.
- **Breaking:** it needs Python 3.11 and aiida-core 2.6 or newer, as aiida-eon does.
- Calculations and structures are stored with the names of aiida-eon. A database
  stays readable without this package.
- The tests run `eonclient` through AiiDA: a minimization, a nudged elastic band and
  a dimer search of seven Lennard-Jones atoms.
- A tag does not upload the package to PyPI. The workflow starts only by hand.

### Removed

- **Breaking:** `DiffCalculation`, `DiffParser`, `DiffParameters`, the module
  `helpers`, and the commands `verdi data eonclient list` and
  `verdi data eonclient export`. They came from the template of AiiDA plugins and
  compared two files with `diff`. They never ran eOn.
- `setup.py` and `setup.json`. `pyproject.toml` describes the package.

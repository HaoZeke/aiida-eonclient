# aiida-eonclient

Old name of [aiida-eon](https://github.com/HaoZeke/aiida-eon), the AiiDA plugin
for [eOn](https://github.com/TheochemUI/eOn). This package has no code of its
own. It installs aiida-eon and registers its classes under the name
`eonclient`, so scripts and codes that use this name keep working. New work
should install aiida-eon and use its names.

| Loaded with | Name in this package | Name in aiida-eon |
|---|---|---|
| `CalculationFactory` | `eonclient` | `eon` |
| `ParserFactory` | `eonclient` | `eon` |
| `DataFactory` | `eonclient` | `eon.con` |
| `verdi data` | `eonclient` | `eon` |

The WorkChains (`eon.minimize`, `eon.neb`, `eon.saddle`, ...) have only the
names of aiida-eon. Its
[readme](https://github.com/HaoZeke/aiida-eon#readme) describes the jobs, their
inputs and their outputs.

## Install

```shell
pip install git+https://github.com/HaoZeke/aiida-eonclient
verdi plugin list aiida.calculations eonclient
```

## Change to aiida-eon

Both names load the same class:

```python
from aiida.plugins import CalculationFactory

assert CalculationFactory("eonclient") is CalculationFactory("eon")
```

Calculations and structures are stored with the names of aiida-eon, also when
they are created with the name `eonclient`. A database stays readable without
this package. A code node that has `eonclient` as its default plugin still
needs it.

## Development

```shell
pixi run test   # runs eonclient in a temporary AiiDA profile
pixi run lint
pixi run -e docs docbld
```

## License

MIT

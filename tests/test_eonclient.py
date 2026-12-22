"""Run eonclient through the names of this package.

A cluster of seven Lennard-Jones atoms goes from the pentagonal bipyramid to the
capped octahedron: a minimization, a nudged elastic band without a climbing
image, and a dimer search from the interpolated peak of the band. Lengths and
energies are in units of sigma and epsilon.
"""

import shutil
from pathlib import Path

import pytest
from aiida.engine import run_get_node
from aiida.orm import Dict
from aiida.plugins import DataFactory
from ase.calculators.lj import LennardJones
from ase.io import read

DATA = Path(__file__).parent / "data"

# The energy of the bipyramid is that of Wales and Doye (1997),
# doi:10.1021/jp970984n. The energy of the saddle point comes from an
# eigenvector-following search on the bare potential.
BIPYRAMID = -16.505384
SADDLE = -15.444734
CONVERGED_FORCE = 0.001

pytestmark = pytest.mark.skipif(
    shutil.which("eonclient") is None, reason="needs eonclient"
)


@pytest.fixture
def run_job(aiida_code_installed):
    """Run a job with a code whose default plugin is ``eonclient``."""
    code = aiida_code_installed(
        filepath_executable="eonclient", default_calc_job_plugin="eonclient"
    )

    def run(job, sections, **inputs):
        builder = code.get_builder()
        builder.parameters = Dict(
            {
                "Main": {"job": job},
                "Potential": {"potential": "ljcluster"},
                "Optimizer": {
                    "opt_method": "lbfgs",
                    "converged_force": CONVERGED_FORCE,
                    "max_iterations": 1000,
                    "max_move": 0.1,
                },
                **sections,
            }
        )
        for port, node in inputs.items():
            builder[port] = node
        outputs, node = run_get_node(builder)
        assert node.is_finished_ok, node.exit_message
        assert node.process_type == "aiida.calculations:eon"
        return outputs

    return run


def structure(name):
    return DataFactory("eonclient").from_path(DATA / name)


def test_bipyramid_to_octahedron(run_job, tmp_path):
    minimum = run_job("minimization", {}, structure=structure("lj7_bipyramid.con"))
    energy = minimum["results"]["potential_energy"]
    assert energy == pytest.approx(BIPYRAMID, abs=1e-5)

    band = run_job(
        "nudged_elastic_band",
        {
            "Nudged Elastic Band": {
                "images": 8,
                "initializer": "sidpp",
                "climbing_image_method": False,
            }
        },
        reactant=minimum["structures"]["min"],
        product=structure("lj7_octahedron.con"),
    )
    peaks = [
        value
        for key, value in band["results"].get_dict().items()
        if key.startswith("extremum") and key.endswith("_energy")
    ]
    assert max(peaks) == pytest.approx(SADDLE, abs=1e-3)

    peak = band["structures"]["peak00_pos"]
    search = run_job(
        "saddle_search",
        {
            "Saddle Search": {
                "displace_type": "load",
                "min_mode_method": "dimer",
                "converged_force": CONVERGED_FORCE,
            }
        },
        structure=peak,
        displacement=peak,
        direction=band["files"]["peak00_mode_dat"],
    )
    energy = search["results"]["potential_energy_saddle"]
    assert energy == pytest.approx(SADDLE, abs=1e-5)

    saddle = read(search["structures"]["saddle"].write_file(tmp_path / "saddle.con"))
    saddle.pbc = False
    saddle.calc = LennardJones(rc=100)
    assert saddle.get_potential_energy() == pytest.approx(energy, abs=1e-5)
    assert abs(saddle.get_forces()).max() < CONVERGED_FORCE

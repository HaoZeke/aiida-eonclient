"""The names of this package load the classes of aiida-eon."""

import os
import subprocess

from aiida.plugins import CalculationFactory, DataFactory, ParserFactory
from aiida_eon.calculations import EonCalculation
from aiida_eon.data import ConData
from aiida_eon.parsers import EonParser


def test_factories():
    assert CalculationFactory("eonclient") is EonCalculation
    assert ParserFactory("eonclient") is EonParser
    assert DataFactory("eonclient") is ConData


def test_stored_nodes_do_not_need_this_package():
    assert EonCalculation.build_process_type() == "aiida.calculations:eon"
    assert ConData.class_node_type == "data.eon.con.ConData."


def test_verdi_command(tmp_path):
    run = subprocess.run(
        ["verdi", "data", "eonclient", "jobs"],
        env={**os.environ, "AIIDA_PATH": str(tmp_path)},
        capture_output=True,
        text=True,
        check=False,
    )
    assert run.returncode == 0, run.stderr
    assert "nudged_elastic_band" in run.stdout

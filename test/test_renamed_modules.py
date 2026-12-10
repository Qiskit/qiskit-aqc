# This code is a Qiskit project.
#
# (C) Copyright IBM 2026.
#
# This code is licensed under the Apache License, Version 2.0. You may
# obtain a copy of this license in the LICENSE.txt file in the root directory
# of this source tree or at http://www.apache.org/licenses/LICENSE-2.0.
#
# Any modifications or derivative works of this code must retain this
# copyright notice, and modified files need to carry a notice indicating
# that they have been altered from the originals.

import importlib

import pytest


@pytest.mark.parametrize(
    "module_name",
    [
        "qiskit_aqc.simulation",
        "qiskit_aqc.simulation.aer",
        "qiskit_aqc.simulation.quimb",
    ],
)
def test_simulation_import_names_tensor(module_name):
    with pytest.raises(ImportError, match=r"renamed to qiskit_aqc\.tensor"):
        importlib.import_module(module_name)

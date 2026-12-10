#####################################################################
Tensor network simulation (:mod:`qiskit_aqc.simulation`)
#####################################################################

.. automodule:: qiskit_aqc.simulation
   :no-members:
   :no-inherited-members:
   :no-special-members:

.. currentmodule:: qiskit_aqc.simulation

Available backends
==================

* :mod:`qiskit_aqc.simulation.aer`
* :mod:`qiskit_aqc.simulation.quimb`

Functions
=========

The following functions provide a common interface that can be used with any supported backend. Regardless of which backend you use, you will invoke these functions as a common interface.

In each function below, the documentation shows every distinct implementation available for that function. The addon will choose which implementation to use based on the types of the arguments that you provide. (This paradigm is called "multiple dispatch".)

.. autofunction:: tensornetwork_from_circuit
.. autofunction:: apply_circuit_to_state
.. autofunction:: compute_overlap

Abstract classes
================

These are abstract classes, implemented by each backend.

.. autoclass:: TensorNetworkState
.. autoclass:: TensorNetworkSimulationSettings

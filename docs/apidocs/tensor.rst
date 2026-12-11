#####################################################################
Tensor network simulation (:mod:`qiskit_aqc.tensor`)
#####################################################################

.. automodule:: qiskit_aqc.tensor
   :no-members:
   :no-inherited-members:
   :no-special-members:

.. currentmodule:: qiskit_aqc.tensor

Available backends
==================

* :mod:`qiskit_aqc.tensor.aer`
* :mod:`qiskit_aqc.tensor.quimb`

Functions
=========

The following functions provide a common interface that can be used with any supported backend. Regardless of which backend you use, you will invoke these functions as a common interface.

In each function below, the documentation shows every distinct implementation available for that function. The package chooses which implementation to use based on the types of the arguments that you provide. (This paradigm is called "multiple dispatch".)

.. autofunction:: tensornetwork_from_circuit
.. autofunction:: apply_circuit_to_state
.. autofunction:: compute_overlap

Abstract classes
================

These are abstract classes, implemented by each backend.

.. autoclass:: TensorNetworkState
.. autoclass:: TensorNetworkSimulationSettings

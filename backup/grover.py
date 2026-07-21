import numpy as np
import math
import matplotlib.pyplot as plt


# theta = 1 / 9  # angle in radians
# t = np.arange(0, 300, 1)  # (start, stop, step)
# y = np.sin((2 * t + 1) * theta) 

# print("Scatter plot")
# plt.plot(t, y, "o", color="black")
# plt.show()

# print("Linear interpolation")
# plt.plot(t, y)
# plt.show()


# s = 7  # Number of solutions. This can be any positive integer.

# The loop starts with the smallest value of n that allows s solutions.
# for n in range(math.ceil(math.log2(s)), math.ceil(math.log2(s)) + 20):
#     N = 2**n
#     theta = np.arcsin(np.sqrt(s / N))
#     t = math.floor(np.pi / (4 * theta))
#     p = np.sin((2 * t + 1) * theta) ** 2
#     print("%d\t %12.10f" % (N, np.sin((2 * t + 1) * theta) ** 2))


# Grover's algorithm in qiskit

# Built-in modules
import math
import time

# Imports from Qiskit
from qiskit.circuit.library import GroverOperator, MCMT, ZGate
from qiskit.visualization import plot_distribution

# Imports from Qiskit Runtime
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime import SamplerV2 as Sampler
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit_aer import AerSimulator

# To run on hardware, select the backend with the fewest number of jobs in the queue
# service = QiskitRuntimeService(channel="ibm_quantum")
# backend = service.least_busy(operational=True, simulator=False)

# Simulation backend init
backend = AerSimulator()


def grover_oracle(marked_states):
    """Build a Grover oracle for multiple marked states

    Here we assume all input marked states have the same number of bits

    Parameters:
        marked_states (str or list): Marked states of oracle

    Returns:
        QuantumCircuit: Quantum circuit representing Grover oracle
    """
    if not isinstance(marked_states, list):
        marked_states = [marked_states]
    # Compute the number of qubits in circuit
    num_qubits = len(marked_states[0])

    qc = QuantumCircuit(num_qubits)
    # Mark each target state in the input list
    for target in marked_states:
        # Flip target bit-string to match Qiskit bit-ordering
        rev_target = target[::-1]
        # Find the indices of all the '0' elements in bit-string
        zero_inds = [ind for ind in range(num_qubits) if rev_target.startswith("0", ind)]
        # Add a multi-controlled Z-gate with pre- and post-applied X-gates (open-controls)
        # where the target bit-string has a '0' entry
        qc.x(zero_inds)
        qc.compose(MCMT(ZGate(), num_qubits - 1, 1), inplace=True)
        qc.x(zero_inds)
    return qc

# Oracle is encoding matrix of normal state to the quantum state
marked_states = ["011", "100"]
oracle = grover_oracle(marked_states)
# print(oracle)

# Initiationg of the Grover operator based on oracle
grover_op = GroverOperator(oracle)
print("Grover operator: ",grover_op.decompose())

# Optimal number of iterations for Grover's algorithm
optimal_num_iterations = math.floor(
    math.pi / (4 * math.asin(math.sqrt(len(marked_states) / 2**grover_op.num_qubits)))
)

qc = QuantumCircuit(grover_op.num_qubits)
# Create even superposition of all basis states
qc.h(range(grover_op.num_qubits))
# Apply Grover operator the optimal number of times
qc.compose(grover_op.power(optimal_num_iterations), inplace=True)
# Measure all qubits
qc.measure_all()
print("Grover algorithm:")
print(qc)

target = backend.target
pm = generate_preset_pass_manager(target=target, optimization_level=3)

circuit_isa = pm.run(qc)
print(circuit_isa)

# To run on local simulator:
#   1. Use the SatetvectorSampler from qiskit.primitives instead
sampler = Sampler(mode=backend)
sampler.options.default_shots = 10_000
result = sampler.run([circuit_isa]).result()
dist = result[0].data.meas.get_counts()
print(dist)
from qiskit.circuit.library import QFT

print(QFT(6).decompose().draw())
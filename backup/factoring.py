import time
from sympy.ntheory import factorint
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
from qiskit.visualization import array_to_latex
from math import pi, cos, sin
from qiskit.visualization import plot_histogram
from qiskit.primitives import Sampler

RSA250 = 2140324650240744961264423072839333563008614715144755017797754920881418023447140136643345519095804679610992851872470914587687396261921557363047454770520805119056493106687691590019759405693457452230589325976697471681738069364894699871578494975937497937

p = 64135289477071580278790190170577389084825014742943447208116859632024532344630238623598752668347708737661925585694639798853367
q = 33372027594978156556226010605355114227940760344767554666784520987023841729210037080257448673296881877565718986258036932062711

print(RSA250 == p * q)
# print(factorint(RSA1024)) # - Will take a long time to run


# Toffoli = QuantumCircuit(3)
# Toffoli.h(2)
# Toffoli.cx(1, 2)
# Toffoli.tdg(2)
# Toffoli.cx(0, 2)
# Toffoli.t(2)
# Toffoli.cx(1, 2)
# Toffoli.tdg(2)
# Toffoli.cx(0, 2)
# Toffoli.t(1)
# Toffoli.t(2)
# Toffoli.cx(0, 1)
# Toffoli.t(0)
# Toffoli.tdg(1)
# Toffoli.h(2)
# Toffoli.cx(0, 1)
# print(Toffoli.draw())
# U = Operator(Toffoli)
# print(array_to_latex(U))



theta = 0.7
qc = QuantumCircuit(3, 2)

# Prepare the eigenvector
qc.x(2)
qc.barrier()

# The initial Hadamard gates
qc.h(0)
qc.h(1)
qc.barrier()

# The controlled unitary gates
qc.cp(2 * pi * theta, 0, 2)
qc.cp(2 * pi * (2 * theta), 1, 2)
qc.barrier()

# An implementation of the inverse of the two-qubit QFT
qc.swap(0, 1)
qc.h(0)
qc.cp(-pi / 2, 0, 1)
qc.h(1)
qc.barrier()

# And finally the measurements
qc.measure([0, 1], [0, 1])
print(qc.draw())


result = Sampler().run(qc).result()
print(plot_histogram(result.quasi_dists))


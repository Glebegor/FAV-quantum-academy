from qiskit_ibm_runtime import QiskitRuntimeService
service = QiskitRuntimeService(channel='ibm_quantum', token='<YOUR_IQP_API_TOKEN>')

backend = service.backend('ibm_brisbane')

import rustworkx
from collections import defaultdict

coupling_graph = backend.coupling_map.graph.to_undirected(multigraph=False)
layer_couplings = defaultdict(list)

edge_coloring = rustworkx.graph_bipartite_edge_color(coupling_graph)

for edge_idx, color in edge_coloring.items():
    layer_couplings[color].append(coupling_graph.get_edge_endpoints_by_index(edge_idx))
layer_couplings = [sorted(layer_couplings[i]) for i in sorted(layer_couplings.keys())]


from qiskit.circuit import QuantumCircuit, Parameter

def construct_trotter_circuit(num_qubits: int, num_trotter_steps: int, 
                              layer_couplings: list, barrier: bool=True) -> QuantumCircuit:
    theta, phi = Parameter('theta'), Parameter('phi')
    circuit = QuantumCircuit(num_qubits)
    
    for _ in range(num_trotter_steps):
        circuit.rx(theta, range(num_qubits))
        for layer in layer_couplings:
            for edge in layer:
                if edge[0] < num_qubits and edge[1] < num_qubits:
                    circuit.rzz(phi, edge[0], edge[1])
        if barrier:
            circuit.barrier()

    return circuit

from numpy import pi
parameters = [0, pi]

from qiskit.quantum_info import SparsePauliOp

observables = []
for i in range(num_qubits):
    obs = 'I'*(i)+'Z'+'I'*(num_qubits-i-1)
    observables.append(SparsePauliOp(obs))

print(observables[0])

from qiskit_ibm_catalog import QiskitFunctionsCatalog

catalog = QiskitFunctionsCatalog(token='<YOUR_IQP_API_TOKEN>')
function = catalog.load('ibm/circuit-function')

pubs = [(circuit, observables, parameters)]
backend_name = backend.name

options = {"default_precision": 0.011,
           "optimization_level": 3, 
           "mitigation_level": 3}


job = function.run(
    backend_name=backend_name,
    pubs=pubs,
    options=options
)

result = job.result()[0]


from numpy import mean

mitigated_expvals = result.data.evs
magnetization_mitigated = mean(mitigated_expvals)

print('mitigated:', magnetization_mitigated)

unmitigated_expvals = [result.data.evs_extrapolated[i][0][1] for i in range(num_qubits)]
magnetization_unmitigated = mean(unmitigated_expvals)

print('unmitigated:', magnetization_unmitigated)
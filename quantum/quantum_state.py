import numpy as np

class QuantumState:
    """
    Represents a quantum state of n qubits
    as a 2^n-dimensional complex vector.
    """

    def __init__(self, num_qubits: int):
        self.num_qubits = num_qubits
        self.dim = 2 ** num_qubits

        # State vector |ψ⟩
        self.state = np.zeros(self.dim, dtype=complex)

        # Initialize to |0...0⟩
        self.state[0] = 1.0

    def apply_gate(self, gate_matrix: np.ndarray):
        """
        Applies a full-system gate matrix to the state.
        """
        if gate_matrix.shape != (self.dim, self.dim):
            raise ValueError("Gate matrix has incorrect dimensions")

        self.state = gate_matrix @ self.state

    def measure(self) -> int:
        """
        Simulates measurement of the quantum state.
        Returns an integer outcome.
        """
        probabilities = self.probabilities
        measured_index = np.random.choice(self.dim, p=probabilities)

        self.state = np.zeros(self.dim, dtype=complex)
        self.state[measured_index] = 1.0

        return measured_index

    def probabilities(self):
        return np.abs(self.state) ** 2

    def __repr__(self):
        return f"QuantumState({self.num_qubits} qubits)"

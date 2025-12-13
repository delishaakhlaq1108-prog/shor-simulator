from quantum.quantum_state import QuantumState
import numpy as np

def test_basic_state():
    qs = QuantumState(2)
    print("Initial state:", qs.state)

    # Identity gate (should do nothing)
    I = np.eye(4)
    qs.apply_gate(I)

    print("After identity:", qs.state)

    result = qs.measure()
    print("Measurement result:", result)

if __name__ == "__main__":
    test_basic_state()

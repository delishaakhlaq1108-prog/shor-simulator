import numpy as np ## import NumPy (to handle vectors and matrices)

I = np.eye(2, dtype=complex) ## creates a 2x2 identity matrix, changes nothing

H = (1 / np.sqrt(2)) * np.array([ ## create complex matrix + normalize gate
    [1, 1],
    [1, -1]
], dtype=complex)

H_I = np.kron(H, I) ## computes tensor product (combining into a 2-qubit gate)
I_H = np.kron(I, H) ## same idea (H x I does not equal I x H)

state = np.array([1, 0, 0, 0], dtype=complex) ## we will be using |00> 

new_state = H_I @ state ## (apply the 2-qubit gate to the state matrix multiplication)

## quantum gates are unitary, so normalization is preserved automatically

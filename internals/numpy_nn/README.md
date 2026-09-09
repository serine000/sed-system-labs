# Numpy Operations

- Broadcasting
- Vectorization
- Views/Copies
- Array shapes
- Linear
- ReLU

# Numpy ANN checklist
⬜ ReLU - _done_<br>
⬜ Sigmoid - _done_<br>
⬜ Forward pass - _done_<br>
⬜ BCE loss - _done_<br>
⬜ Weight/bias initialization<br>
⬜ Activation derivatives (relu_derivative, sigmoid_derivative) - _done_<br>
⬜ Gradient calculations<br>
⬜ Backpropagation<br>
⬜ Parameter updates / gradient descent<br>
⬜ Updating weights/biases during training<br>


### Gradient calculation walkthrough
start:
dz = dL/dz2

idx = 1:
    use dz2 → calculate dW2, db2

    calculate:
    da1 = dz2 · W2ᵀ
    dz1 = da1 * ReLU'(z1)

    now:
    dz = dz1

idx = 0:
    use dz1 → calculate dW1, db1

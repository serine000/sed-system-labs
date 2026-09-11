# Numpy Operations

- Broadcasting
- Vectorization
- Views/Copies
- Array shapes
- Linear
- ReLU

# Numpy ANN checklist
⬜ ReLU - __done__<br>
⬜ Sigmoid - __done__<br>
⬜ Forward pass - __done__ <br>
⬜ BCE loss - __done__<br>
⬜ Weight/bias initialization - __done__ <br>
⬜ Activation derivatives (relu_derivative, sigmoid_derivative) - __done__ <br>
⬜ Loss functions - __done__ <br>
⬜ Backpropagation- __done__ <br>
⬜ Training loop - __done__ <br>
⬜ Updating weights/biases during training - __done__ <br>
⬜ Gradient calculations - almost correct<br>
⬜ Batch averaging - still needs handling<br>

### Gradient calculation walkthrough
```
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
```

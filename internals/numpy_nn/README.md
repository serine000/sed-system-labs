# Numpy Operations
- Broadcasting
- Vectorization
- Views/Copies
- Array shapes
- Linear
- ReLU

# Numpy ANN checklist
✅ forward pass
✅ activations
✅ loss
✅ cache
✅ chain rule / backprop gradients
✅ weight gradients
✅ bias gradients
✅ parameter updates
✅ epoch loop
✅ loss history

⬜ safer BCE
⬜ better initialization
⬜ prediction function
⬜ accuracy / evaluation
⬜ test on real/tiny data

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

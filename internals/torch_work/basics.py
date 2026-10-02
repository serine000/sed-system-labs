import torch

t = torch.Tensor([[1, 2, 3], [4, 5, 6]])
print(t.shape)

# Flatten the 2x3 tensor to 1x6
flat_t = t.view(6)

# --- [Internals of t] ---
# Storage: [1, 2, 3, 4, 5, 6]  <-- Address: @0x100
# Shape  : (2, 3)
# Stride : (3, 1)

# --- [Internals of flat_t] ---
# Storage: [1, 2, 3, 4, 5, 6]  <-- Address: @0x100 (SAME ADDRESS!)
# Shape  : (6,)
# Stride : (1,)

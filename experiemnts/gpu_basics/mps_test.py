import torch

if __name__ == "__main__":
    A = torch.tensor([1.0, 2.0, 3.0], device="mps")
    B = torch.tensor([1.0, 2.0, 3.0], device="mps")
    result = A + B
    torch.mps.synchronize()

    print(result)
    print(result.device)

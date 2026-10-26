## Defining the experiment

The following describe the benchmark experimentation paramters used:

- Operations: Element-wise addition, matrix multiplication
- Implementations: Python, Numpy, PyTorch CPU, PyTorch MPS
- Addition shapes: (128, 128), (512, 512), (1024, 1024)
- Matrix shapes: (32, 32), (128, 128), (512, 512)
- Dtype: Choose and document one consistent type
- Warmup: Decide how many untimed iterations
- Measurments: Decide how many timed operations
- Statistic: Median execution time
- Hardware: CPU, GPU, RAM, OS, software versions

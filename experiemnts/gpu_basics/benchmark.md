# GPU Basics Benchmark

- Benchmarking: Measuring how long a system takes to perform a specific task under controlled conditions.
- Benchmark scope: Exactly which work is included between starting and stopping the timer?
- Workload is the amount and kind of work we're asking a computer to do.
- Measurmenet noise: A variation in your results caused by factors other than the operation you're trying to study.
- Warmup means executing the operation a few times without recording those executions as benchmark results. It helps us measure performance after initial setup effects have settled.
- Dtype: In numerical computing, the dtype tells us how values are represented in memory.
- We benchmark multiple input sizes because different implementations may perform better or worse depending on how much work they need to do. (For example, NumPy has some overhead when starting an operation, but its optimized array operations can become increasingly advantageous as the workload grows.)
- Scaling describes how an implementation's performance changes as the workload increases.
- Speedup is what we use to express how much faster one implementation is than another. (Speedup = baseline time / Alternative time) Baseline == Our python, Alternative == Numpy/Torch.

## Objective

## Hardware and Software Environment
I'm using my own personal laptop, a MacbookPro with an M4 Max chip and 36Gb of RAM.

## Benchmark Methodology
- Operations
- Shapes
- Dtype
- Warmup
- Synchronization
- Timing and repetitions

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
- Hardware: CPU, GPU, RAM, OS, software versionss

## Results
- Elementwise Addition
- Matrix Multiplication

## Observations

### Element-wise addition
#### Python Vs Numpy
-> On 100 elements:
- Median Python time: 3.56 µs
- Median NumPy time: 0.44 µs
- Speedup = 8.1×

-> On 10_000 elements:
- Median Python time: 348.23 µs
- Median NumPy time: 2.08 µs
- Speedup = 167.4×

-> On 1_000_000:
- Median Python time: 35636.62 µs
- Median NumPy time: 378.17 µs
- Speedup = 94.2×

Observation: NumPy's speedup decreased from about 167× to 94× between 10,000 and 1,000,000 elements.<br>
Hypothesis: Memory-system effects or other overheads may contribute to the change.<br>
Evidence needed: More measurements, additional sizes, and potentially memory-bandwidth analysis.<br>

On this M4 Mac, for the tested one-million-element float32 addition workload, PyTorch CPU had a lower median execution time than NumPy in all three randomized-order benchmark runs.

## GPU executions
GPU runs operations in an async manner, so when the CPU assigns it to a task it needs to finish it can do and do other stuff while the GPU is working.
This breaks our stopwatch:
```python
start = time.perf_counter()

result = operation(A, B)

elapsed = time.perf_counter() - start
```
The GPU might still be calculating after the stopwatch has stopped.

## Synchronization
Pytorch provides this as a method which tells the CPU to wait until the queued MPS operations have completed before it stops the stopwatch.

Synchronization happens inside the timed interval, before timer start and after the GPU operation.
If you start your stopwatch before that operation finishes, your measurement might include time belonging to the previous operation.

Synchronization makes sure any previously queued GPU work has finished. That way, it doesn't contaminate the measurement of our current operation. The first synchronization doesn't guarantee that the current operation has started. It clears earlier work from the queue.

We want each measurement to begin with a clean GPU queue.

## Data mouvement
Moving data between CPU and GPU can distort benchmark results.

Also important note: printing a tensor can itself require its values to become available to the CPU.

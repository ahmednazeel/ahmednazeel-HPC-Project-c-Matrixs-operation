# Matrix Multiplication Project

## Overview
This project benchmarks matrix multiplication using:
- Custom C++ Matrix class (naïve O(n^3))
- Parallelized version with OpenMP
- Eigen library (optimized kernels)

## Benchmarks
| Method | 1000x1000 Multiplication | Speedup |
|--------|--------------------------|---------|
| Naïve class (-O3) | 8.13s | baseline |
| OpenMP class (-O3, -fopenmp) | ~2.5s | ~3× faster |
| Eigen (-O3) | 0.0596s | ~136× faster |

## Visualization
![Benchmark Results](benchmarks.png)

## How to Run
```bash
g++ main.cpp Matrix.cpp -I "C:/C++Libs/eigen-5.0.0" -fopenmp -O3 -march=native -o main.exe
./main.exe
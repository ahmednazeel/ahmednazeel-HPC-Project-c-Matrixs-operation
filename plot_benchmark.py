import matplotlib.pyplot as plt

methods = ["Naïve", "OpenMP", "Eigen"]
times = [8.13, 2.5, 0.0596]

plt.bar(methods, times, color=["red", "blue", "green"])
plt.ylabel("Time (seconds)")
plt.title("Matrix Multiplication (1000x1000) Benchmark")

for i, v in enumerate(times):
    plt.text(i, v + 0.1, f"{v:.3f}s", ha="center")

plt.savefig("benchmarks.png")
plt.show()
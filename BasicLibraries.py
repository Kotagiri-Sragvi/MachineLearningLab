import math
import statistics
import numpy as np
from scipy import stats

from DescriptiveStatistics import get_data


def demo_statistics(data):
    print("\n1. statistics")
    print(f"Mean               : {statistics.mean(data):.4f}")
    print(f"Median             : {statistics.median(data):.4f}")
    print(f"Mode               : {statistics.mode(data)}")
    print(f"Population Variance: {statistics.pvariance(data):.4f}")
    print(f"Population Std Dev : {statistics.pstdev(data):.4f}")
    if len(data) >= 2:
        print(f"Sample Variance    : {statistics.variance(data):.4f}")
        print(f"Sample Std Dev     : {statistics.stdev(data):.4f}")


def demo_math(data):
    print("\n2. math")
    first = data[0]
    total = sum(data)
    print(f"sqrt(sum)          : {math.sqrt(abs(total)):.4f}")
    print(f"ceil(first)        : {math.ceil(first)}")
    print(f"floor(first)       : {math.floor(first)}")
    if first > 0:
        print(f"log(first)         : {math.log(first):.4f}")
    # Sigmoid preview using math.exp (safe range check)
    x = max(min(first, 500), -500)
    sigmoid = 1 / (1 + math.exp(-x))
    print(f"sigmoid(first)     : {sigmoid:.4f}")


def demo_numpy(data):
    print("\n3. numpy")
    arr = np.array(data, dtype=float)
    print(f"Array              : {arr}")
    print(f"Shape              : {arr.shape}")
    print(f"Mean / Var / Std   : {np.mean(arr):.4f} / {np.var(arr):.4f} / {np.std(arr):.4f}")
    print(f"Min / Max          : {np.min(arr):.4f} / {np.max(arr):.4f}")
    print(f"Vectorized (x * 2) : {arr * 2}")
    print(f"Dot Product (x . x): {np.dot(arr, arr):.4f}")


def demo_scipy(data):
    print("\n4. scipy.stats")
    arr = np.array(data, dtype=float)
    mode_res = stats.mode(arr, keepdims=False)
    print(f"Mode (count)       : {mode_res.mode} (count={mode_res.count})")
    if len(arr) >= 2 and np.std(arr) != 0:
        print(f"Z-scores           : {np.round(stats.zscore(arr), 4)}")
        print(f"Skewness           : {stats.skew(arr):.4f}")
        print(f"Kurtosis           : {stats.kurtosis(arr):.4f}")
    else:
        print("Z-scores/Skewness  : Need at least 2 distinct values")


def main():
    print("Study of Python Basic Libraries for ML")
    data = get_data()

    demo_statistics(data)
    demo_math(data)
    demo_numpy(data)
    demo_scipy(data)


if __name__ == "__main__":
    main()

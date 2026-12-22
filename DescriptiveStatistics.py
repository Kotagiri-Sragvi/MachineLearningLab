import math

def get_data():
    while True:
        raw_input = input("Enter numbers separated by spaces (e.g., 10 20 20 30 40): ").strip()
        if not raw_input:
            print("Input cannot be empty. Please enter at least one number.")
            continue
        try:
            data = [float(x) for x in raw_input.split()]
            return data
        except ValueError:
            print("Invalid input detected. Please enter only numeric values separated by spaces.")

def calculate_mean(data):
    return sum(data) / len(data)

def calculate_median(data):
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2

    if n % 2 == 1:
        return sorted_data[mid]
    return (sorted_data[mid - 1] + sorted_data[mid]) / 2

def calculate_mode(data):
    freq = {}
    for value in data:
        freq[value] = freq.get(value, 0) + 1

    max_count = max(freq.values())
    if max_count == 1 or len(set(freq.values())) == 1:
        return None  # No distinct mode

    modes = [val for val, count in freq.items() if count == max_count]
    return sorted(modes)

def calculate_variance(data, sample=False):
    n = len(data)
    if sample and n < 2:
        raise ValueError("Sample variance requires at least 2 data points.")
    mean = calculate_mean(data)
    squared_diffs = sum((x - mean) ** 2 for x in data)
    divisor = (n - 1) if sample else n
    return squared_diffs / divisor

def calculate_std_dev(data, sample=False):
    return math.sqrt(calculate_variance(data, sample=sample))

def main():
    print("Central Tendency Measures and Measures of Dispersion Calculator")
    data = get_data()
    mean_val = calculate_mean(data)
    median_val = calculate_median(data)
    mode_val = calculate_mode(data)
    pop_var = calculate_variance(data, sample=False)
    pop_std = calculate_std_dev(data, sample=False)
    print("\nResults:")
    print(f"Dataset            : {data}")
    print(f"Count (N)          : {len(data)}")
    print(f"Mean               : {mean_val:.4f}")
    print(f"Median             : {median_val:.4f}")
    if mode_val is None:
        print("Mode               : No distinct mode")
    else:
        print(f"Mode               : {mode_val}")
    print(f"Population Variance: {pop_var:.4f}")
    print(f"Population Std Dev : {pop_std:.4f}")
    if len(data) >= 2:
        sample_var = calculate_variance(data, sample=True)
        sample_std = calculate_std_dev(data, sample=True)
        print(f"Sample Variance    : {sample_var:.4f}")
        print(f"Sample Std Dev     : {sample_std:.4f}")

if __name__ == "__main__":
    main()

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

def mean(data):
    return sum(data) / len(data)

def median(data):
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2

    if n % 2 == 1:
        return sorted_data[mid]
    return (sorted_data[mid - 1] + sorted_data[mid]) / 2

def mode(data):
    freq = {}
    for value in data:
        freq[value] = freq.get(value, 0) + 1

    max_count = max(freq.values())
    if max_count == 1 or len(set(freq.values())) == 1:
        return None  # No distinct mode

    modes = [val for val, count in freq.items() if count == max_count]
    return sorted(modes)

def variance(data, sample=False):
    n = len(data)
    if sample and n < 2:
        raise ValueError("Sample variance requires at least 2 data points.")
    vmean = mean(data)
    squared_diffs = sum((x - vmean) ** 2 for x in data)
    divisor = (n - 1) if sample else n
    return squared_diffs / divisor

def standard_deviation(data, sample=False):
    return math.sqrt(variance(data, sample=sample))

def main():
    print("Central Tendency Measures and Measures of Dispersion Calculator")
    data = get_data()
    print("\nResults:")
    print(f"Dataset                       : {data}")
    print(f"Count (n)                     : {len(data)}")
    print(f"Mean                          : {mean(data):.4f}")
    print(f"Median                        : {median(data):.4f}")
    if mode(data) is None:
        print("Mode                          : No distinct mode")
    else:
        print(f"Mode                          : {mode(data)}")
    print(f"Population Variance           : {variance(data,sample=False):.4f}")
    print(f"Population Standard Deviation : {standard_deviation(data,sample=False):.4f}")
    if len(data) >= 2:
        print(f"Sample Variance               : {variance(data,sample=True):.4f}")
        print(f"Sample Std Dev                : {standard_deviation(data,sample=True):.4f}")

if __name__ == "__main__":
    main()

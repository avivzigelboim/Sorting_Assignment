import random
import time
import statistics
import matplotlib.pyplot as plt
import argparse

def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def generate_random_array(size):
    return [random.randint(0, 1000000) for _ in range(size)]

def measure_time(sort_func, arr):
    start = time.perf_counter()
    sort_func(arr)
    end = time.perf_counter()
    return end - start

ALGORITHMS = {
    1: ("Bubble Sort", bubble_sort),
    2: ("Selection Sort", selection_sort),
    5: ("Quick Sort", quick_sort),
}

def run_random_experiment(algorithms, sizes, repetitions):
    results = {}
    for algorithm in algorithms:
        name, func = ALGORITHMS[algorithm]
        avg_time = []
        std_dev_time = []
        for size in sizes:
            times_for_size = []
            for _ in range(repetitions):
                arr = generate_random_array(size)
                t = measure_time(func, arr)
                times_for_size.append(t)
            avg_time.append(statistics.mean(times_for_size))
            std_dev_time.append(statistics.stdev(times_for_size) if repetitions > 1 else 0)
        results[name] = (avg_time, std_dev_time)
    return results

def plot_results(results, sizes, filename, title):
    plt.figure()
    for name in results:
        avg_time, std_dev_time = results[name]
        plt.errorbar(sizes, avg_time, yerr=std_dev_time, label=name, marker="o")
    plt.xlabel("Array size (n)")
    plt.ylabel("Runtime (seconds)")
    plt.title(title)
    plt.legend()
    plt.savefig(filename)
    plt.close()

def generate_nearly_sorted_array(size, noise_percent):
    arr = list(range(size))
    num_swaps = int(size * noise_percent / 100)
    for _ in range(num_swaps):
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        arr[i], arr[j] = arr[j], arr[i]
    return arr

def run_nearly_sorted_experiment(algorithms, sizes, repetitions, noise_percent):
    results = {}
    for algorithm in algorithms:
        name, func = ALGORITHMS[algorithm]
        avg_time = []
        std_dev_time = []
        for size in sizes:
            times_for_size = []
            for _ in range(repetitions):
                arr = generate_nearly_sorted_array(size, noise_percent)
                t = measure_time(func, arr)
                times_for_size.append(t)
            avg_time.append(statistics.mean(times_for_size))
            std_dev_time.append(statistics.stdev(times_for_size) if repetitions > 1 else 0)
        results[name] = (avg_time, std_dev_time)
    return results


def print_results(title, results, sizes):
    print(f"\n=== {title} ===")
    for name in results:
        avg_time, std_dev_time = results[name]
        print(f"\n{name}")
        print(f"{'Size':>10} {'Average Time':>18} {'Standard Deviation':>22}")
        print("-" * 52)
        for i in range(len(sizes)):
            print(f"{sizes[i]:>10} {avg_time[i]:>17.6f}s {std_dev_time[i]:>21.6f}s")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-a", nargs="+", type=int, required=True)
    parser.add_argument("-s", nargs="+", type=int, required=True)
    parser.add_argument("-e", type=int, required=True, choices=[1, 2])
    parser.add_argument("-r", type=int, required=True)
    args = parser.parse_args()
    results1 = run_random_experiment(args.a, args.s, args.r)
    plot_results(results1, args.s, "result1.png", "Runtime Comparison (Random Arrays)")
    print_results("Random Arrays - Report", results1, args.s)
    noise_percent = 5 if args.e == 1 else 20
    results2 = run_nearly_sorted_experiment(args.a, args.s, args.r, noise_percent)
    plot_results(results2, args.s, "result2.png", f"Runtime Comparison (Nearly Sorted, noise={noise_percent}%)")
    print_results(f"Nearly Sorted Arrays ({noise_percent}% noise) - Report", results2, args.s)

if __name__ == "__main__":
    main()
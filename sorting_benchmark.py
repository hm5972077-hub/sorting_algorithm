import random
import time
import statistics
import csv
import matplotlib.pyplot as plt


# -------------------- Sorting Algorithms --------------------

def heap_sort(arr):
    a = arr.copy()
    n = len(a)

    def heapify(size, root):
        largest = root
        left = 2 * root + 1
        right = 2 * root + 2

        if left < size and a[left] > a[largest]:
            largest = left
        if right < size and a[right] > a[largest]:
            largest = right

        if largest != root:
            a[root], a[largest] = a[largest], a[root]
            heapify(size, largest)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    # Move the maximum item to the end repeatedly
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        heapify(end, 0)

    return a


def quick_sort(arr):
    a = arr.copy()

    def partition(low, high):
        pivot = a[high]
        i = low - 1

        for j in range(low, high):
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]

        a[i + 1], a[high] = a[high], a[i + 1]
        return i + 1

    def sort(low, high):
        # Iterative-style recursion control avoids deep recursion
        while low < high:
            p = partition(low, high)

            # Recurse on the smaller side first to limit stack depth
            if p - low < high - p:
                sort(low, p - 1)
                low = p + 1
            else:
                sort(p + 1, high)
                high = p - 1

    sort(0, len(a) - 1)
    return a


def merge_sort(arr):
    a = arr.copy()

    def sort(items):
        if len(items) <= 1:
            return items

        mid = len(items) // 2
        left = sort(items[:mid])
        right = sort(items[mid:])

        merged = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    return sort(a)


# -------------------- Benchmark --------------------

ALGORITHMS = {
    "Heap Sort": heap_sort,
    "Quick Sort": quick_sort,
    "Merge Sort": merge_sort,
}

# Adjust these sizes if the computer is slow.
SIZES = [500, 1000, 2000, 4000, 8000]
REPEATS = 3
SEED = 42


def benchmark():
    random.seed(SEED)
    results = {name: [] for name in ALGORITHMS}
    rows = []

    for size in SIZES:
        # Every algorithm receives exactly the same input for this size.
        data = [random.randint(0, 1_000_000) for _ in range(size)]
        expected = sorted(data)

        print(f"\nTesting array size: {size}")

        for name, algorithm in ALGORITHMS.items():
            times = []

            for _ in range(REPEATS):
                start = time.perf_counter()
                output = algorithm(data)
                elapsed = time.perf_counter() - start

                # Check correctness outside the measured time.
                assert output == expected, f"{name} returned an incorrect result"
                times.append(elapsed)

            median_time = statistics.median(times)
            results[name].append(median_time)
            rows.append([size, name, median_time])

            print(f"{name:12s}: {median_time:.6f} seconds")

    # Save raw results
    with open("sorting_benchmark_results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Input Size", "Algorithm", "Median Time (seconds)"])
        writer.writerows(rows)

    # Plot benchmark results
    plt.figure(figsize=(9, 5))
    for name, times in results.items():
        plt.plot(SIZES, times, marker="o", linewidth=2, label=name)

    plt.title("Heap Sort vs Quick Sort vs Merge Sort")
    plt.xlabel("Number of Elements")
    plt.ylabel("Median Execution Time (seconds)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("sorting_benchmark.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    benchmark()

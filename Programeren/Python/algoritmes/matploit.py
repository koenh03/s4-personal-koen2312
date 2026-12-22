import random
import statistics
import matplotlib.pyplot as plt

# -------------------- QuickSort 1: standaard pivot --------------------
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    comparisons = 0

    for j in range(low, high):
        comparisons += 1
        if arr[j] < pivot:
            i += 1
            swap(arr, i, j)

    swap(arr, i + 1, high)
    return i + 1, comparisons

def QuickSort(arr, low, high):
    total_comparisons = 0
    if low < high:
        pi, comps = partition(arr, low, high)
        total_comparisons += comps
        total_comparisons += QuickSort(arr, low, pi - 1)
        total_comparisons += QuickSort(arr, pi + 1, high)
    return total_comparisons

# -------------------- QuickSort 2: min als pivot --------------------
def partition_min_pivot(arr, low, high):
    comparisons = 0

    min_index = low
    for i in range(low + 1, high + 1):
        comparisons += 1
        if arr[i] < arr[min_index]:
            min_index = i

    swap(arr, min_index, high)
    pivot = arr[high]

    i = low - 1
    for j in range(low, high):
        comparisons += 1
        if arr[j] < pivot:
            i += 1
            swap(arr, i, j)

    swap(arr, i + 1, high)
    return i + 1, comparisons

def QuickSortMinPivot(arr, low, high):
    total_comparisons = 0
    if low < high:
        pi, comps = partition_min_pivot(arr, low, high)
        total_comparisons += comps
        total_comparisons += QuickSortMinPivot(arr, low, pi - 1)
        total_comparisons += QuickSortMinPivot(arr, pi + 1, high)
    return total_comparisons

# -------------------- Hulpfuncties --------------------
def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]

def test_algoritmes(num_runs, list_lengths):
    results_standard = {"mean": [], "std": []}
    results_min = {"mean": [], "std": []}

    for L in list_lengths:
        comps_standard = []
        comps_min = []

        for _ in range(num_runs):
            base = random.sample(range(L * 10), L)
            arr1 = base.copy()
            arr2 = base.copy()

            comps_standard.append(QuickSort(arr1, 0, L - 1))
            comps_min.append(QuickSortMinPivot(arr2, 0, L - 1))

        results_standard["mean"].append(statistics.mean(comps_standard))
        results_standard["std"].append(statistics.stdev(comps_standard))

        results_min["mean"].append(statistics.mean(comps_min))
        results_min["std"].append(statistics.stdev(comps_min))

    return results_standard, results_min

# -------------------- Plotten --------------------
def plot_results(list_lengths, results_standard, results_min):
    plt.figure(figsize=(10, 6))

    # Plot standaard QuickSort
    plt.plot(list_lengths, results_standard["mean"], label="Standaard pivot", color='blue')
    plt.fill_between(list_lengths,
                     [m - s for m, s in zip(results_standard["mean"], results_standard["std"])],
                     [m + s for m, s in zip(results_standard["mean"], results_standard["std"])],
                     color='blue', alpha=0.2)

    # Plot min-pivot QuickSort
    plt.plot(list_lengths, results_min["mean"], label="Min als pivot", color='red')
    plt.fill_between(list_lengths,
                     [m - s for m, s in zip(results_min["mean"], results_min["std"])],
                     [m + s for m, s in zip(results_min["mean"], results_min["std"])],
                     color='red', alpha=0.2)

    plt.xlabel("Array-grootte (L)")
    plt.ylabel("Gemiddeld aantal vergelijkingen")
    plt.title("Vergelijking van QuickSort varianten")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# -------------------- Run --------------------
if __name__ == "__main__":
    list_lengths = list(range(5, 105, 5))  # van 5 t/m 100
    num_runs = 50

    results_std, results_min = test_algoritmes(num_runs, list_lengths)
    plot_results(list_lengths, results_std, results_min)



# Standaard quicksort is een O(n log n)
# Slechte keuze van pivot kan in het slechtste geval leiden tot O(n²)
# Min-pivot QuickSort in het slechtste geval gedrag (O(n²))


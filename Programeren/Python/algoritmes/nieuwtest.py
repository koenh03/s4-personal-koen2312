import random
import statistics
import matplotlib.pyplot as plt
import statistics as stats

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

# -------------------- QuickSort 3: mediaan als pivot --------------------

def median_of_three(arr, low, high):
    mid = (low + high) // 2
    trio = [(arr[low], low), (arr[mid], mid), (arr[high], high)]
    trio.sort()
    return trio[1][1]

def partition_median_pivot(arr, low, high):
    comparisons = 0

    median_index = median_of_three(arr, low, high)
    swap(arr, median_index, high)
    pivot = arr[high]

    i = low - 1
    for j in range(low, high):
        comparisons += 1
        if arr[j] < pivot:
            i += 1
            swap(arr, i, j)

    swap(arr, i + 1, high)
    return i + 1, comparisons

def QuickSortMedianPivot(arr, low, high):
    total_comparisons = 0
    if low < high:
        pi, comps = partition_median_pivot(arr, low, high)
        total_comparisons += comps
        total_comparisons += QuickSortMedianPivot(arr, low, pi - 1)
        total_comparisons += QuickSortMedianPivot(arr, pi + 1, high)
    return total_comparisons

# -------------------- Utility --------------------
def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]

def test_algoritmes(num_runs, list_lengths):
    results = {
        "standard": {"mean": [], "std": []},
        "min": {"mean": [], "std": []},
        "median": {"mean": [], "std": []}
    }

    for L in list_lengths:
        comps_std = []
        comps_min = []
        comps_median = []

        for _ in range(num_runs):
            base = random.sample(range(L * 10), L)
            comps_std.append(QuickSort(base.copy(), 0, L - 1))
            comps_min.append(QuickSortMinPivot(base.copy(), 0, L - 1))
            comps_median.append(QuickSortMedianPivot(base.copy(), 0, L - 1))

        for name, comps in zip(["standard", "min", "median"],
                               [comps_std, comps_min, comps_median]):
            results[name]["mean"].append(statistics.mean(comps))
            results[name]["std"].append(statistics.stdev(comps))

    return results

# -------------------- Plot --------------------
def plot_results(list_lengths, results):
    plt.figure(figsize=(10, 6))

    colors = {
        "standard": "blue",
        "min": "red",
        "median": "green"
    }
    labels = {
        "standard": "Standaard pivot (laatste element)",
        "min": "Minimum als pivot",
        "median": "Mediaan als pivot"
    }

    for key in results:
        means = results[key]["mean"]
        stds = results[key]["std"]
        plt.plot(list_lengths, means, label=labels[key], color=colors[key])
        plt.fill_between(list_lengths,
                         [m - s for m, s in zip(means, stds)],
                         [m + s for m, s in zip(means, stds)],
                         color=colors[key], alpha=0.2)

    plt.xlabel("Array-grootte (L)")
    plt.ylabel("Gemiddeld aantal vergelijkingen")
    plt.title("Vergelijking van QuickSort varianten")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# -------------------- Run --------------------
if __name__ == "__main__":
    list_lengths = list(range(5, 105, 5))  # Groottes van 5 t/m 100
    num_runs = 50  # Aantal herhalingen per grootte

    results = test_algoritmes(num_runs, list_lengths)
    plot_results(list_lengths, results)



# Nee, niet de exacte mediaan, want:
# Het vinden van de exacte mediaan kost O(n) tijd
#
# QuickSort verliest zijn efficiëntievoordeel (van O(n log n))
#
# Het algoritme wordt trager dan alternatieven zoals MergeSort (die altijd O(n log n) is)
#
# Ja, als je een benadering zoals median-of-three gebruikt, want:
# Je krijgt beter gebalanceerde partities dan met een willekeurige of vaste pivot
#
# Je houdt de O(n log n) efficiëntie van QuickSort in stand


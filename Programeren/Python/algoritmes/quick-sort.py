import numpy as np
import random
from statistics import median
import matplotlib.pyplot as plt
import time

# --- Quicksort with random pivot ---
def quicksort_random(arr):
    comparisons = [0]

    # Bijhouden van sort in lijst

    def quicksort(a, lo, hi):
        if lo < hi:
            p = partition(a, lo, hi)
            quicksort(a, lo, p - 1)
            quicksort(a, p + 1, hi)
        # Sorteert de lijst recursief, kietst de pivot positie en verdeelt de lijst.

    def partition(a, lo, hi):
        pivot_index = random.randint(lo, hi)
        # Kiest een random pivot nummer tussen hoog en laag
        a[hi], a[pivot_index] = a[pivot_index], a[hi]
        pivot = a[hi]
        # Slaat de pivot op.

        i = lo
        for j in range(lo, hi):
            # Gaat door de lijst heen tussen laag en hoog
            comparisons[0] += 1
            if a[j] < pivot:
                # als a[j] klijner is verwissel dan met a[i]
                # daarna verhoog i
                a[i], a[j] = a[j], a[i]
                i += 1
        a[i], a[hi] = a[hi], a[i]
        # Set de pivot op zijn definitieve plek
        return i

    a_copy = arr.copy()
    quicksort(a_copy, 0, len(a_copy) - 1)
    return a_copy, comparisons[0]
    # Maakt een kopie van de orginelee array zodat hij niet overschreven word.


# --- Quicksort with min pivot ---
def quicksort_min_pivot(arr):
    comparisons = [0]

    # Bijhouden van sort in lijst

    def quicksort(a, lo, hi):
        if lo < hi:
            return
        p = partition(a, lo, hi)

        # Voorkom eindeloze recursie door alleen door te gaan als er echte splitsing is
        if p == lo and all(x == a[lo] for x in a[lo:hi + 1]):
            return
        quicksort(a, lo, p - 1)
        quicksort(a, p + 1, hi)

    def partition(a, lo, hi):
        sub = a[lo:hi + 1]
        min_val = min(sub)
        # Zoekt het kleinste getal in de lijst

        for i in range(lo, hi + 1):
            if a[i] == min_val:
                min_index = i
                break
        # Zoekt de eerste i met de kleinste getal

        a[hi], a[min_index] = a[min_index], a[hi]
        pivot = a[hi]
        # Verplaatst de kleinste waarde naar het einde.

        i = lo
        for j in range(lo, hi):
            comparisons[0] += 1
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                i += 1
        # Loopt door elk element heen met de pivot, verplaast element wat kleinder is dan de pivot links.

        a[i], a[hi] = a[hi], a[i]
        return i
        # Zet de pivot op de juiste plaats en return die index.

    a_copy = arr.copy()
    quicksort(a_copy, 0, len(a_copy) - 1)
    return a_copy, comparisons[0]
    # Maakt een kopie van de orginelee array zodat hij niet overschreven word.


# --- Quicksort with median pivot ---
def quicksort_median_pivot(arr):
    comparisons = [0]

    # Bijhouden van sort in lijst

    def quicksort(a, lo, hi):
        if lo < hi:
            p = partition(a, lo, hi)
            if p == hi:
                p -= 1
            quicksort(a, lo, p - 1)
            quicksort(a, p + 1, hi)
        # Sorteert de lijst recursief, kietst de pivot positie en verdeelt de lijst.

    def partition(a, lo, hi):
        med_val = median(a[lo:hi + 1])
        # kiest de mediaan als pivot

        for i in range(lo, hi + 1):
            if a[i] == med_val:
                a[hi], a[i] = a[i], a[hi]
                break
        # Zoekt de index vna de mediaanwaarde ne zet deze op de laatste positie.

        pivot = a[hi]
        i = lo
        for j in range(lo, hi):
            comparisons[0] += 1
            if a[j] < pivot:
                a[i], a[j] = a[j], a[i]
                i += 1
        # Loopt door de elementen en vergelijkt deze met de pivot

        a[i], a[hi] = a[hi], a[i]
        return i
        # zet de pivot op de juiste plek

    a_copy = arr.copy()
    quicksort(a_copy, 0, len(a_copy) - 1)
    return a_copy, comparisons[0]
    # Maakt een kopie van de orginelee array zodat hij niet overschreven word.


# --- Test for comparisons ---
def test_comparisons(func, L, X):
    results = []
    for _ in range(X):
        rand_arr = np.random.randint(0, 10000, size=L)
        _, comps = func(rand_arr)
        results.append(comps)
    return np.mean(results), np.std(results)


# --- Test for runtime ---
def test_runtime(func, L, X):
    times = []
    for _ in range(X):
        rand_arr = np.random.randint(0, 10000, size=L)
        start = time.time()
        func(rand_arr)
        end = time.time()
        times.append(end - start)
    return np.mean(times), np.std(times)


# --- Plotting comparison results ---
def plot_comparisons():
    sizes = [100, 200, 400, 800, 1600]
    X = 30
    avg_random, std_random = [], []
    avg_min, std_min = [], []
    avg_median, std_median = [], []

    for L in sizes:
        print(f"Comparisons test for size {L}")
        m, s = test_comparisons(quicksort_random, L, X)
        avg_random.append(m)
        std_random.append(s)

        m, s = test_comparisons(quicksort_min_pivot, L, X)
        avg_min.append(m)
        std_min.append(s)

        m, s = test_comparisons(quicksort_median_pivot, L, X)
        avg_median.append(m)
        std_median.append(s)

    plt.figure(figsize=(10, 6))
    plt.errorbar(sizes, avg_random, yerr=std_random, label="Random pivot", capsize=4)
    plt.errorbar(sizes, avg_min, yerr=std_min, label="Min pivot", capsize=4)
    plt.errorbar(sizes, avg_median, yerr=std_median, label="Median pivot", capsize=4)
    plt.xlabel("Array size")
    plt.ylabel("Average number of comparisons")
    plt.title("Comparison Count vs Array Size")
    plt.legend()
    plt.grid(True)
    plt.show()


# --- Plotting runtime results ---
def plot_runtimes():
    sizes = [100, 200, 400, 800, 1600]
    X = 30
    avg_random, std_random = [], []
    avg_min, std_min = [], []
    avg_median, std_median = [], []

    for L in sizes:
        print(f"Runtime test for size {L}")
        m, s = test_runtime(quicksort_random, L, X)
        avg_random.append(m)
        std_random.append(s)

        m, s = test_runtime(quicksort_min_pivot, L, X)
        avg_min.append(m)
        std_min.append(s)

        m, s = test_runtime(quicksort_median_pivot, L, X)
        avg_median.append(m)
        std_median.append(s)

    plt.figure(figsize=(10, 6))
    plt.errorbar(sizes, avg_random, yerr=std_random, label="Random pivot", capsize=4)
    plt.errorbar(sizes, avg_min, yerr=std_min, label="Min pivot", capsize=4)
    plt.errorbar(sizes, avg_median, yerr=std_median, label="Median pivot", capsize=4)
    plt.xlabel("Array size")
    plt.ylabel("Average runtime (s)")
    plt.title("Runtime vs Array Size")
    plt.legend()
    plt.grid(True)
    plt.show()


# --- Main run ---
if __name__ == "__main__":
    print("Running comparison tests...")
    plot_comparisons()
    print("Running runtime tests...")
    plot_runtimes()

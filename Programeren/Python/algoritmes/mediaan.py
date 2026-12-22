import statistics


def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]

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


if __name__ == "__main__":
    arr = [3, 6, 8, 10, 1, 2, 1]
    print("Original array:", arr)
    comparisons = QuickSortMedianPivot(arr, 0, len(arr) - 1)
    print("Sorted array:", arr)
    print("Total comparisons:", comparisons)

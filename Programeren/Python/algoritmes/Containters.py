import sys
import time
import numpy as np
from statistics import median
import statistics as stats
import matplotlib.pyplot as plt
import random
import statistics

#####
# Opgave1
#####

# class myStack:
#
#
#     def __init__(self, capacity: int):
#
#         self.capacity = capacity
#         self.stack = np.zeros(capacity, dtype=np.int32)
#         self.top = -1
#
#     def getSize(self):
#
#         return self.size
#
#     def push(self, value: int) -> bool:
#
#         if self.top >= self.capacity - 1:
#             return False
#         self.top += 1
#         self.stack[self.top] = value
#         return True
#
#     def pop(self) -> int:
#
#         if self.top == -1:
#             return -1
#         value = self.stack[self.top]
#         self.top -= 1
#         return value
#
#     def peek(self) -> int:
#
#         if self.top == -1:
#             return -1
#         return self.stack[self.top]
#
#     def is_empty(self) -> bool:
#
#         return self.top == -1
#
#     def is_full(self) -> bool:
#
#         return self.top == self.capacity - 1
#
#     def doubleCapacity(self):
#
#         new_capcity = self.capacity * 2
#         new_stack = np.zeros(new_capcity, dtype=np.int32)
#         new_stack[:self.capacity] = self.stack
#         self.stack = new_stack
#         self.capacity = new_capcity
#
#
#
# s = myStack(5)
#
# assert s.capacity == 5, "Capacity not set correctly."
# assert isinstance(s.stack, np.ndarray), "Stack is not a numpy array."
# assert s.stack.shape == (5,), "Stack does not have the correct shape."
# assert s.stack.dtype == np.int32, "Stack does not have the correct dtype."
# assert np.all(s.stack == 0), "Stack is not initialized with zeros."
# assert s.top == -1, "Top index is not initialized to -1."

#####
# Opgave 2
#####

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

####
# Opgave 3
####


# # === BUCKET PRIORITY QUEUE ===
# class BucketPriorityQueue:
#     def __init__(self, max_priority):
#         # Initialiseert buckets voor elke prioriteit van 0 tot max_priority
#         # Tijdcomplexiteit: O(P) waarbij P = max_priority
#         self.max_priority = max_priority
#         self.buckets = [[] for _ in range(max_priority + 1)]
#
#     def insert(self, item, priority):
#         # Voeg item toe aan juiste bucket op basis van prioriteit
#         # Tijdcomplexiteit: O(1)
#         if 0 <= priority <= self.max_priority:
#             self.buckets[priority].append(item)
#         else:
#             raise ValueError("Priority out of range")
#
#     def pop(self):
#         # Zoek eerste niet-lege bucket en verwijder eerste element
#         # Tijdcomplexiteit: O(P) in het slechtste geval
#         for priority in range(self.max_priority + 1):
#             if self.buckets[priority]:
#                 return self.buckets[priority].pop(0)
#         raise IndexError("Priority queue is empty")
#
#     def contains(self, item):
#         # Zoek in alle buckets naar het item
#         # Tijdcomplexiteit: O(P * B), B = gemiddelde bucketlengte
#         for bucket in self.buckets:
#             if item in bucket:
#                 return True
#         return False
#
#     def remove(self, item):
#         # Zoek item en verwijder uit bijbehorende bucket
#         # Tijdcomplexiteit: O(P * B)
#         for bucket in self.buckets:
#             if item in bucket:
#                 bucket.remove(item)
#                 return True
#         return False
#
#     def is_empty(self):
#         # Controleer of alle buckets leeg zijn
#         # Tijdcomplexiteit: O(P)
#         return all(len(bucket) == 0 for bucket in self.buckets)
#
#
# # === AVL TREE PRIORITY QUEUE ===
# class AVLNode:
#     def __init__(self, key, items=None):
#         # AVL-node bevat key (prioriteit) en een lijst items
#         self.key = key
#         self.items = items if items else []
#         self.left = None
#         self.right = None
#         self.height = 1
#
#
# class AVLTreePriorityQueue:
#     def __init__(self):
#         self.root = None
#
#     def height(self, node):
#         return node.height if node else 0
#
#     def update_height(self, node):
#         node.height = 1 + max(self.height(node.left), self.height(node.right))
#
#     def balance_factor(self, node):
#         return self.height(node.left) - self.height(node.right)
#
#     def rotate_right(self, y):
#         # Rechter-rotatie voor AVL balancing
#         x = y.left
#         T2 = x.right
#         x.right = y
#         y.left = T2
#         self.update_height(y)
#         self.update_height(x)
#         return x
#
#     def rotate_left(self, x):
#         # Linker-rotatie voor AVL balancing
#         y = x.right
#         T2 = y.left
#         y.left = x
#         x.right = T2
#         self.update_height(x)
#         self.update_height(y)
#         return y
#
#     def rebalance(self, node):
#         # Herbalanceer AVL-node na insert of delete
#         self.update_height(node)
#         bf = self.balance_factor(node)
#         if bf > 1:
#             if self.balance_factor(node.left) < 0:
#                 node.left = self.rotate_left(node.left)
#             return self.rotate_right(node)
#         if bf < -1:
#             if self.balance_factor(node.right) > 0:
#                 node.right = self.rotate_right(node.right)
#             return self.rotate_left(node)
#         return node
#
#     def _insert(self, node, key, item):
#         # Recursieve insert in AVL-tree
#         if not node:
#             return AVLNode(key, [item])
#         if key < node.key:
#             node.left = self._insert(node.left, key, item)
#         elif key > node.key:
#             node.right = self._insert(node.right, key, item)
#         else:
#             node.items.append(item)
#             return node
#         return self.rebalance(node)
#
#     def insert(self, item, priority):
#         # Voeg item toe met gegeven prioriteit
#         # Tijdcomplexiteit: O(log N)
#         self.root = self._insert(self.root, priority, item)
#
#     def _pop_min(self, node):
#         # Zoek en verwijder item met laagste prioriteit
#         if not node.left:
#             item = node.items.pop(0)
#             if not node.items:
#                 return node.right, item
#             return node, item
#         node.left, item = self._pop_min(node.left)
#         return self.rebalance(node), item
#
#     def pop(self):
#         # Verwijder item met laagste prioriteit
#         # Tijdcomplexiteit: O(log N)
#         if not self.root:
#             raise IndexError("Queue is empty")
#         self.root, item = self._pop_min(self.root)
#         return item
#
#     def is_empty(self):
#         return self.root is None
#
#     def _contains(self, node, item):
#         # Recursieve zoektocht naar item
#         if not node:
#             return False
#         if item in node.items:
#             return True
#         return self._contains(node.left, item) or self._contains(node.right, item)
#
#     def contains(self, item):
#         # Tijdcomplexiteit: O(N) in slechtste geval
#         return self._contains(self.root, item)
#
#     def _remove(self, node, item):
#         # Verwijder item uit AVL-tree
#         if not node:
#             return None, False
#         found = False
#         if item in node.items:
#             node.items.remove(item)
#             found = True
#             if not node.items:
#                 if not node.left:
#                     return node.right, True
#                 elif not node.right:
#                     return node.left, True
#                 succ = node.right
#                 while succ.left:
#                     succ = succ.left
#                 node.key = succ.key
#                 node.items = succ.items
#                 node.right, _ = self._remove(node.right, succ.items[0])
#         else:
#             node.left, found = self._remove(node.left, item)
#             if not found:
#                 node.right, found = self._remove(node.right, item)
#         return self.rebalance(node), found
#
#     def remove(self, item):
#         # Tijdcomplexiteit: gemiddeld O(log N), worst-case O(N)
#         self.root, found = self._remove(self.root, item)
#         return found
#
#
# # === BENCHMARK FUNCTIE MET PLOTTING ===
# def benchmark_queues(sizes, max_priority=50):
#     # Meet tijd per operatie voor beide datastructuren
#     bucket_times = {"insert": [], "contains": [], "remove": [], "pop": []}
#     avl_times = {"insert": [], "contains": [], "remove": [], "pop": []}
#
#     for x in sizes:
#         y = x // 10
#         z = x // 10
#         items = [f"taak{i}" for i in range(x)]
#         priorities = [random.randint(0, max_priority) for _ in range(x)]
#
#         # Bucket Queue metingen
#         pq = BucketPriorityQueue(max_priority)
#         start = time.time()
#         for item, prio in zip(items, priorities):
#             pq.insert(item, prio)
#         bucket_times["insert"].append(time.time() - start)
#
#         sample_y = random.sample(items, y)
#         start = time.time()
#         for item in sample_y:
#             pq.contains(item)
#         bucket_times["contains"].append(time.time() - start)
#
#         sample_z = random.sample(items, z)
#         start = time.time()
#         for item in sample_z:
#             pq.remove(item)
#         bucket_times["remove"].append(time.time() - start)
#
#         start = time.time()
#         while not pq.is_empty():
#             pq.pop()
#         bucket_times["pop"].append(time.time() - start)
#
#         # AVL Tree metingen
#         pq = AVLTreePriorityQueue()
#         start = time.time()
#         for item, prio in zip(items, priorities):
#             pq.insert(item, prio)
#         avl_times["insert"].append(time.time() - start)
#
#         sample_y = random.sample(items, y)
#         start = time.time()
#         for item in sample_y:
#             pq.contains(item)
#         avl_times["contains"].append(time.time() - start)
#
#         sample_z = random.sample(items, z)
#         start = time.time()
#         for item in sample_z:
#             pq.remove(item)
#         avl_times["remove"].append(time.time() - start)
#
#         start = time.time()
#         while not pq.is_empty():
#             pq.pop()
#         avl_times["pop"].append(time.time() - start)
#
#     return sizes, bucket_times, avl_times
#
#
# # Plot resultaten
# def plot_results(sizes, bucket, avl):
#     operations = ["insert", "contains", "remove", "pop"]
#     for op in operations:
#         plt.figure(figsize=(8, 5))
#         plt.plot(sizes, bucket[op], label="Bucket Queue", marker='o')
#         plt.plot(sizes, avl[op], label="AVL Tree Queue", marker='s')
#         plt.xlabel("Aantal elementen (X)")
#         plt.ylabel("Tijd (seconden)")
#         plt.title(f"Performance vergelijking: {op}")
#         plt.legend()
#         plt.grid(True)
#         plt.tight_layout()
#         plt.show()
#
# sizes = [1000, 2000, 4000, 8000]
# sizes, bucket_results, avl_results = benchmark_queues(sizes)
# plot_results(sizes, bucket_results, avl_results)


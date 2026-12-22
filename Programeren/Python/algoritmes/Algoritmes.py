import sys
import time
import numpy as np
import statistics as stats
from statistics import mean, stdev
import matplotlib.pyplot as plt
import random

# Functie voor een numpy array met random integers (0 tot en met 99)
def random_int_array(length):
    return np.random.randint(0, high=100, size=length, dtype="l")

def randomint():
    return np.random.randint(0, 20)


# # Eigen implementatie: my_max (lineaire scan)
# def my_max(int_array):
#     result = int_array[0]
#     for x in int_array:
#         result = result if x <= result else x
#     return result
#
# def max2(int_array):
#     for x in int_array:
#         is_max = True
#         for y in int_array:
#             if y > x:
#                 is_max = False
#         if is_max:
#             return x
#
#
# mean_my2_max = []
# stdev_my2_max = []
# mean_my_max = []
# stdev_my_max = []
# meetpunten = list(range(5, 251, 5))
# for i in meetpunten:
#     std = []
#     my = []
#     for _ in range(200): # 200 metingen per datapunt, probeer hier mee te experimenteren voor een beter beeld
#         arr = random_int_array(i)
#         t1 = time.perf_counter()
#         _ = max(arr)
#         t2 = time.perf_counter()
#         std.append(t2 - t1)
#
#         t1 = time.perf_counter()
#         _ = my_max(arr)
#         t2 = time.perf_counter()
#         my.append(t2 - t1)
#     mean_my2_max.append(stats.mean(std))
#     stdev_my2_max.append(stats.stdev(std))
#     mean_my_max.append(stats.mean(my))
#     stdev_my_max.append(stats.stdev(my))
#
# # En dan de plot-code gemaakt met Matplotlib
# # Zie bijvoorbeeld de tutorial: https://matplotlib.org/tutorials/introductory/pyplot.html
# plt.figure(figsize=(10,6))
# plt.plot(meetpunten, mean_my2_max, "b-", label="max2 max")
# plt.fill_between(meetpunten,
#                  np.array(mean_my2_max) - np.array(stdev_my2_max),
#                  np.array(mean_my2_max) + np.array(stdev_my2_max),
#                  color="b", alpha=0.3)
# plt.plot(meetpunten, mean_my_max, "r-", label="my_max")
# plt.fill_between(meetpunten,
#                  np.array(mean_my_max) - np.array(stdev_my_max),
#                  np.array(mean_my_max) + np.array(stdev_my_max),
#                  color="r", alpha=0.3)
# plt.xlabel("Aantal elementen")
# plt.ylabel("Tijd (seconden)")
# plt.legend()
# plt.title("Runtime vergelijking: Python max vs my_max")
# plt.show()
#
# print("""
# Ah, kennelijk was mijn implementatie toch niet echt sneller...
# Voor hele kleine arrays doet hij het misschien net ietsje beter, maar zeker niet voor grotere inputs.
#
# Opmerking: Beide methoden tonen een lineaire groei (O(n)).
# """)
# print("")


##
## opdracht 2
##

# def std_find(x, array):
#     lst = list(array)
#     try:
#         i = lst.index(x)
#     except:
#         i = -1
#     return i
#
# def my_std_find(x, array):
#     try:
#         for i in range(len(array)):
#             if array[i] == x:
#                 return i
#         return -1
#     except:
#         i = -1
#     return i
#
# mean_my2_max = []
# stdev_my2_max = []
# mean_my_std_find = []
# stdev_my_std_find = []
# meetpunten = list(range(5, 251, 5))
# for i in meetpunten:
#     std = []
#     my = []
#     for _ in range(200): # 200 metingen per datapunt, probeer hier mee te experimenteren voor een beter beeld
#         arr = random_int_array(i)
#         t1 = time.perf_counter()
#         _ = std_find(9,arr)
#         t2 = time.perf_counter()
#         std.append(t2 - t1)
#
#         t1 = time.perf_counter()
#         _ = my_std_find(9,arr)
#         t2 = time.perf_counter()
#         my.append(t2 - t1)
#     mean_my2_max.append(stats.mean(std))
#     stdev_my2_max.append(stats.stdev(std))
#     mean_my_std_find.append(stats.mean(my))
#     stdev_my_std_find.append(stats.stdev(my))
#
# # En dan de plot-code gemaakt met Matplotlib
# # Zie bijvoorbeeld de tutorial: https://matplotlib.org/tutorials/introductory/pyplot.html
# plt.figure(figsize=(10,6))
# plt.plot(meetpunten, mean_my2_max, "b-", label="std_find")
# plt.fill_between(meetpunten,
#                  np.array(mean_my2_max) - np.array(stdev_my2_max),
#                  np.array(mean_my2_max) + np.array(stdev_my2_max),
#                  color="b", alpha=0.3)
# plt.plot(meetpunten, mean_my_std_find, "r-", label="my_std_find")
# plt.fill_between(meetpunten,
#                  np.array(mean_my_std_find) - np.array(stdev_my_std_find),
#                  np.array(mean_my_std_find) + np.array(stdev_my_std_find),
#                  color="r", alpha=0.3)
# plt.xlabel("Aantal elementen")
# plt.ylabel("Tijd (seconden)")
# plt.legend()
# plt.title("Runtime vergelijking: Python std_find vs my_std_find")
# plt.show()
#
#
# # De worst case scenario is O(n) omdat je een constante factor mag weg strepen.
# # In de het beste geval is het O(1)
#
#
#
# # Test de functie
# std_find(9, np.array([1, 3, 4]))
#
# assert std_find(9, np.array([1, 3, 4])) == -1, "Nee, die zit er niet in..."
# assert std_find(4, np.array([1, 3, 4])) == 2, "Nee, die zit er juist wel in..."
#
# arr = random_int_array(1000)
# print("Array:", arr)
# print("Index van 50 (indien aanwezig):", std_find(50, arr))
# print("Index van 999 (niet aanwezig):", std_find(999, arr))

##
## odpracht 3
##

# fibint = 0
# fibMint = 0
#
# def rec_fibonacci(n):
#     global fibint
#     fibint += 1
#     if n == 0:
#         return 0
#     elif n <= 2:
#         return 1
#     else:
#         return rec_fibonacci(n - 1) + rec_fibonacci(n - 2)
#
# def fibonacci_memo(n, memo={}):
#     global fibMint
#     fibMint += 1
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     elif n in memo:
#         return memo[n]
#     else:
#         result = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
#         memo[n] = result
#         return result
#
# mean_my2_fibonacci = []
# stdev_my2_fibonacci = []
# mean_my_fibonacci_memo = []
# stdev_my_fibonacci_memo = []
# meetpunten = list(range(5, 35, 5))
# for i in meetpunten:
#     std = []
#     my = []
#     for _ in range(20):
#         n = i
#         t1 = time.perf_counter()
#         _ = rec_fibonacci(n)
#         print(_)
#         t2 = time.perf_counter()
#         std.append(t2 - t1)
#
#         t1 = time.perf_counter()
#         _ = fibonacci_memo(n)
#         print(_)
#         t2 = time.perf_counter()
#         my.append(t2 - t1)
#
#     mean_my2_fibonacci.append(stats.mean(std))
#     stdev_my2_fibonacci.append(stats.stdev(std))
#     mean_my_fibonacci_memo.append(stats.mean(my))
#     stdev_my_fibonacci_memo.append(stats.stdev(my))
#
#
# plt.figure(figsize=(10,6))
# plt.plot(meetpunten, mean_my2_fibonacci, "b-", label="fibonacci")
# plt.fill_between(meetpunten,
#                  np.array(mean_my2_fibonacci) - np.array(stdev_my2_fibonacci),
#                  np.array(mean_my2_fibonacci) + np.array(stdev_my2_fibonacci),
#                  color="b", alpha=0.3)
# plt.plot(meetpunten, mean_my_fibonacci_memo, "r-", label="fibonacci_memo")
# plt.fill_between(meetpunten,
#                  np.array(mean_my_fibonacci_memo) - np.array(stdev_my_fibonacci_memo),
#                  np.array(mean_my_fibonacci_memo) + np.array(stdev_my_fibonacci_memo),
#                  color="r", alpha=0.3)
# plt.xlabel("Aantal elementen")
# plt.ylabel("Tijd (seconden)")
# plt.legend()
# plt.title("Runtime vergelijking: fibonacci vs fibonacci_memo")
# plt.show()
#
# print(fibint, " " ,fibMint)

##
## odpracht 4
##

#coupon_number is hoeveel nummers er in deze lijst zitten dat zijn er 13
coupons = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]


def ways2pay(amount, highest_coupon_number=13, coupons=(1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000)):
    if amount == 0:  # exact amount, one way found
        return 1
    elif amount < 0:  # overdrawn, this way doesn't work
        return 0
    elif highest_coupon_number == 1:  # only 1-cent left, one way
        return 1
    # Recursief aanroepen voor twee gevallen: met en zonder de huidige coupon
    return ways2pay(amount, highest_coupon_number - 1, coupons) + ways2pay(amount - coupons[highest_coupon_number - 1],
                                                                           highest_coupon_number, coupons)


# Recursieve functie met memoïsatie
def ways2pay_memo(amount, highest_coupon_number=13,
                  coupons=(1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000), memo=None):
    if memo is None:
        memo = {}
    if amount == 0:  # exact amount, one way found
        return 1
    elif amount < 0:  # overdrawn, this way doesn't work
        return 0
    elif highest_coupon_number == 1:  # only 1-cent left, one way
        return 1

    # Key for memoization
    key = (amount, highest_coupon_number)
    if key not in memo:
        # Recursief aanroepen voor twee gevallen: met en zonder de huidige coupon
        memo[key] = ways2pay_memo(amount, highest_coupon_number - 1, coupons, memo) + ways2pay_memo(
            amount - coupons[highest_coupon_number - 1], highest_coupon_number, coupons, memo)

    return memo[key]


assert ways2pay(5, 1) == 1, "oh oh, de base cases werken niet meer"
assert ways2pay(0, 5) == 1, "oh oh, de base cases werken niet meer"
assert ways2pay(-5, 1) == 0, "oh oh, de base cases werken niet meer"
assert ways2pay(7, 13) == 6, "7 kon op zes manieren; die moet nog gaan werken"

mean_ways2pay = []
stdev_ways2pay = []
mean_ways2pay_memo = []
stdev_ways2pay_memo = []
meetpunten = list(range(5, 100, 5))
for i in meetpunten:
    normal = []
    my = []
    for _ in range(20):
        highest_coupon_number = random.randint(1, 13)
        t1 = time.perf_counter()
        _ = ways2pay(i, highest_coupon_number)
        t2 = time.perf_counter()
        normal.append(t2 - t1)

        t1 = time.perf_counter()
        _ = ways2pay_memo(i, highest_coupon_number)
        t2 = time.perf_counter()
        my.append(t2 - t1)

    mean_ways2pay.append(stats.mean(normal))
    stdev_ways2pay.append(stats.stdev(normal))
    mean_ways2pay_memo.append(stats.mean(my))
    stdev_ways2pay_memo.append(stats.stdev(my))

plt.figure(figsize=(10, 6))
plt.plot(meetpunten, mean_ways2pay, "b-", label="ways2pay")
plt.fill_between(meetpunten,
                 np.array(mean_ways2pay) - np.array(stdev_ways2pay),
                 np.array(mean_ways2pay) + np.array(stdev_ways2pay),
                 color="b", alpha=0.3)
plt.plot(meetpunten, mean_ways2pay_memo, "r-", label="ways2pay_memo")
plt.fill_between(meetpunten,
                 np.array(mean_ways2pay_memo) - np.array(stdev_ways2pay_memo),
                 np.array(mean_ways2pay_memo) + np.array(stdev_ways2pay_memo),
                 color="r", alpha=0.3)
plt.xlabel("Aantal elementen")
plt.ylabel("Tijd (seconden)")
plt.legend()
plt.title("Runtime vergelijking: Python rec vs memo")
plt.show()
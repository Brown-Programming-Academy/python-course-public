# Created for: Introduction to Programming, Ariel University
# Summary - Program Efficiency and Big O: the main examples
#
# Short version of the class guide - one main example per complexity class.

############### The main idea - see it with a timer ############
# Two functions. Watch what happens to the time when n DOUBLES.
import time

def one_loop(n):                        # O(n)
    count = 0
    for i in range(n):
        count += 1
    return count

def loop_in_loop(n):                    # O(n^2)
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count

for n in [1000, 2000, 4000]:
    t0 = time.perf_counter()
    one_loop(n)
    t1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    loop_in_loop(n)
    t2 = time.perf_counter() - t0

    print("n =", n, "  one loop:", round(t1 * 1000, 3), "ms   loop in loop:", round(t2 * 1000, 1), "ms")
# (times change on every computer, but the pattern doesn't)
# n x2 -> one loop takes   ~x2 the time
# n x2 -> loop in loop takes ~x4 the time
# Seconds depend on the computer. HOW THE TIME GROWS depends on the algorithm.
# That growth is what Big O describes.


############### Big O in one minute ############
# Big O = how the number of steps GROWS when the input size n grows (worst case).
# Rules:
#   - drop constants and multipliers:  3n + 5          -> O(n)
#   - keep only the biggest term:      n^2 + 1000n + 7 -> O(n^2)
#   - code one after the other -> ADD (keep biggest):   O(n) + O(n^2) = O(n^2)
#   - loop inside a loop        -> MULTIPLY:            O(n) * O(n)   = O(n^2)
#
# From fast to slow:
#   O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(2^n)
#
#   n        log n   n log n     n^2          2^n
#   10       3       33          100          1024
#   100      7       664         10000        ~10^30
#   1000     10      9966        1000000      forget it


############### O(1) - constant ############
# The number of steps does NOT depend on n.
def first_item(L):
    return L[0]

def is_weekend(day):
    for d in ["Friday", "Saturday"]:    # a loop is fine - it always runs 2 times
        if day == d:
            return True
    return False


############### O(n) - linear ############
# One pass over the input, constant work each time.
def find_max(L):
    best = L[0]
    for x in L:                         # n times
        if x > best:                    # O(1)
            best = x
    return best

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)         # ONE recursive call per level -> n calls -> O(n)


############### O(n^2) - quadratic ############
# A loop inside a loop: for each of the n items, go over all n items again.
def has_duplicates(L):
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            if L[i] == L[j]:
                return True
    return False

# Watch out for the HIDDEN loop: "x in list" goes over the whole list
def common_items(L1, L2):
    res = []
    for x in L1:                        # n times
        if x in L2:                     # n steps -> O(n^2) in total
            res.append(x)
    return res


############### O(log n) - logarithmic ############
# Cut the problem in half (or by 10, or by 3...) every step.
# 1,000,000 -> 1 takes only ~20 halvings.
def binary_search(L, target):           # L must be SORTED
    low = 0
    high = len(L) - 1
    while low <= high:
        mid = (low + high) // 2
        if L[mid] == target:
            return mid
        elif L[mid] < target:
            low = mid + 1               # throw away the left half
        else:
            high = mid - 1              # throw away the right half
    return -1

print(binary_search([1, 3, 5, 7, 9, 11], 7))    # 3
# Move low/high, DON'T slice (L[:mid] copies the list -> O(n) per step).

def count_digits(n):
    count = 1
    while n >= 10:
        n = n // 10                     # one digit fewer each step -> O(log n)
        count += 1
    return count


############### O(n log n) - log-linear ############
# Good sorting algorithms. Python's sorted() and .sort() are O(n log n).
def has_duplicates_fast(L):
    S = sorted(L)                       # O(n log n)
    for i in range(len(S) - 1):         # O(n) - duplicates are now neighbors
        if S[i] == S[i + 1]:
            return True
    return False                        # total: O(n log n)


############### O(2^n) - exponential ############
# More than one recursive call at each level -> the work doubles every level.
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)      # TWO calls -> O(2^n)
# fib(25) already makes ~240,000 calls. fib(40) - go make coffee.

def fib_loop(n):                        # same answer, O(n)
    a, b = 0, 1
    for i in range(n):
        a, b = b, a + b
    return a

# All subsets: every item is IN or OUT -> 2^n subsets. The answer itself is huge.
def subsets(L):
    if len(L) == 0:
        return [[]]
    without_first = subsets(L[1:])
    with_first = []
    for s in without_first:
        with_first.append([L[0]] + s)
    return without_first + with_first

print(subsets(["A", "B", "C"]))         # 8 subsets = 2^3


############### Cost of common Python operations ############
#
#   LISTS  (n = len(L))
#   ----------------------------------------
#   L[i]                    O(1)    index
#   L[i] = x                O(1)    store
#   len(L)                  O(1)
#   L.append(x)             O(1)
#   x in L                  O(n)    checks every item!
#   L1 == L2                O(n)
#   L.remove(x)             O(n)
#   L.copy(),  L[a:b]       O(n)    makes a new list
#   L.reverse()             O(n)
#   for x in L              O(n)
#   sorted(L), L.sort()     O(n log n)
#
#   DICTIONARIES  (n = len(d))
#   ----------------------------------------
#                           average   worst case (rare)
#   d[key]                  O(1)      O(n)
#   d[key] = x              O(1)      O(n)
#   key in d                O(1)      O(n)
#   del d[key]              O(1)      O(n)
#   for key in d            O(n)      O(n)
#
#   STRINGS  (n = len(s))
#   ----------------------------------------
#   s[i],  len(s)           O(1)
#   c in s,  s1 == s2       O(n)
#   s1 + s2,  s[a:b]        O(n)    makes a new string
#
# Big lesson: searching in a list is O(n), in a dict it's O(1).
# So common_items above becomes O(n) with a dict:
def common_items_fast(L1, L2):
    lookup = {}
    for x in L2:                        # O(n)
        lookup[x] = True
    res = []
    for x in L1:                        # O(n)
        if x in lookup:                 # O(1)
            res.append(x)
    return res

print(common_items_fast([1, 2, 3, 4], [3, 4, 5]))   # [3, 4]


############### How to find the O() of a function - checklist ############
# 1. What is n? (length of the list? the number itself?)
# 2. Loops: how many times does each one run? Nested -> multiply.
# 3. Hidden loops: "in" on a list, slicing, .remove(), + on lists/strings.
# 4. Recursion: how many calls per level, and how many levels?
#       1 call,  n levels      -> O(n)
#       1 call,  halving       -> O(log n)
#       2 calls, n levels      -> O(2^n)
# 5. Keep only the biggest term.


############### Class problem - Two numbers that add up to a target ############
# Given a list of numbers L and a number target, return True if there are
# two DIFFERENT positions i != j with L[i] + L[j] == target, otherwise False.
#
#   pair_sum([3, 8, 1, 6], 9)   -> True    (3 + 6, also 8 + 1)
#   pair_sum([3, 8, 1, 6], 20)  -> False
#   pair_sum([5, 2], 10)        -> False   (can't use the same 5 twice)
#   pair_sum([5, 5], 10)        -> True
#
# Part A: write a simple solution. What is its O()?
# Part B: can you do it in O(n)?  Hint: look at the cost table - what is O(1)?
#
# Try it yourself before scrolling down!
#
#
#
#
#
#
#
#
#
#

# ---- Solution A: check every pair -> O(n^2) ----
def pair_sum(L, target):
    for i in range(len(L)):
        for j in range(i + 1, len(L)):  # j starts after i -> never the same position
            if L[i] + L[j] == target:
                return True
    return False
# Loop inside a loop -> about n*n/2 checks -> O(n^2)

# ---- Solution B: remember what we've seen in a dict -> O(n) ----
def pair_sum_fast(L, target):
    seen = {}
    for x in L:                         # n times
        if (target - x) in seen:        # O(1) - "is my partner already here?"
            return True
        seen[x] = True                  # O(1) - add x only AFTER checking, so x can't pair with itself
    return False
# One loop, O(1) work inside -> O(n)

for f in [pair_sum, pair_sum_fast]:
    print(f([3, 8, 1, 6], 9), f([3, 8, 1, 6], 20), f([5, 2], 10), f([5, 5], 10))
# True False False True
# True False False True

# Discussion: what if we used a LIST called seen instead of a dict?
#   "(target - x) in seen" becomes O(n) -> the whole thing goes back to O(n^2).
#   Same idea, different data structure, very different speed.

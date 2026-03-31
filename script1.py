import random
import string
import time


# ---------------- SORTING ALGORITHMS ----------------

def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n):
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr):
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def heap_sort(arr):
    a = arr[:]

    def heapify(n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < n and a[l] > a[largest]:
            largest = l
        if r < n and a[r] > a[largest]:
            largest = r
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            heapify(n, largest)

    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(i, 0)
    return a


def quick_sort(arr):
    a = arr[:]

    def partition(low, high):
        pivot_index = random.randint(low, high)  # Random pivot
        a[pivot_index], a[high] = a[high], a[pivot_index]
        pivot = a[high]
        i = low - 1
        for j in range(low, high):
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i + 1], a[high] = a[high], a[i + 1]
        return i + 1

    def _quick_sort(low, high):
        if low < high:
            pi = partition(low, high)
            _quick_sort(low, pi - 1)
            _quick_sort(pi + 1, high)

    _quick_sort(0, len(a) - 1)
    return a


# ---------------- DATA GENERATOR ----------------

def rand_string(length=5):
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def generate_data(n, structure="random", typ="int"):
    data = []
    if typ == "int":
        data = [random.randint(0, n * 10) for _ in range(n)]
    elif typ == "float":
        data = [random.uniform(0, n * 10) for _ in range(n)]
    elif typ == "string":
        data = [rand_string() for _ in range(n)]

    if structure == "sorted":
        data.sort()
    elif structure == "reversed":
        data.sort(reverse=True)
    elif structure == "almost_sorted":
        data.sort()
        swaps = max(1, n // 50)
        for _ in range(swaps):
            i, j = random.sample(range(n), 2)
            data[i], data[j] = data[j], data[i]
    elif structure == "mixed":
        first = sorted(data[:n // 2])
        second = data[n // 2:]
        data = first + second
    elif structure == "flat":
        values = [0, 1, 2, 3, 4]
        data = [random.choice(values) for _ in range(n)]
    return data


# ---------------- TIMING ----------------

def measure_time(sort_func, data):
    start = time.time()
    sort_func(data)
    end = time.time()
    return end - start


# ---------------- RUN TESTS ----------------

small_sizes = [500, 1000, 3000]
medium_sizes = [10000, 30000, 70000, 100000]
large_sizes = [1000000, 5000000, 10000000]

structures = ["random", "sorted", "reversed", "almost_sorted", "mixed", "flat"]
types = ["int", "float", "string"]

algorithms_small = {
    "bubble": bubble_sort,
    "insertion": insertion_sort,
    "merge": merge_sort,
    "heap_sort": heap_sort,
    "quick_sort": quick_sort
}

algorithms_big = {
    "merge": merge_sort,
    "heap_sort": heap_sort,
    "quick_sort": quick_sort
}

# Small sizes TEST
for n in small_sizes:
    for structure in structures:
        for typ in types:
            print(f"\nSize={n}, Structure={structure}, Type={typ}")
            for name, func in algorithms_small.items():
                repeat = 5
                total = 0
                for _ in range(repeat):
                    d = generate_data(n, structure, typ)
                    total += measure_time(func, d)
                print(f"{name}: avg {total / repeat:.6f} sec")

# Medium sizes test
for n in medium_sizes:
    for structure in structures:
        for typ in types:
            print(f"\nSize={n}, Structure={structure}, Type={typ}")
            for name, func in algorithms_big.items():
                d = generate_data(n, structure, typ)
                t = measure_time(func, d)
                print(f"{name}: {t:.6f} sec")

# Large sizes: test
for n in large_sizes:
    for structure in ["random", "flat"]:  # big structures only
        for typ in ["int"]:  # large floats/strings are slow
            print(f"\nSize={n}, Structure={structure}, Type={typ}")
            for name, func in algorithms_big.items():
                d = generate_data(n, structure, typ)
                t = measure_time(func, d)
                print(f"{name}: {t:.6f} sec")

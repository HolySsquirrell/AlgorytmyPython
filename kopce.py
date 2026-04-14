# 1 [5,13,2,25,17,20,8,4] nie jest kopcem typu max, ponieważ 5 jest złym rodzicem
# 
# 
# 2 A = [28, 6, 11, 12, 17, 8, 7, 18, 12, 14, 23] 17-23 
#   A = [28, 6, 11, 12, 23, 8, 7, 18, 12, 14, 17] 12-18
#   A = [28, 6, 11, 18, 23, 8, 7, 12, 12, 14, 17] 23-6
#   A = [28, 23, 11, 18, 6, 8, 7, 12, 12, 14, 17] 6-17
#   A = [28, 23, 11, 18, 17, 8, 7, 12, 12, 14, 6] 6-28
#   A = [6, 23, 11, 18, 17, 8, 7, 12, 12, 14 | 28] 6-23,6-18,6-12
#   A = [23, 18, 11, 12, 17, 8, 7, 6, 12, 14 | 28] 23-14
#   A = [14, 18, 11, 12, 17, 8, 7, 6, 12| 23 , 28] 14-18,14-17
#   A = [18, 17, 11, 12, 14, 8, 7, 6, 12| 23 , 28] 12-18
#   A = [12, 17, 11, 12, 14, 8, 7, 6| 18, 23 , 28] 12-17,14-12
#   A = [17, 14, 11, 12, 12, 8, 7, 6| 18, 23 , 28] 6-17
#   A = [6, 14, 11, 12, 12, 8, 7| 17, 18, 23 , 28] 6-14,6-12
#   A = [14, 12, 11, 6, 12, 8, 7| 17, 18, 23 , 28] 7-14
#   A = [7, 12, 11, 6, 12, 8| 14, 17, 18, 23 , 28] 7-12,7-12
#   A = [12, 12, 11, 6, 7, 8| 14, 17, 18, 23 , 28]

#4
def read_numbers(input_file):
    with open(input_file, "r") as f:
        return [int(line.strip()) for line in f]


def write_numbers(output_file, numbers):
    with open(output_file, "w") as f:
        for num in numbers:
            f.write(f"{num}\n")

def max_heapify_recursion(arr, heapsize, i):
    l = 2*i + 1
    r = 2*i + 2
    if l < heapsize and arr[l] > arr[i]:
        largest = l
    else:
        largest = i
    if r < heapsize and arr[r] > arr[largest]:
        largest = r
    if i != largest:
        arr[largest], arr[i] = arr[i], arr[largest]
        max_heapify_recursion(arr, heapsize, largest)
    return arr

def build_max_heap_recursion(arr):
    heapsize = len(arr) 
    for i in range((len(arr)-2)//2, -1, -1): 
        max_heapify_recursion(arr, heapsize, i)
    return arr

def heapify_iteration(arr, n, i):
    while True:
        largest = i  
        left = 2 * i + 1  
        right = 2 * i + 2  

        if left < n and arr[left] > arr[largest]:
            largest = left

        if right < n and arr[right] > arr[largest]:
            largest = right

        if largest == i:
            break  

        arr[i], arr[largest] = arr[largest], arr[i]  
        i = largest

def build_heap_iteration(arr):
    n = len(arr)
    for i in range((n-2)//2, -1, -1): 
        heapify_iteration(arr, n, i)

def heap_sort(arr):
    n = len(arr)
    build_heap_iteration(arr)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]  
        heapify_iteration(arr, i, 0) 


def main():
    input_file = "source.txt"
    output_file = ".txt"
    numbers = read_numbers(input_file)
    heap_sort(numbers)
    write_numbers(output_file, numbers)



#5
def min_heapify_recursion(arr, heapsize, i):
    l = 2*i + 1
    r = 2*i + 2
    if l < heapsize and arr[l] < arr[i]:
        min = l
    else:
        min = i
    if r < heapsize and arr[r] < arr[min]:
        min = r
    if i != min:
        arr[min], arr[i] = arr[i], arr[min]
        min_heapify_recursion(arr, heapsize, min)
    return arr

def insert(arr, x):
    arr.append(x)
    j = len(arr) - 1
    while j > 0 and arr[(j - 1) // 2] > arr[j]:
        arr[j], arr[(j - 1) // 2] = arr[(j - 1) // 2], arr[j]
        j = (j - 1) // 2
    return arr
#Zlozonosc obliczeniowa funkcji insert: O(logn)
def minimum(arr):
    return arr[0]
#Zlozonosc obliczeniowa funkcji minimum: O(1)
def extract_min(arr):
    min = arr[0]
    arr[0], arr[-1] = arr[-1], arr[0]
    arr.pop()
    min_heapify_recursion(arr, len(arr), 0)
    return min
#Zlozonosc obliczeniowa funkcji extract min: O(logn)
def decrease_key(arr, x, k):
    n = arr.index(x)
    arr[n] = k
    while n > 0 and arr[(n - 1) // 2] > arr[n]:
        arr[n], arr[(n - 1) // 2] = arr[(n - 1) // 2], arr[n]
        n = (n - 1) // 2
    return arr
#Zlozonosc obliczeniowa funkcji decrease key: O(logn)

min_heapify_recursion([1,3,5,7,2,4,8],len([1,3,5,7,2,4,8]),0)


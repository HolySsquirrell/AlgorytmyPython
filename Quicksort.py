import sys, random
from timeit import default_timer as timer
sys.setrecursionlimit(1000000)

def quickSort(array,p,r):
    if p<r :
        q = partition(array,p,r)
        quickSort(array,p,q-1)
        quickSort(array,q+1,r)
    return array


def partition(array,p,r):
    x=array[r]
    i=p
    for j in range (p, r):
        if array[j]<=x:
            array[i], array[j] = array[j], array[i]
            i+=1
    array[i], array[r]=array[r], array[i]
    return i

nn =[10, 100, 1000, 10000, 100000]
def ascOrder():
    for n in nn:
        A = list(range(n)) 
        start = timer()
        quickSort(A, 0, len(A) - 1)
        stop = timer()
        Tn = stop - start
        print(f"{n}, {Tn}s")
def descOrder():
    for n in nn:
        array = list(range(n, 0, -1)) 
        start = timer()
        quickSort(array, 0, len(array) - 1)
        stop = timer()
        Tn = stop - start
        print(f"{n}, {Tn}s")
        
def randomOrder():
    for n in nn:
        array = random.sample(range(n), n)
        start = timer()
        quickSort(array, 0, len(array) - 1)
        stop = timer()
        Tn = stop - start
        print(f"{n}, {Tn}s")

ascOrder()
descOrder()
randomOrder()
# n = 10

# asc order:
#  1.1499999800435035e-05s

# desc order:
#  7.60000011723605e-06s

# rand order
#  4.699999863078119e-06s


# n = 100

# asc order:
#  0.00042380000013508834s

# desc order:
#  0.0002673999997568899s

# rand order
#  4.94000000799133e-05s

# n = 1000

# asc order:
#  0.03317730000026131s

# desc order:
#  0.023502900000039517s

# rand order
#  0.0008562999996684084s

# n = 10000

# asc order:
#  3.377393899999788s

# desc order:
#  2.352414299999964s

# rand order
# 0.009099800000058167s

# n = 100000 

# asc order:
# 342.85739590000003s

# desc order:
# 234.1726119s

# rand order
# 0.1427862999998979s

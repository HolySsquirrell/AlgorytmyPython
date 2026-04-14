import heapq, os, sys
sys.setrecursionlimit(20000)

chunkSize = 10000  
tempFileCounter = 0
def quickSort(array, p, r):
    if p < r:
        q = partition(array, p, r)
        quickSort(array, p, q - 1)
        quickSort(array, q + 1, r)
    return array

def partition(array, p, r):
    x = array[r]
    i = p
    for j in range(p, r):
        if array[j] <= x:
            array[i], array[j] = array[j], array[i]
            i += 1
    array[i], array[r] = array[r], array[i]
    return i

def splitSortFile(inputFile):
    temp = []
    with open(inputFile, 'r') as file:
        chunk = []
        for line in file:
            chunk.append(line.strip())
            if len(chunk) >= chunkSize:
                tempFile = saveSortedChunk(chunk)
                temp.append(tempFile)
                chunk = []
        if chunk:  
            tempFile = saveSortedChunk(chunk)
            temp.append(tempFile)
    return temp

def saveSortedChunk(chunk):
    quickSort(chunk, 0, len(chunk) - 1)
    global tempFileCounter 
    tempFile = f"temp_{tempFileCounter }.txt"
    tempFileCounter += 1
    with open(tempFile, 'w') as file:
        file.write("\n".join(chunk) + "\n")
    return tempFile

def mergeSortedFiles(temp_files, output_file):
    files = [open(file, 'r') for file in temp_files]
    with open(output_file, 'w') as output:
        merged = heapq.merge(*files, key=lambda x: x.strip())  
        for line in merged:
            output.write(line)
    for file in files:
        file.close()
        os.remove(file.name)  

def external_sort(input_file, output_file):
    temp_files = splitSortFile(input_file)
    mergeSortedFiles(temp_files, output_file)

external_sort("pesel.txt", "sorted.txt")



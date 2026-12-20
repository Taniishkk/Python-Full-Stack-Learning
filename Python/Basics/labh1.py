import numpy as np

n = int(input("Enter number of elements: "))
lst = []

for i in range(n):
    x = int(input("Enter element: "))
    lst.append(x)

arr = np.array(lst)

print("Array:", arr)
print("Mean:", np.mean(arr))
print("Median:", np.median(arr))
print("Standard Deviation:", np.std(arr))

r = int(input("Enter rows: "))
c = int(input("Enter columns: "))

matrix = arr.reshape(r, c)
print("Reshaped Matrix:\n", matrix)
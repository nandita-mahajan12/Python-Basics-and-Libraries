import numpy as np

numbers = np.array([10,20,30,40,50])

print("Arrays:", numbers)
print("Sum:", np.sum(numbers))
print("Mean:", np.mean(numbers))
print("Median:", np.median(numbers))
print("Max:", np.max(numbers))
print("Min:", np.min(numbers))

spilt_array = np.split(numbers,5)
print("Spilt Array:", spilt_array)

appended = np.append(numbers,60)
print("After append:",appended)

insert = np.insert(numbers,2,30)
print("After insertion:",insert)

more_numbers = np.array([60,70,80])
concatenated = np.concatenate((numbers,more_numbers))
print("Concatenate Numbers:",concatenated)

unsorted_array = np.array([20,10,5,40])
sorted = np.sort(unsorted_array)
print("Sorted array",sorted)
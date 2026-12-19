# Name: Shailesh Kumar Gupta
# Roll Number: RU-25-11326
# Unit: 4
# Question Number: 4.3

import numpy as np

np.random.seed(42)
a = np.random.randint(100, 1000, 120)
m = a.reshape(30, 4)
weekly = a.reshape(3, 10, 4)

print("Original Array Shape:", a.shape)
print("Monthly Matrix:\n", m)
print("Monthly Shape:", m.shape)
print("Weekly Shape:", weekly.shape)

for axis in [0, 1]:
    print("\nStore Statistics:" if axis == 0 else "\nDaily Statistics:")
    print("Sum:", m.sum(axis=axis))
    print("Mean:", m.mean(axis=axis))
    print("Std:", m.std(axis=axis))
    print("Argmax:", m.argmax(axis=axis))

print("\nFirst Week:\n", weekly[0])
print("Store 2 Sales:", m[:, 1])

limit = np.percentile(m, 90)
print("90th Percentile:", limit)
print("Outliers:", m[m > limit])

print("\nSales With 18% Tax:\n", np.round(m * 1.18, 2))
print("\nPercentage Share:\n", np.round(m / m.sum(axis=0) * 100, 2))

data = m.astype(float)
data[0, 0] = -1
data[1, 2] = -1

masked = np.ma.masked_less(data, 0)
medians = np.ma.median(masked, axis=0)
rows, cols = np.where(data < 0)
data[rows, cols] = medians[cols]

print("\nStore Medians:", medians)
print("Corrected Matrix:\n", data)

n = int(input("Enter number of elements: "))
a = []

print("Enter elements:")
for i in range(n):
    a.append(int(input()))

sum = 0
for i in range(n):
    sum += a[i]

mean = sum / n

a.sort()

if n % 2 == 0:
    median = (a[n//2 - 1] + a[n//2]) / 2
else:
    median = a[n//2]

max_count = 0
mode = a[0]

for i in range(n):
    count = 0
    for j in range(n):
        if a[i] == a[j]:
            count += 1

    if count > max_count:
        max_count = count
        mode = a[i]

variance = 0
for i in range(n):
    variance += (a[i] - mean) ** 2

variance = variance / n

std = variance ** 0.5

print("Mean =", mean)
print("Median =", median)
print("Mode =", mode)
print("Variance =", variance)
print("Standard Deviation =", std)
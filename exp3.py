import numpy as np

old_salaries = np.array([25000, 30000, 35000, 40000, 50000])
new_salaries = old_salaries * 1.15

print("Employee\tOld Salary\tNew Salary")
print("------------------------------------------")

for i in range(len(old_salaries)):
    print(f"E{i+1}\t\t{old_salaries[i]}\t\t{new_salaries[i]:.2f}")
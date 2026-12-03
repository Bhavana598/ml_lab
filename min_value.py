from scipy.optimize import minimize

def f(x):
    return (x[0] - 3)**2

x0 = [0]
result = minimize(f, x0)

print("X Value\tFunction Value")
print("-------------------------")

x = 2.0
while x <= 6.0:
    y = (x - 3)**2
    print(round(x, 2), "\t", round(y, 4))
    x += 0.5

print("\nMinimum value of x =", round(result.x[0]))
print("Minimum value of function =", round(result.fun))
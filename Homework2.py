import numpy as np
# Define the coefficient matrix A
A = np.array([
    [2, -6, -1],
    [-3, -1, 7],
    [-8, 1, -2]
])

# Define the right-hand side vector b
b = np.array([-38, -34, -20])

# Solve the system of equations Ax = b
x = np.linalg.solve(A, b)

# Print the solution
print("Solution to the system of equations:")
print(f"x₁ = {x[0]}")
print(f"x₂ = {x[1]}")
print(f"x₃ = {x[2]}")

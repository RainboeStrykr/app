import sympy as sp
x = sp.Symbol('x')
f = x**2 + 3*x + 1

f_derivative = sp.diff(f, x)
integral_value = sp.integrate(f, (x, 0, sp.pi/2))

print("Derivative of f(x):", f_derivative)
print("Definite integral of f(x) from 0 to pi/2:", integral_value)

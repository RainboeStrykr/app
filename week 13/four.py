import sympy as sp

x = sp.Symbol('x')
f = x**3 - 5*x + 4

f_derivative = sp.diff(f, x)
print("Derivative of f(x):", f_derivative)

integral_value = sp.integrate(f, (x, 0, 1))
print("Integral of f(x) from 0 to 1:", integral_value)

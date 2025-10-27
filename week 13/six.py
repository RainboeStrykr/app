import sympy as sp
x = sp.Symbol('x')
f = sp.log(x) * x**2

f_derivative = sp.diff(f, x)
print("Derivative of f(x):", f_derivative)

integral_value = sp.integrate(f, (x, 0, sp.pi/2))
print("Definite integral of f(x) from 0 to pi/2:", integral_value)
import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# Title
st.title("Matrix Application - Function & Derivative Plotter")

# Input function
func_input = st.text_input("Enter a function of x:", "sin(x)")

# Range input
x_min = st.number_input("x-min:", value=-10.0)
x_max = st.number_input("x-max:", value=10.0)
num_points = st.number_input("Number of samples:", value=400)

# Symbol for sympy
x = sp.Symbol('x')

try:
    # Convert the input string into a SymPy expression
    func = sp.sympify(func_input)

    # Derivative
    derivative = sp.diff(func, x)

    st.subheader("Symbolic Derivative")
    st.write(derivative)

    # Numeric evaluation
    xs = np.linspace(x_min, x_max, int(num_points))
    f_lambda = sp.lambdify(x, func, "numpy")
    d_lambda = sp.lambdify(x, derivative, "numpy")

    ys = f_lambda(xs)
    dys = d_lambda(xs)

    # Plot function
    st.subheader("Function Plot")
    fig1, ax1 = plt.subplots()
    ax1.plot(xs, ys)
    ax1.set_title(f"Plot of f(x) = {func_input}")
    ax1.set_xlabel("x")
    ax1.set_ylabel("f(x)")
    st.pyplot(fig1)

    # Plot derivative
    st.subheader("Derivative Plot")
    fig2, ax2 = plt.subplots()
    ax2.plot(xs, dys)
    ax2.set_title(f"Plot of f'(x) = {derivative}")
    ax2.set_xlabel("x")
    ax2.set_ylabel("f'(x)")
    st.pyplot(fig2)

except Exception as e:
    st.error(f"Error: {e}")

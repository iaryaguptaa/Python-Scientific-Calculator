import math

def ln(x):
    if x <= 0:
        return "Error: Logarithm is undefined for zero or negative numbers."
    # math.log(x) computes the natural logarithm (base e) by default
    return math.log(x)

def lg(x):
    if x <= 0:
        return "Error: Logarithm is undefined for zero or negative numbers."
    # math.log10(x) computes the base-10 logarithm
    return math.log10(x)
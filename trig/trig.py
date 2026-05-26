import math

def sine(degrees):
    # Math functions in Python use radians, so we convert first
    return math.sin(math.radians(degrees))

def cosine(degrees):
    return math.cos(math.radians(degrees))

def tangent(degrees):
    return math.tan(math.radians(degrees))

def deg_to_rad(degrees):
    return math.radians(degrees)

def rad_to_deg(radians):
    return math.degrees(radians)
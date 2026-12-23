def dot_product(x, y):
    total = 0.0
    for a, b in zip(x, y):
        total += a * b
    return total

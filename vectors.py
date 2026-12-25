def add_vectors(a, b):
    if len(a) != len(b):
        raise ValueError("Vectors must be of the same length")

    c = []
    for i in range(len(a)):
        c.append(a[i] + b[i])
    return c


def subtract_vectors(a, b):
    if len(a) != len(b):
        raise ValueError("Vectors must be of the same length")

    c = []
    for i in range(len(a)):
        c.append(a[i] - b[i])
    return c


def scalar_multiply(a, k):
    c = []

    for i in range(len(a)):
        c.append(a[i] * k)
    return c


if __name__ == "__main__":
    print(add_vectors([3, 2, 5], [1, 4, 2]))

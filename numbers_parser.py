from fractions import Fraction


def parse_number(value):
    try:
        return int(value)
    except ValueError:
        pass

    try:
        return Fraction(value)
    except ValueError:
        pass

    return complex(value)


def read_vector():
    text = input("Enter vector coordinates: ")

    text = text.strip().strip("[]()")
    text = text.replace(",", " ")

    vector = []

    for value in text.split():
        vector.append(parse_number(value))

    return vector

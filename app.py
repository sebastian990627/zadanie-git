def pomnoz(a, b):
    return a * b


def dziel(a, b):
    if b == 0:
        raise ValueError("Nie mozna dzielic przez zero")
    return a / b

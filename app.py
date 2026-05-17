def pomnoz(a, b):
    wynik = a * b
    return wynik


def dziel(a, b):
    if b == 0:
        raise ValueError("Nie mozna dzielic przez zero")
    return a / b

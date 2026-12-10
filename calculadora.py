def sumar(a: float, b: float) -> float:
    return a + b

def restar(a: float, b: float) -> float:
    return a - b

def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b

if __name__ == "__main__":
    print("Suma 5 + 3 =", sumar(5, 3))
    print("Resta 10 - 4 =", restar(10, 4))
    print("División 20 / 5 =", dividir(20, 5))

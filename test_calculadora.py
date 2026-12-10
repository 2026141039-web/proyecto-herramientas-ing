import pytest
from calculadora import sumar, restar, dividir

def test_sumar():
    assert sumar(2, 3) == 5
    assert sumar(-1, 1) == 0

def test_restar():
    assert restar(10, 4) == 6

def test_dividir():
    assert dividir(20, 5) == 4.0

def test_dividir_por_cero():
    with pytest.raises(ValueError):
        dividir(10, 0)

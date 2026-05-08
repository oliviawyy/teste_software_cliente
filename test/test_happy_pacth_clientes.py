import pytest
from desconto import desconto
# testando com 0 de desconto
def test_desconto_zero():
    valor = 200
    desconto_aplicado = desconto.calcular_desconto(valor, 0)
    assert desconto_aplicado == 200.00

# testando com o valor 0
def test_valor_zero():
    valor = 0
    desconto = 10
    desconto_aplicado = desconto.calcular_desconto(valor, desconto)
    assert desconto_aplicado == 0.00

def test_valor_maior():
    valor = 900
    desconto = 10
    desconto_aplicado = desconto.calcular_desconto(valor, desconto)
    assert desconto_aplicado == 810.00

def test_numeros_quedrados():
    valor = 200.03
    desconto = 10.4
    desconto_aplicado = desconto.calcular_desconto(valor, desconto)
    assert desconto_aplicado == 179.23

def test_numeros_impares():
    valor = 99
    desconto = 15
    desconto_aplicado = desconto.calcular_desconto(valor, desconto)
    assert desconto_aplicado == 84.28

def test_desconto_maior_que_valor():
    valor = 900
    desconto = 10 
    desconto_aplicado = desconto.calcular_desconto(valor, desconto)
    assert desconto_aplicado == 810.00
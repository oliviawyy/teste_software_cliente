import pytest
from desconto import desconto

def test_com_string():
    with pytest.raises(TypeError, match="O valor total e desconto deve ser númericos"):
        assert desconto.calcular_desconto("CEM", 10)

def test_numero_negativo_desconto():
    with pytest.raises(TypeError, match="O desconto deve estar entre 0 e 100"):
        assert desconto.calcular_desconto(-1,-10)

def test_tudo_vazio():
    with pytest.raises(TypeError, match="O valor total e o desconto devem ser numéricos"):
        assert desconto.calcular_desconto(None, None)
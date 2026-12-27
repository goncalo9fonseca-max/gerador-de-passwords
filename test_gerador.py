import pytest
from gerador import gerar_password

def test_tamanho_correto():
    assert len(gerar_password(16)) == 16

def test_tamanho_minimo():
    assert len(gerar_password(4)) == 4

def test_tem_todos_os_tipos():
    password = gerar_password(12)
    assert any(c.islower() for c in password)
    assert any(c.isupper() for c in password)
    assert any(c.isdigit() for c in password)
    assert any(not c.isalnum() for c in password)

def test_passwords_diferentes():
    assert gerar_password(16) != gerar_password(16)

def test_tamanho_invalido():
    with pytest.raises(ValueError):
        gerar_password(3)

# Gerador de passwords

Programa de linha de comandos em Python que gera passwords aleatórias e seguras.

## Como usar

1. Corre o programa:
   `python gerador.py`
2. Escolhe o tamanho (mínimo 4).
3. Responde se queres incluir números e símbolos.
4. Escolhe se queres gerar outra password.

Por omissão, as passwords têm letras maiúsculas, minúsculas, números e símbolos. Se responderes `n` a números ou símbolos, esses tipos de caracteres não entram na password.

## Testes

Para correr os testes:

1. Instala o pytest:
   `sudo pacman -S python-pytest`
2. Corre:
   `pytest`

Se todos passarem, aparece `8 passed`.

## Segurança

O programa usa o módulo `secrets`, feito para valores imprevisíveis. Não uses `random` para passwords.

## O que aprendi
- Usar parâmetros com valores por omissão nas funções
- Escolher caracteres a partir de grupos
- Usar o módulo `secrets` para gerar valores seguros
- Escrever testes para cada opção

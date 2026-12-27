# Gerador de passwords

Programa de linha de comandos em Python que gera passwords aleatórias e seguras.

## Como usar

1. Corre o programa:
   `python gerador.py`
2. Escreve o tamanho desejado (mínimo 4).
3. Escolhe se queres gerar outra password.

Cada password tem pelo menos uma letra minúscula, uma maiúscula, um número e um símbolo.

## Segurança

O programa usa o módulo `secrets`, feito para valores imprevisíveis. Não uses `random` para passwords.

## O que aprendi
- Usar o módulo `secrets` para gerar valores seguros
- Trabalhar com `string` para escolher caracteres
- Garantir que uma password tem tipos de caracteres diferentes
- Validar a entrada do utilizador com `try/except`

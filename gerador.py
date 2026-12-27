import secrets
import string

MINUSCULAS = string.ascii_lowercase
MAIUSCULAS = string.ascii_uppercase
NUMEROS = string.digits
SIMBOLOS = "!@#$%^&*()-_=+"

def gerar_password(comprimento=16):
    if comprimento < 4:
        raise ValueError("A password deve ter pelo menos 4 caracteres.")

    todos = MINUSCULAS + MAIUSCULAS + NUMEROS + SIMBOLOS
    # Garante pelo menos um caractere de cada tipo
    obrigatorios = [
        secrets.choice(MINUSCULAS),
        secrets.choice(MAIUSCULAS),
        secrets.choice(NUMEROS),
        secrets.choice(SIMBOLOS),
    ]
    restantes = [secrets.choice(todos) for _ in range(comprimento - 4)]
    lista = obrigatorios + restantes
    secrets.SystemRandom().shuffle(lista)
    return "".join(lista)

def ler_comprimento():
    while True:
        try:
            return int(input("Tamanho da password (mínimo 4): "))
        except ValueError:
            print("Erro: escreve um número inteiro, por exemplo 16.")

def main():
    print("Gerador de passwords")
    while True:
        try:
            comprimento = ler_comprimento()
            print("Password gerada:", gerar_password(comprimento))
        except ValueError as erro:
            print(f"Erro: {erro}")
        if input("Gerar outra? (s/n): ").lower() != "s":
            print("Até já!")
            break

if __name__ == "__main__":
    main()

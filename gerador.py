import secrets
import string

MINUSCULAS = string.ascii_lowercase
MAIUSCULAS = string.ascii_uppercase
NUMEROS = string.digits
SIMBOLOS = "!@#$%^&*()-_=+"

def gerar_password(comprimento=16, numeros=True, simbolos=True):
    if comprimento < 4:
        raise ValueError("A password deve ter pelo menos 4 caracteres.")

    grupos = [MINUSCULAS, MAIUSCULAS]
    if numeros:
        grupos.append(NUMEROS)
    if simbolos:
        grupos.append(SIMBOLOS)

    if comprimento < len(grupos):
        raise ValueError(f"Com estas opções, a password deve ter pelo menos {len(grupos)} caracteres.")

    todos = "".join(grupos)
    # Garante pelo menos um caractere de cada tipo escolhido
    obrigatorios = [secrets.choice(g) for g in grupos]
    restantes = [secrets.choice(todos) for _ in range(comprimento - len(grupos))]
    lista = obrigatorios + restantes
    secrets.SystemRandom().shuffle(lista)
    return "".join(lista)

def ler_comprimento():
    while True:
        try:
            return int(input("Tamanho da password (mínimo 4): "))
        except ValueError:
            print("Erro: escreve um número inteiro, por exemplo 16.")

def sim_nao(pergunta):
    while True:
        resposta = input(pergunta + " (s/n): ").strip().lower()
        if resposta in ("s", "n"):
            return resposta == "s"
        print("Erro: responde s ou n.")

def main():
    print("Gerador de passwords")
    while True:
        try:
            comprimento = ler_comprimento()
            numeros = sim_nao("Incluir números?")
            simbolos = sim_nao("Incluir símbolos?")
            print("Password gerada:", gerar_password(comprimento, numeros, simbolos))
        except ValueError as erro:
            print(f"Erro: {erro}")
        if not sim_nao("Gerar outra?"):
            print("Até já!")
            break

if __name__ == "__main__":
    main()

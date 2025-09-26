import random

numero = random.randint(1, 10)
contador = 0
chute = False

while not chute:
    try:
        palpite = int(input("Chute um número entre 1 e 10: "))

        # verifica se está dentro do intervalo
        if palpite < 1 or palpite > 10:
            print("Digite apenas números entre 1 e 10.")
            continue

        contador += 1
        chute = (palpite == numero)

        if not chute:  # se errou
            if palpite > numero:
                print(f" Tente um número menor que {palpite}.")
            else:
                print(f"Tente um número maior que {palpite}.")

    except ValueError:
        print("Entrada inválida! Digite apenas números inteiros.")

print(f"Você acertou! O número sorteado era {numero}, em {contador} tentativas.")




import random

print("--- ESCOLHA A DIFICULDADE ---")
print("1 - Fácil (0 a 5 - 5 tentativas)")
print("2 - Médio (0 a 10 - 3 tentativas)")
print("3 - Difícil (0 a 20 - 3 tentativas)")
opcao = int(input("Digite a opção: "))

if opcao == 1:
    sorteio_max = 5
    tentativas_max = 5
elif opcao == 2:
    sorteio_max = 10
    tentativas_max = 3
else:
    sorteio_max = 20
    tentativas_max = 3

tentativas = 1
errou = True
numero = random.randint(0, sorteio_max)

print("Jogo configurado! Tente adivinhar o número de 0 a", sorteio_max)

while (tentativas <= tentativas_max):
    print("Tentativa:", tentativas, "de", tentativas_max)
    chute = int(input("Digite o seu chute: "))
    
    if chute == numero:
        print("Parabéns, você é o bonzão mesmo")
        errou = False
        break
    else:
        print("Errou :c")
        if chute < numero:
            print("DICA: O número sorteado é MAIOR que", chute)
        else:
            print("DICA: O número sorteado é MENOR que", chute)
            
    tentativas = tentativas + 1
    print("--------------------")

if errou == True:
    print("Que pena! O número sorteado era:", numero)

print("### FIM DO JOGO ###")
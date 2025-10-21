import random
options = ("pedra", "papel", "tesoura")
rodando = True

while rodando:

    player = None
    computer = random.choice(options)

    while player not in options:
        player  = input("Enter a choice(pedra, papel, tesoura): ")


    print(f"Player: {player}")
    print(f"Computer: {computer}")

    if player == computer:
        print("Empate!")
    elif player == "pedra" and computer == "tesoura":
        print("Você ganhou!")
    elif player == "papel" and computer == "pedra":
        print("Você ganhou!")
    elif player == "tesoura" and computer == "papel":
        print("Você ganhou!")
    else:
        print("Você perdeu!") 
    
    if not input("Jogar novamente? (s/n): ").lower() == "s":
        rodando = False


print("Fim de jogo")
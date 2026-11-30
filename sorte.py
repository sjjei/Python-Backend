# Roleta Russa, Escolha de 1 a 6 e se for o numero sorteado sua maquina ira desligar
# Desenvolvido em 23/11/2026 - Prof Luiz no Senac

# Importando
import random
import sys
import time
import webbrowser
import os

# Função sorteia número e verifica e desliga pc
def sortear():
    opcoes = 6
    escolha = random.randint(1, opcoes)

    try:
        entrada = int(input("Escolha um número entre 1 e 6: "))
        if entrada < 1 or entrada > 6:
            raise ValueError("Número fora do Intervalo")

    except ValueError as e:
        print(f"Entrada Inválida: {e}. Tente Novamente! ")
        return sortear()

    if entrada == escolha:

        print("Seu Pc será desligado agora!")
        time.sleep(3)
        if sys.platform == "win32":
            #os.system("shutdown /s /t 1")
            os.system("shutdown /s /m 172.17.47.27 /t 5")
        elif sys.platform == "linux" or sys.platform == "linux2":
            os.system("shutdown now")
        elif sys.platform == "darwin":
            os.system("shutdown -a now")
    else:
        print("Você ta seguro, por enquanto")

def menu():
    print("\n Menu Principal")
    print("1 - Iniciar jogo")
    print("2 - Ver Regras")
    print("3 - Sair")

    escolha = input("Escolha uma opção ")

    if escolha == "1":
        sortear()
    elif escolha == "2":
        print("Regras...")
    elif escolha == "3":
        print("Saindo do jogo até mais")

menu()

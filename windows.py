# Código experimentando bibliotecas de interface no Python 
# Desenvolvido em 30/11/26 - Prof Luiz Gustavo - Senac
# CPF do Allan - 128

# Importando Bibliotecas
import tkinter as tk
from tkinter import messagebox
import random
import webbrowser
import os
import sys
import time



# Função Jogar
def jogar ():
    escolha = random.randint(1,6)

    def verificar(numero):
        if numero == escolha:
            messagebox.showerror("Game Over", "Perdeu!, seu computador será desligado!!!")
            root.destroy()
            os.system("shutdown /s /t 1")
        else:
            messagebox.showinfo("Parabéns", "Uffa!, você está seguro, por enquanto!") 
    janela = tk.Toplevel()
    janela.title("Escolha um número: ")
    tk.Label(janela, text="Escolha um número entre 1 e 6: ").pack(pady=10, padx=300)
    for i in range(1,7):
        tk.Button(janela, text=str(i), width=10, command=lambda i = i: [janela.destroy(), verificar(i)]).pack(pady=5)



# Função Exibir Regras
def exibir_regras():
    regras = (
        "Regras do jogo; \n"
        "1 - Escolha um número entre 1 e 6. \n"
        "2 - Se você acertar, seu Pc será desligado!. \n"
        "3 - Se não for, voce continua. \n"
        "4 - Boa Sorte."
        )
    messagebox.showinfo("Regras", regras)



# Função Sair
def sair():
    root.destroy()



# Criando Janela e Elementos do Sistema
root = tk.Tk()
root.title("Jogo da sorte")
tk.Label(root, text="Bem vindo ao Jogo da Sorte", font=("Arial,16")).pack(pady=30, padx=300)
tk.Button(root, text="Iniciar", width=20, command=jogar).pack(pady=10)
tk.Button(root, text="Ver Regras", width=20, command=exibir_regras).pack(pady=10)
tk.Button(root, text="Sair", width=20, command=sair).pack(pady=10)

root.mainloop()
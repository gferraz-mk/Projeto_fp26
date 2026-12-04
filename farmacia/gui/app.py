import tkinter as tk
from tkinter import ttk     # widgets mais bonitos, não esquecer de meter depois
from gui import carrinho
from gui import carrinho, produtos as aba_produtos

def iniciar(produtos):
    jan = tk.Tk()
    jan.title("Farmácia")
    jan.geometry("1500x800")

    meu_carrinho = {}       # cria um dicionário vazio para o carrinho

    abas = ttk.Notebook(jan)        
    abas.pack(fill="both", expand=True)


    #aba dos produtos
    aba_p = aba_produtos.criar_aba(abas, produtos, meu_carrinho)
    abas.add(aba_p, text="Produtos")
    
    #aba do carrinho
    aba_carrinho = carrinho.criar_aba(abas, produtos, meu_carrinho)
    abas.add(aba_carrinho, text="Carrinho")


    

    jan.mainloop()
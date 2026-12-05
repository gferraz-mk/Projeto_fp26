import tkinter as tk
from tkinter import ttk     # ttk é so os widgets mais bonitos
from gui import carrinho, produtos as aba_produtos
from dados import guardar_produtos


def iniciar(produtos, ficheiro):        # recebe também o ficheiro, para saber onde guardar
    jan = tk.Tk()
    jan.title("Farmácia")
    jan.geometry("1500x800")

    meu_carrinho = {}       # cria um dicionário vazio para o carrinho

    abas = ttk.Notebook(jan)
    abas.pack(fill="both", expand=True)

    def fechar():                                               # guarda o stock ao fechar
        guardar_produtos(ficheiro, produtos)
        jan.destroy()
    jan.protocol("WM_DELETE_WINDOW", fechar)


    #aba dos produtos
    aba_p = aba_produtos.criar_aba(abas, produtos, meu_carrinho)
    abas.add(aba_p, text="Produtos")
    #aba do carrinho
    aba_carrinho = carrinho.criar_aba(abas, produtos, meu_carrinho)
    abas.add(aba_carrinho, text="Carrinho")

    # ao mudar de aba, atualiza o conteúdo dela (senão o carrinho e o stock ficavam desatualizados)
    abas.bind("<<NotebookTabChanged>>", lambda e: abas.nametowidget(abas.select()).atualizar())


    jan.mainloop()
import tkinter as ttk
from tkinter import ttk, messagebox
import logica


def criar_aba(pai, produtos, carrinho):
    frame = ttk.Frame(pai)

    colunas = ("codigo", "nome", "categoria", "preco", "stock", "receita")
    tabela = ttk.Treeview(frame, columns=colunas, show="headings")

    for coluna in colunas:
        tabela.heading(coluna, text=coluna.capitalize())
        tabela.column(coluna, width=120)

    for codigo, p in produtos.items():
        tabela.insert("", "end", values=(       #"end" põe a linha no fim por isso as linhas ficam pela ordem em que são inseridas.
            codigo,
            p["nome"],                          #p = produto se alguem tiver duvida
            p["categoria"],
            f"{p['preco']:.2f} €",
            p["stock"], 
            p["receita"],
        )
        )
    barra = ttk.Frame(frame)
    barra.pack(side="bottom", fill="x", padx=10, pady=10)


    def adicionar():                                        # corre ao clicar no botão
        selecionado = tabela.selection()                    # linha escolhida na tabela
        if not selecionado:                                 # nenhuma escolhida
            messagebox.showerror("Erro", "Selecione um produto na tabela.")
            return                                          # sai da função

        codigo = tabela.item(selecionado[0], "values")[0]   # código da linha escolhida
        ok, erro = logica.adicionar_ao_carrinho(produtos, carrinho, codigo, campo_qtd.get())   # valida e adiciona

        if not ok:                                          # falhou
            messagebox.showerror("Erro", erro)
        else:                                               # correu bem
            messagebox.showinfo("Carrinho", "Produto adicionado.")

    ttk.Label(barra, text="Quantidade:").pack(side="left", padx=(0, 5))
    campo_qtd = ttk.Entry(barra, width=8)                   # caixa da quantidade
    campo_qtd.pack(side="left")
    ttk.Button(barra, text="Adicionar ao carrinho", command=adicionar).pack(side="left", padx=10)

    tabela.pack(fill="both", expand=True, padx=10, pady=(10, 0))   # tabela ocupa o espaço que sobra

    return frame                                            # devolve a aba ao app.py
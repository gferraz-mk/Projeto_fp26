import tkinter as tk
from tkinter import ttk, messagebox
import logica
import fatura


def criar_aba(pai, produtos, carrinho):     # pai é só a analogia de ser a função principal
    frame = ttk.Frame(pai)

    colunas = ("nome", "quantidade", "preco", "desconto", "total")
    tabela = ttk.Treeview(frame, columns=colunas, show="headings")

    for coluna in colunas:
        tabela.heading(coluna, text=coluna.capitalize())
        tabela.column(coluna, width=120)

    barra = ttk.Frame(frame)
    barra.pack(side="bottom", fill="x", padx=10, pady=10)

    label_total = ttk.Label(barra, text="Total: 0.00 €")      # mostra o total a pagar
    label_total.pack(side="left")

    def atualizar():                                          # redesenha a tabela com o que está no carrinho
        for linha in tabela.get_children():                   # apaga as linhas antigas
            tabela.delete(linha)

        total = 0
        for codigo, quantidade in carrinho.items():
            produto = produtos[codigo]
            a_pagar, desconto = logica.total_linha_cDesconto(produto, quantidade)
            total += a_pagar
            tabela.insert("", "end", values=(
                produto["nome"],
                quantidade,
                f"{produto['preco']:.2f} €",
                f"{desconto:.2f} €",
                f"{a_pagar:.2f} €",
            ))

        label_total.config(text=f"Total: {total:.2f} €")


    def pagar():
        if not carrinho:                                        # carrinho vazio
            messagebox.showerror("Erro", "O carrinho está vazio.")
            return
        texto = fatura.gerar_fatura(produtos, carrinho)         # gera a fatura (antes de esvaziar o carrinho)
        logica.finalizar_compra(produtos, carrinho)             # desconta o stock e esvazia o carrinho
        atualizar()                                             # a tabela fica vazia
        janela = tk.Toplevel(frame)                             # janela nova para a fatura
        janela.title("Fatura")
                                                    # Courier = fonte monoespaçada que mantém as colunas alinhadas
        tk.Label(janela, text=texto, font=("Courier", 10), justify="left").pack(padx=20, pady=20)


    #esta parte é só a formatação dos widgets
    ttk.Button(barra, text="Pagar", command=pagar).pack(side="right")

    tabela.pack(fill="both", expand=True, padx=10, pady=(10, 0))

    atualizar()                                                 # preenche a tabela na 1.ª vez
    frame.atualizar = atualizar                                 # o app.py chama isto ao mudar de aba

    return frame
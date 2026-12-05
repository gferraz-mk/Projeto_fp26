import tkinter as tk
from tkinter import ttk, messagebox
import logica


def criar_aba(pai, produtos, carrinho):
    frame = ttk.Frame(pai)


    #parte dos filtros
    var_cat = tk.StringVar(value="Todas")                       # valor escolhido na dropdown

    var_txt = tk.StringVar()                                    # texto escrito na pesquisa

    filtros = ttk.Frame(frame)

    filtros.pack(fill="x", padx=10, pady=10)

    categorias = ["Todas"] + sorted({p["categoria"] for p in produtos.values()})   # categorias sem repetição

    ttk.Combobox(filtros, textvariable=var_cat, values=categorias, state="readonly").pack(side="left")          #combobox é um widget para uma lista suspensa

    ttk.Entry(filtros, textvariable=var_txt).pack(side="left", padx=10)



    colunas = ("codigo", "nome", "categoria", "preco", "stock", "receita")
    tabela = ttk.Treeview(frame, columns=colunas, show="headings")

    for coluna in colunas:
        tabela.heading(coluna, text=coluna.capitalize())
        tabela.column(coluna, width=120)

    barra = ttk.Frame(frame)
    barra.pack(side="bottom", fill="x", padx=10, pady=10)


    def atualizar():                                            # redesenha a tabela segundo os filtros

        tabela.delete(*tabela.get_children())                   # apaga as linhas antigas

        cat = "" if var_cat.get() == "Todas" else var_cat.get() # "" significa sem filtro de categoria
        visiveis = logica.filtrar_produtos(produtos, cat, "", var_txt.get())   # "" no meio = sem filtro de receita
        for cod, p in visiveis.items():
            # iid=cod: o identificador da linha é o código, por isso a seleção devolve logo o código
            tabela.insert("", "end", iid=cod, values=(
                cod, p["nome"], p["categoria"], f"{p['preco']:.2f} €", p["stock"], p["receita"]))


    def adicionar():                                        # corre ao clicar no botão / está dentro da função para que a função adicionar consiga ver as variáveis de criar_aba sem as receber como argumentos
        selecionado = tabela.selection()                    # linha escolhida na tabela
        if not selecionado:                                 # nenhuma escolhida
            messagebox.showerror("Erro", "Selecione um produto na tabela.")
            return                                          # sai da função

        codigo = selecionado[0]                             # o iid da linha é o código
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


    var_cat.trace_add("write", lambda *a: atualizar())          # filtra sempre que a dropdown muda
    var_txt.trace_add("write", lambda *a: atualizar())          # filtra sempre que se escreve

    atualizar()                                                 # preenche a tabela na 1.ª vez

    frame.atualizar = atualizar                                 # o app.py chama isto ao mudar de aba

    return frame                                                # devolve a aba ao app.py
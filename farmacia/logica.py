#funções de funcionamento do programa

def adicionar_ao_carrinho(produtos, carrinho, codigo, quantidade):
    if codigo not in produtos:
        return False, "O código não está nos produtos."

    if not quantidade.isdigit() or int(quantidade) <= 0:    #Confirma se a quantidade é válida
        return False, "Quantidade inválida ou insuficiente"
    quantidade = int(quantidade)


    existenteNoCarrinho = carrinho.get(codigo, 0)   #o .get vai buscar ao carrinho o codigo e se a quantidade nao existir da 0
    if existenteNoCarrinho + quantidade > produtos[codigo]["stock"]: #Se a quantidade existente + a nova for maior que o stock, recusa
        return False, "Stock insuficiente"

    carrinho[codigo] = existenteNoCarrinho + quantidade
    return True, "" # significa que correu tudo direito ("" so para sem erro)




#DESCONTOS

dsc = 0.10
qMinima_dsc = 3

def total_linha_cDesconto(produto, quantidade):

    bruto = produto["preco"] * quantidade

    if quantidade >= qMinima_dsc and produto["receita"] == "N":   # para produtos que nao têm receita médica
        desconto = bruto * dsc
    else:
        desconto = 0

    return bruto - desconto, desconto # retorna o tupulo, o valor bruto com desconto e o desconto





#Consultar produtos disponíveis

def filtrar_produtos(produtos, categoria, receita, texto):

    resultado = {}

    for codigo, produto in produtos.items(): #corre os produtos pelos codigos e o produto o dicionario:  chave "P001" produto "{"nome": ..., "categoria": ..., ...}""

        categoria_ok = categoria == "" or produto["categoria"] == categoria #guarda sempre True ou False nas variaveis

        receita_ok = receita == "" or produto["receita"] == receita #ok se a receita nao for nada ("") ou igual a receita

        nome_ok = texto.lower() in produto["nome"].lower()

        if categoria_ok and receita_ok and nome_ok:
            resultado[codigo] = produto

    return resultado    #dicionario de produtos que passam os filtros


def finalizar_compra(produtos, carrinho):

    for cod, qtd in carrinho.items():
        produtos[cod]["stock"] -= qtd                           # desconta o stock
    carrinho.clear()                                            # esvazia o carrinho
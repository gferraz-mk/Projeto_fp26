import logica                                                   # para usar total_linha_cDesconto (o desconto fica só lá)


def gerar_fatura(produtos, carrinho):
    grupos = {}                                                 # vai ficar {categoria: [(codigo, quantidade), ...]}

    for cod, qtd in carrinho.items():
                                        # (setdefault) se a categoria ainda não existe cria com lista vazia depois junta (codigo, qtd) a essa lista
        grupos.setdefault(produtos[cod]["categoria"], []).append((cod, qtd))

    texto = f"{'Produto':<22}{'Qtd':>4}{'Preço':>9}{'Desc.':>9}{'Total':>10}\n"     #cabeçalho
    total = 0

    for cat in sorted(grupos):
        texto += f"\n[{cat}]\n"                                  # título da secção da categoria

        for cod, qtd in grupos[cat]:
            p = produtos[cod]
            a_pagar, desc = logica.total_linha_cDesconto(p, qtd)     # total já com desconto, e o valor do desconto
            total += a_pagar                                         # acumula no total geral

            texto += f"{p['nome']:<22}{qtd:>4}{p['preco']:>9.2f}{desc:>9.2f}{a_pagar:>10.2f}\n"
    return texto + f"\nTOTAL A PAGAR: {total:.2f} €"           # junta a linha final e devolve o texto todo
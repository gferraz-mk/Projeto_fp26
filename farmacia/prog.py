# GRUPO: P8L

# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import os
import sys
from dados import ler_produtos
from gui import app


def main():
    if len(sys.argv) > 1:
        ficheiro = sys.argv[1]      # verifica se o utilizador escreveu o nome do ficheiro no terminal (possivel tirar depois)
    else:
        pasta = os.path.dirname(os.path.abspath(__file__))      # pasta onde está o prog.py (funciona de qualquer sítio)
        ficheiro = os.path.join(pasta, "produtos.txt")


    produtos = ler_produtos(ficheiro)       # faz o dicionario dos produtos

    app.iniciar(produtos, ficheiro)         # inicia a aplicação e as funções do carrinho e dos produtos


if __name__ == "__main__":
    main()
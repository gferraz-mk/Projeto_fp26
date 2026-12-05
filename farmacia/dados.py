# isto so esta separado por organização


def ler_produtos(ficheiro):


    produtos = {}

    with open (ficheiro, encoding="utf-8") as file:
        next(file, None)            #skip da primeira linha

        for line in file:
            campos = line.strip().split(",")

            produtos [campos[0]] = { 
                "nome" : campos[1],
                "categoria" : campos[2],
                "preco" : float(campos[3]),
                "stock" : int(campos[4]),
                "receita" : campos[5]

                }       # lista unica de cada produto com o codigo de cada um



    return produtos


def guardar_produtos(ficheiro, produtos):

    with open(ficheiro, "w", encoding="utf-8") as f:        #estava a dar erro então acrescentei a codificação

        f.write("codigo,nome,categoria,preco,stock,receita\n")

        for cod, p in produtos.items():

            f.write(f"{cod},{p['nome']},{p['categoria']},{p['preco']},{p['stock']},{p['receita']}\n")
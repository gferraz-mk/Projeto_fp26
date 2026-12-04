# isto so esta separado por organização


def ler_produtos(ficheiro):


    produtos = {}

    with open (ficheiro) as file:
        next(file, None)            #skip da primeira linha

        for line in file:
            campos = line.strip().split(",")

            produtos [campos[0]] = { 
                "nome" : campos[1],
                "categoria" : campos[2],
                "preco" : float(campos[3]),
                "stock" : campos[4],
                "receita" : campos[5]

                }       # lista unica de cada produto com o codigo de cada um



    return produtos
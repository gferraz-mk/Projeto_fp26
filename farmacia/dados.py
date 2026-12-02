import sys
from tkinter import ttk
import shoppinMode

#CONSTANTS

DBNAME = "produtos.csv"



def getCols():
    with open(DBNAME, 'r') as f:
        return next(f).replace("\n","").split(',')

# Lê a base dados a procura das medicinas, devolve um diccionario de diccionarios
def readProducts():
    regs = {}
    columns = getCols()
    with open(DBNAME, 'r') as f:
        #Lista de colunas e os seus nomes e depois, fazer skip dessa linha antes de iterar
        for line in f:
            temp_line = line.replace("\n","")
            cols = temp_line.split(',')
            regs[cols[0]] = {}
            for i in range(1, len(cols)):
                regs[cols[0]][columns[i]] = cols[i] 

    return regs 

#Ver se a key ja existe na lista 
def checkReps(code):
    products = readProducts()
    if code in products.keys():
        return True    
    else:
        return False


def modifyProducts():
    return True



def writeProducts(newOne):
    #fazer uma string como todos os elementos em csv
     
    lineString = ""
    for i in newOne:
        print(newOne)
        lineString = lineString + i + ','
    #with open(DBNAME, 'a') as f:


    return True


def addProducts(): 

    newOne = {}
    #temporario
    code = input("codigo")
    
    if checkReps(code): return False

    #continuar com isto

    #Cria uma lista com os dados novos pra colocar no arquivo
    i = 1
    for col in getCols()[1:]:
        temp = input(col + "?")
        newOne.append(temp)
        i = i + 1 

    if writeProducts(newOne): return True

#Esqueleto de fução, acredito que seja presciso muda-la depois - D
# Procura a verão mais recente dos dados e depous devolve um diccionario só com os dados que cumprem o criterio
def filterProducts(cat):
    prods = readProducts()

    filteredDict = {}

    for prod in prods:
        if prods[prod]['categoria'] == cat:
            filteredDict[prod] = prods[prod]

    return filteredDict

def main():
    readProducts()
    #print(filterProducts("Suplementos"))

    addProducts()

    

if __name__ == "__main__":
    main()

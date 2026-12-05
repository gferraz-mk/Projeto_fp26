# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P...X


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

Não são necessários módulos externos, só a biblioteca padrão (tkinter).
Em Debian/Ubuntu, se faltar: sudo apt install python3-tk
Em Arch: sudo pacman -S tk

## Executar o programa

    python3 prog.py                  usa o produtos.txt
    python3 prog.py outro.txt        usa outro ficheiro com o mesmo formato

Formato do ficheiro (1.ª linha é o cabeçalho, campos separados por vírgulas):

    codigo,nome,categoria,preco,stock,receita


## Funcionalidades base

Todas implementadas:

- Ler produtos do ficheiro (por defeito ou passado como argumento).
- Consultar produtos, com filtro por categoria e por nome.
- Adicionar ao carrinho, validando código, quantidade e stock.
- Consultar o carrinho, com descontos e total.
- Desconto de 10% em 3 ou mais unidades de produtos sem receita.
- Pagar e emitir fatura por categoria, atualizando o stock e esvaziando
  o carrinho.
- Guardar o stock no ficheiro ao fechar a janela.

Robustez: inputs inválidos do utilizador são tratados com mensagens de
erro. Linhas mal formadas no ficheiro de produtos não são tratadas.


## Funcionalidades extra

Nenhuma.


## Casos de teste

1. Adicionar sem selecionar produto, ou com quantidade "abc", "0" ou "-1".
2. Pedir mais unidades do que o stock (também somando várias adições).
3. Adicionar 2 unidades de um produto sem receita (sem desconto) e mais 1
   (desconto de 10%).
4. Adicionar 3 unidades de um produto com receita (sem desconto).
5. Pagar com o carrinho vazio (erro).
6. Pagar: fatura por categoria, carrinho vazio e stock atualizado.
7. Fechar a janela e confirmar que o produtos.txt foi atualizado.
# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P8L


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

Não são necessários módulos externos, só a biblioteca padrão (tkinter).
Em Debian/Ubuntu, se o tkinter não estiver instalado:

    sudo apt install python3-tk


## Executar o programa

O programa tem de ser executado a partir da pasta "farmacia", onde estão o
prog.py, o produtos.txt e a pasta gui/:

    cd farmacia
    python3 prog.py                  usa o produtos.txt
    python3 prog.py outro.txt        usa outro ficheiro com o mesmo formato

Argumento (opcional): nome do ficheiro de produtos.

Formato do ficheiro (1.ª linha é o cabeçalho, campos separados por vírgulas):

    codigo,nome,categoria,preco,stock,receita

O campo receita é S (sujeito a receita médica) ou N (não sujeito).

Ficheiros do projeto:

    prog.py      ponto de entrada
    dados.py     ler e guardar o ficheiro de produtos
    logica.py    carrinho, descontos, filtros e finalização da compra
    fatura.py    texto da fatura
    gui/         interface gráfica (app.py, produtos.py, carrinho.py)

NOTA: ao fechar a janela, o stock é gravado no ficheiro de produtos usado.
Para repetir os testes com os mesmos dados, guarde uma cópia do ficheiro
original antes de começar.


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

Como usar a interface:

- Separador "Produtos": lista de produtos. No topo, a lista suspensa filtra
  por categoria e a caixa de texto filtra por nome (a tabela atualiza-se
  sozinha). Em baixo, a caixa "Quantidade" e o botão "Adicionar ao carrinho".
  Para adicionar: clicar numa linha da tabela, escrever a quantidade e
  clicar no botão.
- Separador "Carrinho": mostra o que foi adicionado, descontos e total.
  O botão "Pagar" emite a fatura.

Para os testes abaixo, escolher produtos do ficheiro (um sem receita, N, com
stock >= 5, e um com receita, S).

1. Arranque
   Fazer: cd farmacia && python3 prog.py
   Esperado: abre a janela e o separador Produtos mostra todos os produtos.

2. Filtro por categoria
   Fazer: escolher uma categoria na lista suspensa; depois voltar a "Todas".
   Esperado: só aparecem produtos dessa categoria; "Todas" mostra tudo.

3. Filtro por nome
   Fazer: escrever parte de um nome, em minúsculas e em maiúsculas.
   Esperado: aparecem os produtos cujo nome contém o texto, sem distinguir
   maiúsculas. Combina com o filtro de categoria.

4. Adicionar sem selecionar produto
   Fazer: clicar em "Adicionar ao carrinho" sem clicar numa linha.
   Esperado: mensagem de erro "Selecione um produto na tabela."

5. Quantidades inválidas
   Fazer: selecionar um produto e tentar "abc", "0", "-1", "2.5" e vazio.
   Esperado: mensagem de erro "Quantidade inválida" e o carrinho não muda.

6. Stock insuficiente
   Fazer: pedir mais unidades do que o stock do produto.
   Esperado: erro "Stock insuficiente".
   Variante: produto com stock 10; adicionar 6 e depois mais 6.
   Esperado: a 2.ª adição é recusada (6 + 6 > 10), porque conta o que já
   está no carrinho.

7. Sem desconto (menos de 3 unidades)
   Fazer: adicionar 2 unidades de um produto com receita N; ir ao
   separador Carrinho.
   Esperado: desconto 0.00 €.

8. Desconto por quantidade
   Fazer: adicionar mais 1 unidade do mesmo produto (total 3); ver o
   Carrinho.
   Esperado: desconto de 10% do valor desse produto; o total é atualizado.

9. Produto com receita
   Fazer: adicionar 3 ou mais unidades de um produto com receita S.
   Esperado: sem desconto.

10. Pagar com carrinho vazio
    Fazer: no separador Carrinho vazio, clicar em "Pagar".
    Esperado: mensagem de erro "O carrinho está vazio."

11. Pagar e fatura
    Fazer: ter produtos de pelo menos duas categorias no carrinho e clicar
    em "Pagar".
    Esperado: abre a fatura com os produtos agrupados por categoria (nome,
    quantidade, preço, desconto, total) e o total a pagar. O carrinho fica
    vazio. No separador Produtos, o stock desceu.

12. Guardar o stock
    Fazer: depois de pagar, fechar a janela; abrir o produtos.txt.
    Esperado: o stock dos produtos comprados está atualizado.
    Fazer: voltar a correr python3 prog.py.
    Esperado: o separador Produtos mostra o stock atualizado.

13. Ficheiro alternativo
    Fazer: python3 prog.py outro.txt (ficheiro com o mesmo formato).
    Esperado: o programa usa esse ficheiro; ao fechar, guarda o stock nele.

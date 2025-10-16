nome_produto= input ('Digite o nome do produto:')
valor_produto= input ('Digite o valor do produto:')
quantidade_produto= input ('Digite a quantidade do produto:')

with open ('produto.txt','a') as arquivo:
    arquivo.write (nome_produto+'|'+ valor_produto + '|' +quantidade_produto + '\n')
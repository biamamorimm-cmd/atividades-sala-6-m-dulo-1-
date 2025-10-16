#lista inicial
nomes= ['Joaquim','Maria','Ana']
print ('Lista inicial:',nomes)


#adicionando elementos
nomes.append ('Carlos') #adicona ao final
print ('Após append:',nomes)

nomes.insert (1, 'Fernanda') #insere Fernanda na posição 1
print ('Após insert:',nomes)

#modificando elementos 
nomes[2]='Paulo'#modifica o elemento no indice 2
print ('Após modificação:',nomes)

#removendo elementos 
del nomes[3] #remove o elemento no indice 3
print ('Após del:',nomes)

nomes.remove ('Maria') #remove a primeira ocorrencia de Maria
print ('Após remove:',nomes)

removido = nomes.pop (2) #remove e retorna o elemento no indice 2
(f"Após pop (removido(removido)):")

nomes.clear () #esvazia a lista
print ('Após clear:',nomes)


#Crie um dicionario chamado produtos com as chaves abaixo e depois
#mostre cada info acessando pela chave:

#nome - notebook
#preco - 3500
#estoque - 12

#Então troque:

#nome - desktop
#preco - 1000000

#E adicione a chave:

#disponivel - true

dicionario = {'nome: notebook', 'preco: 3500', 'estoque: 12'}
print(dicionario['nome'])
print(dicionario['preco'])
print(dicionario['estoque'])

dicionario['nome'] = 'desktop'
print(dicionario['nome'])

dicionario['preco'] = '1000000'
print(dicionario['preco'])


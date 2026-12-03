#o que diferencia o set de ducuionario é o tratanebti de seys valores
#se o valor vier como (<chave/key>:<valor>) a varivael é dicionario 
#caso não, els é uma variavekl set

dicionario = {'nome':"patrick", "idade": 20}

#para chamar o valor debtro de um dicionario temos que chaamr a chave/key ndele

print(dicionario['nome'])

#para tricar o valor de yna chave/key, nós chamakos e dedeclaramso ela com
#com o valor novo

dicionario['nome']='joao'
print(dicionario['nome'])

#para add uma chave/key nova com um valor simplesmente chamamos o dicionario
#com o nome da chave que queremis criar e declaramos seu valor
#se a chave não existir, ela é automaticamente criada no dicionario

print(dicionario)
dicionario['cidade']='rio de janeiro'
print(dicionario)

#comando .update({<chave>:<valor>, <chave>:<valor>}) 
# é utilizado para add varias chaves/keys e valores de uma vez só

dicionario.update({'telefone':21999999999, 'email':"fulano.silva@gmail.com"})

# comando .keys() retorna as chaves/keys do dicionario somente

print(dicionario.keys())

#comando .values() retorna os valores do dicionario somente

print(dicionario.values())

#comando .items() retorna as chaves/keys e os valores juntos

print(dicionario.items())

#comando .setfault(<chave/key>,<valor>) retorna a chave especificada caso
#a chave/key não existir ele autom. cria a chave com o valor indicado

print(dicionario.setdefault('nota', 0))

#a variável NovoDicionario exemplo sera criada com os valores da variavel dicionario
#(o dicionario em si) e tambem com a chave extra colocada depois do simbolo "|"

NovoDicionario = dicionario | {'time favorito':'manchester united'} 
print(NovoDicionario)

#comando . pop(<chave/key>) remove chave/key e seu valor com retorno para o valor
#reutilizado

print(dicionario.pop('email'))

#o comando .pop(<chave/key>, <valor>) remove a chave/key e seu valor e caso
#a chave não exista, ela retorna o valor indicado no comando ao inves de 
#retornar nada

print(dicionario.pop('aprovado', 'não encontrado'))

#comando .popitem() remove a ultima chave/key e seu valor adicionados ao dicionario
#retornando ambos a chave/key e seu valor

print(dicionario.popitem())

#comando .del <variavel dicionario>[chave/key)] remove a chave/key e seu valor do
#dicionario e não retornara nenhum valor

del dicionario['cidade']
print(dicionario)

#comando .clear() excluirá tudo da varivavel dicionario e zera

dicionario.clear()
print(dicionario)
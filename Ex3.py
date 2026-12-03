#como fariamos para verificar se cada email em 'tentativas' esta em 'cadastraddos'? 
#se ele for um email novo, cadastre ele na variável 'cadastrados'

cadastrados = {'ana@email.com', 'joao@email.com', 'maria@email.com'}
tentativas = ['joao@email.com', 'pedro@email.com', 'ana@email.com','lucas@email.com']

print(cadastrados)
for i in tentativas:
    if i in cadastrados:
      print(f'Este email {i} já está cadastrado!')
else:
    cadastrados.add(i)
    print(f'Este email {i} foi cadastrado!')
print(cadastrados)    


 




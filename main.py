from funcionarios import Funcionario
from gerencia import Gerencia

gerencia = Gerencia()

while True:
    
    print('''
          1.Cadastrar
          2.Remover
          3.Atualizar
          4.Listar
          5.Sair
          ''')
    
    opcao = input('Escolha uma das opções acima')
    
    match opcao:
        
        case '1':
            nome = input('Digite o nome do funcionario')
            matricula = input('Digite a matricula do funcionario')
            email = input('Digite o email do funcionario')
            senha = input('Digite a senha do funcionario')
            
            objetoFuncionario = Funcionario(nome=nome,matricula=matricula,email=email,senha=senha)
            gerencia.cadastrarFuncionario(objetoFuncionario)
            
        case '2':
            nome = input('Digite o nome do funcionario que vai ser removido')  
            
            print(gerencia.removerFuncionario(nome))
            
        case '3':
            nome = input('Digite o nome do funcionario que vai ser atualizado') 
            novoNome = input('Digite o novo nome')
            novaMatricula = input('Digite a nova matricula')
            novoEmail = input('Digite o novo email')
            novaSenha = input('Digite a nova senha')   
            
            print(gerencia.atualizarFuncionario(nome,novoNome,novaMatricula,novoEmail,novaSenha))  
            
        case '4':
            if not gerencia.registros:
                print('Nenhum funcionario cadastrado') 
            for funcionario in gerencia.registros:
                print(vars(funcionario))
                
        case '5':
            print('Até logo') 
            break
        
        case _:
            print('Opção inválida')              
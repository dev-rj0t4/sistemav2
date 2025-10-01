from funcionarios import Funcionario

class Gerencia:
    
    def __init__(self):
        self.registros = []
        
        admin = Funcionario('administrador', '0001', 'admin@gmail.com', '1234567', 'admin')
        self.registros.append(admin)
        
    def cadastrarFuncionario(self,objetoFuncionario:Funcionario):
        self.registros.append(objetoFuncionario)
        
    def removerFuncionario(self,nomeFuncionario:str):
        for funcionario in self.registros:
            if funcionario.nome == nomeFuncionario:
                self.registros.remove(funcionario)
                return 'O funcionario foi removido com sucesso'  
        return 'Funcionario solicitado não encontrado'   
    
    def buscarFuncionario(self,nomeDoFuncionario:str):
        for funcionario in self.registros:
            if funcionario.nome == nomeDoFuncionario:
                return funcionario
        return None
    
    def atualizarFuncionario(self,nomeDoFuncionario,novoNome,novaMatricula,novoEmail,novaSenha):
        funcionario = self.buscarFuncionario(nomeDoFuncionario)
        if funcionario:
            funcionario.nome = novoNome
            funcionario.matricula = novaMatricula
            funcionario.email = novoEmail
            funcionario.senha = novaSenha
            return 'Os dados do funcionario foram alterados com sucesso'    
        return 'O funcionario solicitado não foi encontrado'
        
    def listarFuncionarios(self):
        return self.registros    
               
class Funcionario:
    
    def __init__(self,nome,matricula,email,senha,tipo='user'):
        self.nome = nome
        self.matricula = matricula
        self.email = email
        self.senha = senha
        self.tipo = tipo
class Funcionario:
    
    def __init__(self, nome, salario_bruto, total_acrescimos=0.0, total_descontos=0.0):
        self._nome = nome
        self._salario_bruto = salario_bruto
        self._total_acrescimos = total_acrescimos
        self._total_descontos = total_descontos

    
    def calcular_salario_liquido(self):
      
        salario_liquido = (
            self._salario_bruto + 
            self._total_acrescimos - 
            self._total_descontos
        )
        return salario_liquido

    
    def get_nome(self):      
        return self._nome
    
    def get_salario_bruto(self):
        return self._salario_bruto

    def get_total_acrescimos(self):
        return self._total_acrescimos

    def get_total_descontos(self):
        return self._total_descontos


    def set_nome(self, novo_nome):
        self._nome = novo_nome
        print(f"Nome atualizado para: {self._nome}")
    
    def set_salario_bruto(self, novo_salario):
        
        if novo_salario >= 0:
            self._salario_bruto = novo_salario
            print(f"Salário Bruto atualizado para: R$ {self._salario_bruto:.2f}")
        else:
            print("Erro: Salário bruto não pode ser negativo.")

    def set_total_acrescimos(self, novo_acrescimo):
        self._total_acrescimos = novo_acrescimo
        print(f"Total de Acréscimos atualizado para: R$ {self._total_acrescimos:.2f}")

    def set_total_descontos(self, novo_desconto): 
        self._total_descontos = novo_desconto
        print(f"Total de Descontos atualizado para: R$ {self._total_descontos:.2f}")
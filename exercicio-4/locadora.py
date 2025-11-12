import datetime


class Cliente:
    """Representa um cliente que pode alugar veículos."""
    def __init__(self, nome):
        self.nome = nome


class Veiculo:
    """Representa um veículo genérico, pai de Carro e Moto."""

   
    def __init__(self, placa, valor):
        self.placa = placa
        self.valor = valor 
        self._alugado = False 
        self.historico = [] 

   
    def alugar(self, cliente, dias):
        """
        Aluga o veículo se ele não estiver alugado.
        Atualiza _alugado e registra no histórico.
        """
        if self._alugado:
            print(f"Veículo de placa {self.placa} NÃO disponível para aluguel")
            return

        
        valor_total = self._calcularAluguel(dias)

        
        self._alugado = True
        
        
        registro = {
            'data': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'tipo': 'Aluguel',
            'cliente': cliente.nome,
            'dias': dias,
            'valor': valor_total
        }
        self.historico.append(registro)
        
        print(f"Aluguel confirmado para o veículo de placa {self.placa}")

    
    def devolver(self):
        """
        Devolve o veículo se ele estiver alugado.
        Atualiza _alugado e registra no histórico.
        """
        if not self._alugado:
            print(f"Veículo de placa {self.placa} NÃO estava alugado")
            return

       
        self._alugado = False
        
       
        registro = {
            'data': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'tipo': 'Devolução',
            'cliente': 'N/A',
            'dias': 0,
            'valor': 0
        }
        self.historico.append(registro)

        print(f"Veículo placa {self.placa} devolvido")
    
    
    def _calcularAluguel(self, dias):
        """Este método deve ser sobrescrito nas subclasses."""
        raise NotImplementedError("Método _calcularAluguel deve ser implementado nas subclasses (Carro/Moto)")

   
    def listarHistorico(self):
        """Imprime o histórico de aluguéis e devoluções do veículo."""
        print(f"\n--- Histórico do veículo de placa {self.placa} ---")
        if not self.historico:
            print("Nenhum registro encontrado.")
            return

        for item in self.historico:
            if item['tipo'] == 'Aluguel':
                print(
                    f"[{item['data']}] **{item['tipo']}** para {item['cliente']} "
                    f"por {item['dias']} dias. Valor: R$ {item['valor']:.2f}"
                )
            elif item['tipo'] == 'Devolução':
                print(f"[{item['data']}] **{item['tipo']}** realizada.")


class Carro(Veiculo):
    """Representa um Carro. O valor do aluguel é obtido pela multiplicação do valor por **pelo menos** dias."""
    
    def __init__(self, modelo, placa, valor):
        super().__init__(placa, valor)
        self.modelo = modelo
    
    
    def _calcularAluguel(self, dias):
      
        dias_calculo = max(1, dias) 
        return self.valor * dias_calculo

    
    def calcularAluguel(self, dias):
        return self._calcularAluguel(dias)



class Moto(Veiculo):
    """Representa uma Moto com regras de desconto/acréscimo no aluguel."""
    
    def __init__(self, modelo, placa, valor):
        super().__init__(placa, valor)
        self.modelo = modelo

    
    def _calcularAluguel(self, dias):
        
        valor_base = self.valor * dias
        
       
        if dias >= 30:
           
            acrescimo = 0.10
        elif dias < 30:
            
            acrescimo = 0.20
        else:
            acrescimo = 0.0 

        valor_total = valor_base * (1 + acrescimo)
        return valor_total

    
    def calcularAluguel(self, dias):
        return self._calcularAluguel(dias)
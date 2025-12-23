class Plan:
    def __init__(self, name, value, time):
        self.name = name
        self.value = value
        self.time = time

    def __str__(self):
        return f'Nome: {self.name} | Valor da mensalidade: {self.value} | Tempo de duração: {self.time} ano'
    
    
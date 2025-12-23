class Client:
    def __init__(self, id, name, age, weight, stature, plan, start_day):
        self.id = id
        self.name = name
        self.age = age
        self.weight = weight
        self.stature = stature
        self.plan = plan
        self.start_day = start_day
    

    def imc(self):
        return f'IMC do aluno {self.name}: {self.weight / self.stature**2} '


    def __str__(self):
        return f'Matrícula: {self.id} | Nome: {self.name} | Plano: {self.plan} | Data inscrição: {self.start_day}'
    

class Presence:
    def __init__(self, registration, date):
        self.registration = registration
        self.date = date


    def __str__(self):
        return f'Matrícula: {self.registration} | Data: {self.date}'
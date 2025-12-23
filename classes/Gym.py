from datetime import datetime
from classes.Client import Client
from classes.Presence import Presence

class Gym:
    def __init__(self, name):
        self.name = name
        self.clients = []
        self.presence = set()
        self.plans = []

    def register_member(self, client):
        self.clients.append(client) #remeber, client is an object


    def show_members(self):
        if self.clients:
            for c in self.clients:
                print(c)

        
        else:
            print('\nNenhum aluno cadastrado no sistema.')
            return

    def search_member(self, id_client):
        for client in self.clients:
            if id_client == client.id:
                return client
            
        return None

    def register_presence(self, id_client):
        client = self.search_member(id_client)
        if client:
            date = datetime.today().date()
            presence = Presence(id_client, date)
            self.presence.add(presence)

        
        else:
            print('Aluno não encontrado')


    def add_plan(self, plan):
        self.plans.append(plan)
    
    def show_plans(self):
        if not self.plans:
            print('Nenhum plano cadastrado.')
            return
        
        for i, plan in enumerate(self.plans, start=1):
            print(f"{i} - {plan}")

    def get_plan_index(self, index):
        if 0 <= index < len(self.plans):
            return self.plans[index]
        return None
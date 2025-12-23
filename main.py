from classes.Client import Client
from classes.Gym import Gym
from classes.Plan import Plan
from classes.Presence import Presence
import random
import datetime
import os


def showMenu():
    print('''
1 - Cadastrar aluno
2 - Buscar aluno
3 - Registrar presença
4 - Mostrar alunos
5 - Mostrar planos
6 - Sair do programa
    ''')

def generateCode(name):
    first_letter = name[0].upper()
    middle = random.randint(1000, 9999)
    last = datetime.datetime.now().year % 100   #pega os dois ultimos digitos

    code = f'{first_letter}{middle}-{last}'
    return code


def register_member(gym):
    name = input('Nome do aluno: ')
    matriculation = generateCode(name)
    
    while True:
        try:
            age = int(input('Informe a idade do aluno: '))
            if age < 0 or age > 100:
                raise ValueError
            break
        except ValueError:
            print('Entrada para idade inválida.')
    
    while True:
        try:
            weight = float(input('Peso: '))
            if weight < 0.0:
                raise ValueError
            break
        except ValueError:
            print('Entrada inválida para o peso.')
    
    while True:
        try:
            stature = float(input('Altura: '))
            break
        except ValueError:
            print('Entrada inválida para altura.')
    
    print('\nPlanos disponíveis: ')
    gym.show_plans()
    print()
    while True:
        try: 
            idx = int(input('Qual plano desejado? '))
            plan = gym.get_plan_index(idx - 1)
            if plan is None:
                raise ValueError
            break
        except ValueError:
            print('Plano inválido.')
    
    date = datetime.date.today()

    client = Client(matriculation, name, age, weight, stature, plan, date)
    gym.register_member(client)

    print('\nAluno registrado com sucesso!')


def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

if __name__ == '__main__':
    gym_name = input('Digite o nome da academia: ')
    gym = Gym(gym_name)

    print(f'\nAcademia {gym.name} criada com sucesso!\n')

    plano_basico = Plan("Básico", 80.0, 1)
    plano_premium = Plan("Premium", 120.0, 1)
    gym.add_plan(plano_basico)
    gym.add_plan(plano_premium)

    while True:
        showMenu()

        while True:
            try:
                op = int(input('Informe a opção desejada: '))
                print()
                if op < 1 or op > 6:
                    raise ValueError
                break
            except ValueError:
                print('Opção inválida, tente novamente...')
        
        if op == 1:
            clear_terminal()
            register_member(gym)
        elif op == 2:
            clear_terminal()
            gym.show_members()
            print()

            id_search = input('Informe a matrícula para pesquisa: ').upper()
            client_search = gym.search_member(id_search)

            if client_search:
                print(client_search)

        elif op == 3:
            clear_terminal()
            gym.show_members()
            print()
            
            id_search = input('Informe a matrícula para pesquisa: ')
            client_presence = gym.search_member(id_search)

            if client_presence:
                print('Presença registrada')

        elif op == 4:
            clear_terminal()
            gym.show_members()

        elif op == 5:
            clear_terminal()
            gym.show_plans()
            
        elif op == 6:
            print('Encerrando o programa...')
            break


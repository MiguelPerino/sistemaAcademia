# 🏋️ Gym Management System


Um sistema de gerenciamento de academia simples e eficiente desenvolvido em **Python**. O software permite o cadastro de alunos, gerenciamento de planos, controle de presença e buscas personalizadas por matrícula.

---

## 🚀 Funcionalidades

O sistema oferece um menu interativo com as seguintes opções:

- **Cadastrar aluno:** Registro com geração automática de matrícula única.
- **Buscar aluno:** Localização rápida através do código de matrícula.
- **Registrar presença:** Controle de entrada dos alunos matriculados.
- **Mostrar alunos:** Listagem completa de todos os membros registrados.
- **Mostrar planos:** Visualização dos planos disponíveis (Ex: Básico e Premium).

---

## 📂 Estrutura de Pastas

Baseado na arquitetura do projeto:

```text
.
├── classes/
│   ├── Client.py       # Definição do objeto Cliente
│   ├── Gym.py          # Lógica de gerenciamento da Academia
│   ├── Plan.py         # Definição dos tipos de planos
│   └── Presence.py     # Lógica de registro de presenças
└── main.py             # Arquivo principal para execução (Menu)
```

# 🛠️ Como Executar
Certifique-se de ter o Python instalado (versão 3.6 ou superior).

Clone o repositório:

```bash
  git clone [https://github.com/seu-usuario/nome-do-repositorio.git](https://github.com/seu-usuario/nome-do-repositorio.git)
```
Navegue até a pasta do projeto:
```bash
cd nome-do-repositorio
Execute o programa:
```
```bash
python main.py
```
📝 Lógica de Matrícula
O sistema gera um código de matrícula inteligente no formato LNNNN-AA:

L: Primeira letra do nome do aluno (em maiúsculo).

NNNN: Quatro números aleatórios.

AA: Os dois últimos dígitos do ano atual.

💻 Exemplo de Uso
Ao iniciar o programa, você dará um nome à sua academia e poderá gerenciar seus alunos através de um menu numérico:

```text
1 - Cadastrar aluno
2 - Buscar aluno
3 - Registrar presença
4 - Mostrar alunos
5 - Mostrar planos
6 - Sair do programa
```

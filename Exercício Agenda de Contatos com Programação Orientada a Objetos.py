class contato:
    def __init__(self, nome, email, telefone ):
        self.nome = nome
        self.email = email
        self.telefone = telefone
class agenda:
    def __init__(self):
        self.lista = {}

    def adicionar(self):
        nome = input('qual o nome do contato? ')
        email = input('qual o email do contato? ')
        telefone = input('qual o telefonedo contato? ')

        novo = contato(nome, email, telefone)
        self.lista[nome] = novo
    def remover(self):
        nome = input('qual o nome do contato para remover? ')
        del self.lista[nome]


    def listar(self):
        for contato in self.lista.values():
            print(f'Nome: {contato.nome}')
            print(f'Email: {contato.email}')
            print(f'Telefone: {contato.telefone}')
            print('-' * 20)
            print()
    def buscar(self, nome):
        if nome in self.lista.keys():
            print(f'Nome: {nome}')
            print(f'Telefone: {self.lista[nome].telefone}')
            print(f'E-mail: {self.lista[nome].email}')
            print('-' * 20)
            print()
    def menu(self):
        while True:
            print(''' 
         1.adicionar um contato
         2. remover um contato
         3. listar todos os contatos
         4. buscar um contato
         5. sair do programa''')
            print('-' * 20)
            opcao = (input('''qual a sua opcao: '''))
            if opcao == '1':
                self.adicionar()

            elif opcao == '2':
                self.remover()

            elif opcao == '3':
                self.listar()

            elif opcao == '4':
                nome = input('Qual o nome do contato? ')
                self.buscar(nome)

            elif opcao == '5':
                break

            print('opcao invalida')
minha_agenda = agenda()
minha_agenda.menu()






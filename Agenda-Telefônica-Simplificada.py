#dic dos contatos
contatos = {}
#def de adicionar contato
def ADICIONAR_CONTATO (nome,numero):
    contatos[nome] = numero
#loop de opçoes de comando dos contatos
while True:
    #print das opçoes
    print(10 * '---')
    print('  comandos do sistema'.upper())
    print(10 * '---')
    print('1. ADICIONAR CONTATO\n'
          '2. alterar contato\n'
          '3. remover contato\n'
          '4. lista de contatos\n'
          '5. sair'.upper())
    print(10 * '---')

    #escolha do usuario
    r = int(input('qual sua escolha?: '))
    print(10 * '---')
    #se for um
    if r == 1:
        nome = input('nome do contato: ')
        numero = input(f'numero do contato  {nome}: ')
        ADICIONAR_CONTATO(nome,numero)
        print(10 * '---')
        print()
        print('\033[92m' + f'o contato {nome} foi adicionado !!!!'.upper() + '\033[0m')
        print()
    #se for dois

    elif r == 2:
        nome = input('qual contato voce quer alterar:')
        if nome in contatos:
            new_number = int(input('digite o novo numero'))
            contatos[nome] = new_number
            print('\033[92m' + f'o contato {nome} foi alterado com sucesso !!!!'.upper() + '\033[0m')
        else:
            print("\033[31m" + "contato não encontrado!!!".upper() + "\033[0m")

     #se for tres
    elif r == 3:
        nome = input('qual contato voce quer apaga: ')
        if nome in contatos:
            del contatos[nome]
            print(f'contato {nome} apagado com sucesso!!! '.upper())
        else:
            print()
            print("\033[31m" + "contato não encontrado!!!".upper() + "\033[0m")
            print()

    elif r == 4:
        print(10*'---')
        print('  lista de contatos'.upper())
        print(10 * '---')
        for c,n in  contatos.items():
            print(f'{c} : {n}')
    elif r == 5:
        print('\033[92m' + 'programa encerrado com sucesso!!!!'.upper()+'\033[0m')
        print()
        break
    else:
        print("\033[31m" + "erro desconhecido!!!".upper() + "\033[0m")


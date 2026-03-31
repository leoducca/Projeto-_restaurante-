import os

restaurantes = [{'nome':'Praça', 'categoria': 'Japonesa', 'ativo':False }, 
                {'nome':'Pizza Suprema', 'categoria': 'Pizza', 'ativo':True},
                {'nome':'Cantina', 'categoria': 'Italiana', 'ativo':False }] # criando uma lista. É considerado uma lista por conta dos []

def exibir_nome_do_programa():
    print ('''
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
       ''' )

def exbir_opcoes(): #menu de cadastro principal
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Alterar estado do restaurante')
    print('4. Sair\n')

def finalizar_app(): # aqui é usado para a limpeza do sistema assim que é finalizado (cls).
    exibir_subtitulo('Finalizar o app')

def voltar_ao_menu_principal():
    input('\nDigite uma tecla para voltar a tela inicial ')
    main() # esse main serve para que o sistema limpe após o usuário digitar uma tecla e assim voltando para o menu principal.

def opcao_invalida(): # essa opção serve para caso o Usuário informe uma tecla erradaa, vai ser executada as variaveis seguintes.
    print('Opção Inválida!')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    os.system('cls')
    linha = '*' * (len(texto)) #aqui vai colocar uma determinada quantidade de * para uma determinada quantidade de letras que vai receber como parametro. linha = '*' * (len(texto)) = vai contar quantas letras eu tenho e vai multiplicar pela quantidad de elemento que vou ter.
    print(linha)
    print(texto) # essas linha em cima e embaixo desse print, é os * colocados da linha 36, assim fazendo uma "personalização" usando os *
    print(linha)
    print()

def cadastrar_novo_restaurante():
    ''' Essa função é responsável por cadastrar um novo restaurante.

    Inputs: 
        - Nome do restaurante
        - Categoria

    Output:
        - Adiciona um novo restaurante a lista de restaurantes
    
     '''

    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')
    dados_do_restaurante = {'nome': nome_do_restaurante,
                            'categoria': categoria, 
                            'ativo':False
                            }
    restaurantes.append(dados_do_restaurante) #append = colocar/anexar. Lendo oque quero colocar dentro da lista restaurante (nome_do_restaurante)
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!')
    voltar_ao_menu_principal()

def listar_restaurante():
    ''' Essa função é responsavel por listar os restaurantes cadastrados '''

    exibir_subtitulo('Listando do restaurantes')

    print(f'{'Nome do restaurante'.ljust(22)} | {'categoria'.ljust(20)} | Status\n' ) # Aqui esta dando os espaçamentos nos "titulos" dos restaurantes listados
    for restaurante in restaurantes: # Uso como traço de repetição, vai puxar o primeiro nome da lista restaurantes e em seguida o segundo nome...
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo =  'ativado' if restaurante ['ativo'] else 'desativado' # O uso do if e else nessa linha foi para alterar o nome de exibição de True para ativado e False para desativado
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo} ') # O '  .ljust(20)  ' é usado para dar os espaçamentos entre os caracter de exibição.

    voltar_ao_menu_principal()

def alternar_estado_do_restaurante(): 

    ''' Essa função é responsavel por alternar o estado do restaurantes, Ativo para desativado e vice versa'''

    exibir_subtitulo ('Alternando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante ['ativo'] # esse NOT significa a inversão dos valores que ele tem: se for VERDADEIRO vai se tornar FALSO e se for FALSO vai se tornar VERDADEIRO
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso' 
            print(mensagem)
    if not restaurante_encontrado: # se o restaurante não foi achado, irá aparecer a mensagem a baixo e só vai aparecer caso o programa for falso.
        print('O restaurante não foi encontrado')

    voltar_ao_menu_principal()


def escolher_opcao():
    '''Essa é exibida para escolher quais opçãos você acessar'''

    try: # código que pode dar erro
        opcao_escolhida = int(input('Escolha uma opção: '))
        # opcao_escolhida = int(opcao_escolhida)
        
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurante()
        elif opcao_escolhida == 3:
            alternar_estado_do_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app ()
        else:
            opcao_invalida()
    except: # o que fazer se der erro
        opcao_invalida ()

def main(): # uso do main é responsavel para "ativar" todas as funções de uma só vez 
    os.system('cls') # linha 19
    exibir_nome_do_programa() # linha 3
    exbir_opcoes()#linha 12 + 1
    escolher_opcao()# 28 


if __name__ == '__main__': # serve para controlar quando um arquivo Python deve executar um código automaticamente.
    main ()

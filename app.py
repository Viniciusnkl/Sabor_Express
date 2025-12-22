import os
restaurantes = [{'Nome':'Seringueira', 'Categoria':'Comida Brasileira','Ativo':False},
                {'Nome':'Japa','Categoria':'Japonesa','Ativo':True} ,
                {'Nome':'Habibs','Categoria':'Arabe','Ativo':False},
                {'Nome':'Pizza Hut','Categoria':'Pizza','Ativo':True} ]


def exibir_nome_programa():
    ''' ESTA FUNÇÃO EXIBE O NOME DO APP NO INICIO DA EXECUÇÃO DO CÓDIGO'''
    print('''
       
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░\n''')
print()

def exibir_opcao():
    ''' EXIBE AS OPÇOES PARA O USUARIO FAZER A ESCOLHA'''
    print(' 1. Cadastrar restaurante \n 2. Listar restaurante \n 3. Altenar estado do  restaurante \n 4. Sair ')

def finalizar_app():
    '''EXIBE MENSAGEM DE ENCERRAMENTO DO'''
    exibir_subtitulo('Encerrando app')
    print()

def voltar_ao_menu_pricipal():
    
    input('\nDigite uma tecla para voltar ao menu principal')
    main()


def opcao_invalida():
    '''EXIBE MENSAGEM DE OPÇÃO INVALIDA E USA A FUNÇAO voltar_ao_menu_principal() PARA VOLTAR AO MENU'''
    print('Opção iválida!\n')
    voltar_ao_menu_pricipal()

def exibir_subtitulo(texto):
    '''ESTA FUNÇÃO TEM O OBJETIVO DE LIMPAR O TERMINAL E MOSTRAR OS SUBTITULOS APOS A ESCOLHA DO USUARIO'''
    os.system('cls')
    linha = '*' *  (len(texto) )
    print(linha)
    print(texto)
    print(linha)
    print()

    
def cadastrar_novo_restaurante():
    ''' Essa função é responsavel por cadastrar um novo restaurante 
    
    Inputs:
    - Nome do Restaurante
    - Categoria

    Output:
    - Adiciona um novo restaurante a lista de restaurantes
    
    '''
    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar:')
    categoria = input(f'Digite o nome do restaurante da categoria do restaurante {nome_do_restaurante}:')
    dados_do_restaurante = {'Nome':nome_do_restaurante,'Categoria':categoria,'Ativo':False}
    restaurantes.append(dados_do_restaurante)
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!!\n')

    voltar_ao_menu_pricipal()

    
def Listar_Restaurante():
    ''' ESTA FUNÇÃO TEM O OBJETIVO DE MOSTRAR OS RESTAURANTES CADASTRADOS
    NOME DO RESTAURANTE|CATEGORIA|STATUS
    NO FINAL OPÇÃO DE VOLTAR AO MENU
    '''
    exibir_subtitulo('Listando restaurantes')

    print(f'{'Nome do restaurante'.ljust(22)}|{'Categoria'.ljust(20)}|Status')

    for restaurante in restaurantes:
        nome_restaurante = restaurante['Nome']
        categoria = restaurante['Categoria']
        ativo = 'Ativado ' if restaurante['Ativo'] else 'Desativado'
        print(f'- {nome_restaurante.ljust(20)}|{categoria.ljust(20)}|{ativo}')

    voltar_ao_menu_pricipal()

def altenar_estado_restaurante():
    '''ESTA FUNÇÃO TEM O OBJETIVO DE MUDAR O STATUS DO RESTAURANTES CADASTRADOS E TAMBEM VERIFICA CE O RESTAURANTE QUE O USUARIO DIGITOU ESTA CADASTRADO
    INPUT:
    - NOME DO RESTAURANTE
    OUTPUT:
    - MUDANÇA DO ESTADO DO RESTAURANTE
    - RESTAUNTE NÃO FOI ENCONTRADO
    volta ao menu principal
    '''
    exibir_subtitulo('Alternando estado do restaurante')
    nome_restaurante= input('Digite o nome do restaurante que deseja alterar o estado:')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['Nome']:
            restaurante_encontrado = True
            restaurante['Ativo'] = not restaurante['Ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso!!'if restaurante['Ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)
    if not restaurante_encontrado:
        print('O restaurante não foi encontrado')



    voltar_ao_menu_pricipal()


def escolher_opcao():
    ''' ESCOLHA DA OPÇÃO DESEJADA PELO USUARIO
    INPUT:
    - ESCOLHA UMA OPÇÃO
    OUTPUT:
    - TE LEVA A OPÇÃO ESCOLHIDA

    '''
    try:
        opcao_escolhida = int(input('Escolha uma opção:'))
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2 :
            Listar_Restaurante()
        elif opcao_escolhida == 3:
           altenar_estado_restaurante()
        
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    '''LIMPA O TERMINAL E PUXA AS FUNÇÕES DO MENU PRINCIPAL'''
    os.system('cls')
    exibir_nome_programa()
    exibir_opcao()
    escolher_opcao()


if __name__ == '__main__':
    main()
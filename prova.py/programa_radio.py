def duracao_musica(duracao):
    if not duracao.isdigit():
        print('Duração inválida. Digite um número inteiro.')
        return None
    duracao = int(duracao)
    if 30 <= duracao <= 900:
        print('Duração válida.')
        return duracao
    else:
        print('Duração inválida. Deve estar entre 30 e 900 segundos.')
        return None


def consultar_estatisticas():
    contador = {'rock': 0, 'pop': 0, 'sertanejo': 0, 'mpb': 0}
    total = 0
    mais_longa = None  # (duracao, genero)
    mais_curta = None  # (duracao, genero)

    try:
        with open('musicas.txt', 'r', encoding='utf-8-sig') as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha or ';' not in linha:
                    continue
                genero, duracao = linha.split(';', 1)
                duracao = int(duracao)

                total += 1
                if genero in contador:
                    contador[genero] += 1

                if mais_longa is None or duracao > mais_longa[0]:
                    mais_longa = (duracao, genero)
                if mais_curta is None or duracao < mais_curta[0]:
                    mais_curta = (duracao, genero)
    except FileNotFoundError:
        pass

    print('==== Estatísticas ====')
    if total == 0:
        print('Nenhuma música cadastrada.')
        return

    print(f'a) Total de músicas cadastradas: {total}')
    print('b) Quantidade por gênero:')
    for genero, quantidade in contador.items():
        print(f'   {genero}: {quantidade}')
    print(f'c) Música mais longa: {mais_longa[1]}; {mais_longa[0]} segundos')
    print(f'd) Música mais curta: {mais_curta[1]}; {mais_curta[0]} segundos')


print('==== Sistema de programação da rádio ====')

while True:
    opcao = input('\n1. Cadastrar música\n2. Listar músicas\n3. Consultar estatísticas\n4. Sair\nEscolha uma opção: ')

    if opcao == '4':
        print('Saindo...')
        break

    elif opcao == '1':
        duracao = None
        while duracao is None:
            duracao = duracao_musica(input('Digite a duração da música (em segundos): '))

        generos = {'1': 'rock', '2': 'pop', '3': 'sertanejo', '4': 'mpb'}
        genero = None
        while genero is None:
            print('Gênero musical:')
            escolha = input('1. rock\n2. pop\n3. sertanejo\n4. mpb\nEscolha: ').strip().lower()
            if escolha in generos:
                genero = generos[escolha]
            elif escolha in generos.values():
                genero = escolha
            else:
                print('Opção inválida. Escolha entre as opções apresentadas')
                continue
            print(f'Gênero escolhido: {genero}')

        with open('musicas.txt', 'a', encoding='utf-8') as arquivo:
            arquivo.write(f'{genero};{duracao}\n')
        print('Música cadastrada com sucesso!')

    elif opcao == '2':
        print('==== Músicas cadastradas ====')
        numero = 0
        try:
            with open('musicas.txt', 'r', encoding='utf-8-sig') as arquivo:
                for linha in arquivo:
                    linha = linha.strip()
                    if not linha or ';' not in linha:
                        continue
                    genero, duracao = linha.split(';', 1)
                    numero += 1
                    print(f'Música {numero} {genero}; {duracao} segundos')
        except FileNotFoundError:
            pass
        if numero == 0:
            print('Nenhuma música cadastrada.')

    elif opcao == '3':
        consultar_estatisticas()

    else:
        print('Opção inválida.')

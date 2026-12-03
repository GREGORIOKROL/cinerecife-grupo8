# CineRecife - sistema de bilheteria e bomboniere
# Grupo 8

GRUPO = 8
INTEGRANTES = [
    ('Abner Souza de Barros', '255307'),
    ('Gregório Luis Brito Krol', '255672'),
    ('Joao Vitor Viana', '255037'),
    ('Gabriel Melo Gaioso', '256281')
]

PRECO_INTEIRA = 35.00
CAPACIDADE = 60
ASSENTOS_PREFERENCIAIS = 5      # assentos de 1 a 5 são preferenciais
DIA_PROMOCIONAL = 'quinta'
DESCONTO = 0.15
CLASSIFICACOES_VALIDAS = (0, 10, 12, 14, 16, 18)

filmes = [
    {'codigo': 101, 'titulo': 'Maré Alta no Capibaribe', 'genero': 'Drama', 'classificacao': 12, 'duracao': 110,
     'sessoes': ('14:00', '19:00'), 'ocupados': {'14:00': set(), '19:00': set()}},
    {'codigo': 102, 'titulo': 'Robôs do Sertão', 'genero': 'Ficção científica', 'classificacao': 10, 'duracao': 95,
     'sessoes': ('15:30', '18:00', '20:30'), 'ocupados': {'15:30': set(), '18:00': set(), '20:30': set()}},
    {'codigo': 103, 'titulo': 'O Segredo do Casarão', 'genero': 'Terror', 'classificacao': 16, 'duracao': 102,
     'sessoes': ('21:00',), 'ocupados': {'21:00': set()}},
    {'codigo': 104, 'titulo': 'Frevo no Pé', 'genero': 'Comédia', 'classificacao': 0, 'duracao': 88,
     'sessoes': ('13:00', '16:00'), 'ocupados': {'13:00': set(), '16:00': set()}},
    {'codigo': 105, 'titulo': 'Encontro no Recife Antigo', 'genero': 'Romance', 'classificacao': 12, 'duracao': 100,
     'sessoes': ('17:00',), 'ocupados': {'17:00': set()}}
]

vendas = []
proximo_id = 1

produtos = {
    'pipoca': {'nome': 'Pipoca média', 'preco': 18.00, 'estoque': 30},
    'refri': {'nome': 'Refrigerante 500 ml', 'preco': 9.00, 'estoque': 40},
    'agua': {'nome': 'Água 500 ml', 'preco': 5.00, 'estoque': 25},
    'chocolate': {'nome': 'Chocolate', 'preco': 7.50, 'estoque': 20}
}
vendas_bomboniere = []

def exibir_menu():
    print('\n===== CINERECIFE =====')
    print('1 - Listar filmes em cartaz')
    print('2 - Cadastrar filme')
    print('3 - Remover filme')
    print('4 - Buscar filmes por gênero')
    print('5 - Vender ingresso')
    print('6 - Cancelar venda')
    print('7 - Relatório da bilheteria')
    print('8 - Bomboniere')
    print('0 - Sair')

def ler_inteiro(mensagem, minimo, maximo):
    # repete até o usuário digitar um número inteiro dentro do intervalo
    while True:
        try:
            numero = int(input(mensagem))
            if numero >= minimo and numero <= maximo:
                return numero
        except ValueError:
            pass
        print(f'Digite um inteiro entre {minimo} e {maximo}.')

def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto != '':
            return texto
        print('O campo não pode ficar vazio.')


def ler_opcao(mensagem, opcoes):
    while True:
        resposta = input(mensagem).strip().upper()
        if resposta in opcoes:
            return resposta
        print('Opção inválida.')

def horario_valido(horario):
    # formato HH:MM, por exemplo 14:30
    if len(horario) != 5 or horario[2] != ':':
        return False
    hora = horario[:2]
    minuto = horario[3:]
    if not hora.isdigit() or not minuto.isdigit():
        return False
    return int(hora) < 24 and int(minuto) < 60


def buscar_filme(filmes, codigo):
    for filme in filmes:
        if filme['codigo'] == codigo:
            return filme
    return None

def listar_filmes(filmes):
    for filme in sorted(filmes, key=lambda f: f['titulo'].lower()):
        if filme['classificacao'] == 0:
            classificacao = 'Livre'
        else:
            classificacao = f"{filme['classificacao']} anos"
        horas = filme['duracao'] // 60
        minutos = filme['duracao'] % 60
        print(f"\n{filme['codigo']} - {filme['titulo']} | {filme['genero']} | {classificacao} | {horas}h{minutos:02d}min")
        for horario in filme['sessoes']:
            livres = CAPACIDADE - len(filme['ocupados'][horario])
            print(f'  {horario}: {livres} assentos livres')


def cadastrar_filme(filmes):
    while True:
        codigo = ler_inteiro('Código: ', 0, 999999)
        if buscar_filme(filmes, codigo) is None:
            break
        print('Código já cadastrado.')
    titulo = ler_texto('Título: ')
    genero = ler_texto('Gênero: ').capitalize()   # evita "drama" e "Drama" como gêneros diferentes
    while True:
        classificacao = ler_inteiro('Classificação (0, 10, 12, 14, 16, 18): ', 0, 18)
        if classificacao in CLASSIFICACOES_VALIDAS:
            break
        print('Classificação inválida.')
    duracao = ler_inteiro('Duração em minutos: ', 60, 240)
    quantidade = ler_inteiro('Quantidade de sessões: ', 1, 4)

    horarios = []
    ocupados = {}
    for i in range(quantidade):
        while True:
            horario = ler_texto(f'Horário da sessão {i + 1} (HH:MM): ')
            if not horario_valido(horario):
                print('Horário inválido. Use o formato HH:MM.')
            elif horario in horarios:
                print('Horário repetido.')
            else:
                horarios.append(horario)
                ocupados[horario] = set()
                break

    filme = {'codigo': codigo, 'titulo': titulo, 'genero': genero, 'classificacao': classificacao,
             'duracao': duracao, 'sessoes': tuple(horarios), 'ocupados': ocupados}
    filmes.append(filme)
    print('Filme cadastrado com sucesso!')

def remover_filme(filmes, vendas):
    codigo = ler_inteiro('Código do filme: ', 0, 999999)
    filme = buscar_filme(filmes, codigo)
    if filme is None:
        print('Filme não encontrado.')
        return
    for venda in vendas:
        if venda['codigo_filme'] == codigo:
            print('Remoção bloqueada: existem vendas registradas.')
            return
    filmes.remove(filme)
    print('Filme removido.')

def filmes_por_genero(filmes, genero):
    return list(filter(lambda f: f['genero'].lower() == genero.strip().lower(), filmes))


def validar_idade(idade, classificacao):
    return idade >= classificacao


def calcular_preco(preco_base, tipo='inteira', promocional=False):
    valor = preco_base
    if tipo == 'meia':
        valor = valor * 0.5
    if promocional:
        valor = valor * (1 - DESCONTO)
    return round(valor, 2)


def vender_ingresso(filmes, vendas, promocional):
    global proximo_id

    codigo = ler_inteiro('Código do filme: ', 0, 999999)
    filme = buscar_filme(filmes, codigo)
    if filme is None:
        print('Filme não encontrado.')
        return

    for i in range(len(filme['sessoes'])):
        print(f"{i + 1} - {filme['sessoes'][i]}")
    escolha = ler_inteiro('Sessão: ', 1, len(filme['sessoes']))
    sessao = filme['sessoes'][escolha - 1]
    ocupados = filme['ocupados'][sessao]

    if len(ocupados) == CAPACIDADE:
        print('Sessão lotada.')
        return

    idade = ler_inteiro('Idade: ', 0, 150)
    if not validar_idade(idade, filme['classificacao']):
        print(f"Venda bloqueada: filme para maiores de {filme['classificacao']} anos")
        return

    preferencial = ler_opcao('Cliente preferencial (S/N)? ', ('S', 'N')) == 'S'

    # monta a lista de assentos que ESTE cliente pode escolher
    livres = []
    for assento in range(1, CAPACIDADE + 1):
        if assento in ocupados:
            continue
        if assento <= ASSENTOS_PREFERENCIAIS and not preferencial:
            continue
        livres.append(assento)

    if len(livres) == 0:
        print('Restam apenas assentos preferenciais.')
        return
    print('Assentos livres:', livres)

    while True:
        assento = ler_inteiro('Assento: ', 1, CAPACIDADE)
        if assento in livres:
            break
        print('Assento indisponível. Escolha um da lista.')

    opcao = ler_opcao('Ingresso (I/M): ', ('I', 'M'))
    if opcao == 'M':
        tipo = 'meia'
    else:
        tipo = 'inteira'

    valor = calcular_preco(PRECO_INTEIRA, tipo, promocional)
    ocupados.add(assento)
    venda = {'id': proximo_id, 'codigo_filme': codigo, 'titulo': filme['titulo'],
             'sessao': sessao, 'assento': assento, 'tipo': tipo, 'valor': valor}
    vendas.append(venda)
    proximo_id += 1

    print('\n===== COMPROVANTE =====')
    print(f"Venda: {venda['id']} | Código: {codigo} | Filme: {filme['titulo']}")
    print(f'Sessão: {sessao} | Assento: {assento} | Tipo: {tipo} | Valor: R$ {valor:.2f}')

def cancelar_venda(filmes, vendas):
    id_venda = ler_inteiro('ID da venda: ', 1, 999999)
    for venda in vendas:
        if venda['id'] == id_venda:
            filme = buscar_filme(filmes, venda['codigo_filme'])
            filme['ocupados'][venda['sessao']].remove(venda['assento'])   # libera o assento
            vendas.remove(venda)
            print(f"Venda cancelada. Estorno: R$ {venda['valor']:.2f}")
            return
    print('Venda não encontrada.')


def vender_bomboniere(produtos, vendas_bomboniere):
    carrinho = {}   # código do produto -> quantidade
    while True:
        print('\n===== BOMBONIERE =====')
        for codigo in produtos:
            p = produtos[codigo]
            no_carrinho = carrinho.get(codigo, 0)
            print(f"{codigo} - {p['nome']} | R$ {p['preco']:.2f} | Disponível: {p['estoque'] - no_carrinho}")

        codigo = input('Nome do produto, ex.: pipoca (0 para finalizar): ').strip().lower()
        if codigo == '0':
            break
        if codigo not in produtos:
            print('Produto inválido.')
            continue

        disponivel = produtos[codigo]['estoque'] - carrinho.get(codigo, 0)
        if disponivel == 0:
            print('Produto sem estoque disponível.')
            continue
        quantidade = ler_inteiro('Quantidade: ', 1, disponivel)
        carrinho[codigo] = carrinho.get(codigo, 0) + quantidade   # soma se o produto já estava no carrinho

    if len(carrinho) == 0:
        print('Carrinho vazio.')
        return

    total = 0
    for codigo in carrinho:
        total += produtos[codigo]['preco'] * carrinho[codigo]

    # combo: 10% de desconto apenas sobre a pipoca e o refrigerante
    if 'pipoca' in carrinho and 'refri' in carrinho:
        valor_combo = produtos['pipoca']['preco'] * carrinho['pipoca'] + produtos['refri']['preco'] * carrinho['refri']
        total = total - valor_combo * 0.10
        print('Desconto de combo: 10% na pipoca e no refrigerante.')

    total = round(total, 2)
    print(f'Total: R$ {total:.2f}')
    if ler_opcao('Confirmar compra (S/N)? ', ('S', 'N')) == 'N':
        print('Compra cancelada.')
        return

    for codigo in carrinho:
        produtos[codigo]['estoque'] -= carrinho[codigo]
    vendas_bomboniere.append({'itens': carrinho, 'total': total})

    print('===== COMPROVANTE BOMBONIERE =====')
    for codigo in carrinho:
        subtotal = produtos[codigo]['preco'] * carrinho[codigo]
        print(f"{produtos[codigo]['nome']} x {carrinho[codigo]} | R$ {subtotal:.2f}")
    print(f'Total pago: R$ {total:.2f}')


def gerar_relatorio(filmes, vendas, produtos, vendas_bomboniere):
    total = sum([v['valor'] for v in vendas])
    inteiras = len([v for v in vendas if v['tipo'] == 'inteira'])
    meias = len(vendas) - inteiras
    print(f'\nBilheteria: R$ {total:.2f} | Ingressos: {len(vendas)} | Inteiras: {inteiras} | Meias: {meias}')

    # conta ingressos por filme e guarda os gêneros em um set
    contagem = {}
    generos = set()
    for filme in filmes:
        contagem[filme['codigo']] = 0
        generos.add(filme['genero'])
    for venda in vendas:
        contagem[venda['codigo_filme']] += 1

    for filme in filmes:
        print(f"{filme['titulo']}: {contagem[filme['codigo']]} ingressos")
        for sessao in filme['sessoes']:
            taxa = len(filme['ocupados'][sessao]) * 100 / CAPACIDADE
            print(f'  {sessao}: {taxa:.2f}% de ocupação')

    if len(vendas) == 0:
        print('Nenhuma venda de ingresso registrada.')
    else:
        mais_vendido = max(contagem.values())
        for filme in filmes:
            if contagem[filme['codigo']] == mais_vendido:
                print(f"Mais vendido: {filme['titulo']} ({mais_vendido})")
        # simulação de reajuste de 10% no valor dos ingressos
        reajustes = list(map(lambda v: v['valor'] * 1.10, vendas))
        print('Simulação de reajuste de 10%:')
        for i in range(len(vendas)):
            print(f"Venda {vendas[i]['id']}: R$ {reajustes[i]:.2f}")

    print('Gêneros em cartaz:', sorted(generos))

    total_b = sum([v['total'] for v in vendas_bomboniere])
    print(f'Bomboniere: R$ {total_b:.2f} | Total geral: R$ {total + total_b:.2f}')

    if len(vendas_bomboniere) == 0:
        print('Nenhuma venda na bomboniere.')
    else:
        quantidades = {}
        for codigo in produtos:
            quantidades[codigo] = 0
        for compra in vendas_bomboniere:
            for codigo in compra['itens']:
                quantidades[codigo] += compra['itens'][codigo]
        maior = max(quantidades.values())
        for codigo in quantidades:
            if quantidades[codigo] == maior:
                print(f"Produto mais vendido: {produtos[codigo]['nome']} ({maior} unidades)")


def ler_dia():
    dias = ('segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado', 'domingo')
    while True:
        dia = input('Qual é o dia da semana hoje? (ex.: quinta): ').strip().lower()
        dia = dia.replace('-feira', '').replace('ç', 'c').replace('á', 'a')   # aceita "terça-feira", "sábado" etc.
        if dia in dias:
            return dia
        print('Informe o dia da semana.')


def executar():
    print(f'Grupo {GRUPO} · Variante 6-7')
    for integrante in INTEGRANTES:
        print(f'{integrante[0]} - {integrante[1]}')

    dia = ler_dia()
    promocional = dia == DIA_PROMOCIONAL
    if promocional:
        print('Dia promocional: 15% de desconto nos ingressos.')

    while True:
        exibir_menu()
        opcao = ler_inteiro('Opção: ', 0, 8)

        if opcao == 0:
            bilheteria = sum([v['valor'] for v in vendas])
            bomboniere = sum([v['total'] for v in vendas_bomboniere])
            print(f'Ingressos vendidos: {len(vendas)} | Bilheteria: R$ {bilheteria:.2f}')
            print(f'Total geral: R$ {bilheteria + bomboniere:.2f}')
            print('Obrigado por utilizar o CineRecife!')
            break
        elif opcao == 1:
            if len(filmes) == 0:
                print('Nenhum filme cadastrado.')
            else:
                listar_filmes(filmes)
        elif opcao == 2:
            cadastrar_filme(filmes)
        elif opcao == 3:
            remover_filme(filmes, vendas)
        elif opcao == 4:
            genero = input('Gênero: ')
            encontrados = filmes_por_genero(filmes, genero)
            if len(encontrados) == 0:
                print('Nenhum filme encontrado nesse gênero.')
            else:
                listar_filmes(encontrados)
        elif opcao == 5:
            vender_ingresso(filmes, vendas, promocional)
        elif opcao == 6:
            cancelar_venda(filmes, vendas)
        elif opcao == 7:
            gerar_relatorio(filmes, vendas, produtos, vendas_bomboniere)
        elif opcao == 8:
            vender_bomboniere(produtos, vendas_bomboniere)


if __name__ == '__main__':
    try:
        executar()
    except (EOFError, KeyboardInterrupt):
        print('\nPrograma encerrado.')
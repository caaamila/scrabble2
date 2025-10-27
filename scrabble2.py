#Srabble2 - IST-FP-2025/2026
#autora - camilajoaomarques07@gmail.com


LETRAS_ABECEDARIO = ['A', 'B', 'C', 'Ç', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'L', 'M', 'N', 'O',
                    'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'X', 'Z']

ORDEM_LETRAS = {letra: idx for idx, letra in enumerate(LETRAS_ABECEDARIO)}

TAMANHO_TABULEIRO = 15
CASA_LIVRE = '.'
CASA_CENTRAL=8

# TAD casa
# O TAD imutável casa é usado para representar uma casa do tabuleiro de Scrabble.
# As operações básicas associadas a este TAD são:

def cria_casa(lin, col):
    """
    Construtor
    Cria um tuplo que é a casa com (linha, coluna)

    Argumentos:
            linha (int):
            coluna (int):
    Devolve:
        casa: (linha, coluna)

    """
    if not (isinstance(lin, int) and isinstance(col, int) and 1 <= lin <= 15 and 1 <= col <= 15):
        raise ValueError("cria_casa: argumentos inválidos")
    return (lin,col)

"""
Seletores

    obtem_col - Obtem a coluna da casa

    obtem_lin - Obtem a linha da casa

    eh_casa - Vê se é uma casa
"""
def obtem_col(c):
    return c[1]

def obtem_lin(c):
   return c[0]

def eh_casa(arg):
    """
    Verifica se arg é uma casa válida do tabuleiro
    Uma casa válida é um tuplo de 2 inteiros entre 1 e 15 (inclusive)
    """
    if not isinstance(arg,tuple):
        return False
    
    if len(arg)!=2:
        return False
    
    if not (isinstance(arg[0], int) and isinstance(arg[1], int)):
        return False
    
    linha=obtem_lin(arg)
    coluna=obtem_col(arg)

    if not (1 <= linha <= TAMANHO_TABULEIRO and 1 <= coluna <= TAMANHO_TABULEIRO):
        return False
    
    return True

def casas_iguais(c1,c2):
    """
    Teste
        casas_iguais - Testa se as casas são iguas se forem devolve True caso contrário devolve False
    """
    if eh_casa(c1) and eh_casa(c2) and c1[0]==c2[0] and c1[1]==c2[1]:
        return True
    else:
        return False

"""
Transformador

    casa_para_str - Devolve uma string na forma (linha, coluna)
    str_para_casa - Limpa os espaços e parênteses da string divide onde há virgula e devolve uma casa a partir dessa string

"""
def casa_para_str(c):
    return f"({c[0]},{c[1]})"

def str_para_casa(s):
    s_limpa=s.strip().replace('(', '').replace(')', '').replace(' ', '')
    partes = s_limpa.split(',')
    
    if len(partes) != 2:
        raise ValueError("str_para_casa: argumento inválido")
        
    linha=int(partes[0])
    coluna=int(partes[1])     
    return cria_casa(linha, coluna)


def incrementa_casa(c, d, s):
    
    """
    Funções de alto nivel

    incrementa_casa - Incrementa a casa (c) com "s" segundo a direção colocada no input 

    Argumentos:
        c - casa inicial
        d - direção ('H' para horizontal, 'V' para vertical)
        s - número de posições a incrementar (não negativo)
    Devolve:
            Nova casa incrementada, ou a casa original se:
            - Os argumentos forem inválidos
            - O incremento sair dos limites do tabuleiro (1 a 15)
    """
    if not (eh_casa(c) and isinstance(s, int) and s>=0):
       return c
        
    lin=obtem_lin(c)
    col=obtem_col(c)
    
    if d=="H":
        nova_col=col+s
        if 1<=nova_col<=TAMANHO_TABULEIRO:
            return cria_casa(lin,nova_col)
    elif d=="V":
        nova_lin=lin+s
        if 1<=nova_lin<=TAMANHO_TABULEIRO:
            return cria_casa(nova_lin,col)
    return c

#TAD Jogador
# O TAD jogador é usado para representar um jogador do jogo Scrabble, a sua pontuação e letras.
# Os jogadores podem ser humanos ou agentes. As operações básicas associadas a este TAD são:
"""
Construtor

cria_humano - cria um jogador humano

cria_agente - cria um jogador BOT

"""
def cria_humano(nome):
    """      
    Argumentos:
        nome: nome do jogador
    Devolve - dicionário com as seguintes chaves:
        nome: nome do jogador
        pontos: pontos do jogador (int)
        letras: lista com as letras do jogador
        
    """
    if not isinstance(nome, str) or len(nome) == 0:
        raise ValueError("cria_humano: argumento inválido")
    else:
        return {"nome":nome, "pontos":0, "letras":[]}


def cria_agente(nivel):
    """     
    Argumentos:
        nivel: nivel de dificuldade do BOT (nome dele)

    Devolve - dicionário com as seguintes chaves:
        nivel: nivel de dificuldade do BOT 
        pontos (int): pontos do jogador 
        letras: lista com as letras do jogador
    """
    if not (nivel=="FACIL" or nivel=="MEDIO" or nivel=="DIFICIL"):
        raise ValueError("cria_agente: argumento inválido")
    else:
        return  {"nivel":nivel, "pontos":0, "letras":[]}


"""
Seletores
"""
def jogador_identidade(j):
    """
    Argumentos:
        jogador: dicionário
    Devolve:
        se for humano:
        devolve o valor da chave "nome" do dicionario jogador
        se for agente:
        devovle o valor da chave "nivel" do dicionario jogador
    """
    if 'nome' in j:
        return j['nome']
    if 'nivel' in j:
        return j['nivel']

def jogador_pontos(j):
    """
    Argumentos:
        jogador: dicionário
    Devolve:
        devolve o valor da chave "pontos" do dicionario jogador
    """
    return j['pontos']

def jogador_letras(j):
    """
    Argumentos:
        jogador: dicionário
    Devolve:
        uma string das letras do jogador
    """
    letras_ordenadas = sorted(j['letras'], key=lambda letra: ORDEM_LETRAS[letra])
    return ''.join(letras_ordenadas)
    
"""
Modificadores

- recebe_letra
    recebe um jogador e uma letra e devolve o jogador
    com a letra adicionada ao seu conjunto de letras
- usa_letra
    recebe um jogador e uma letra e devolve o 
    com a letra removida do seu conjunto de letras
- soma_pontos
    recebe um jogador e um número de pontos e devolve o jogador
    com o número de pontos adicionado ao seu total de pontos
"""

def recebe_letra(j,l):
    j['letras'].append(l)
    return j

def usa_letra(j,l):
    if l in j['letras']:
        j['letras'].remove(l)
    return j

def soma_pontos(j,p):
    j['pontos']=j['pontos']+p
    return j


def eh_jogador(arg):
    """
    Verifica se o argumento corresponde a um jogador válido

    Argumentos:
        arg: qualquer tipo de valor

    Devolve:
        True se o argumento for um dicionário que representa um jogador,
        ou False caso contrário.
    """
    if not (isinstance(arg, dict) and len(arg)==3):
        return False
    if not ('pontos' in arg and 'letras' in arg):
        return False
    if not (isinstance(arg['pontos'], int) and isinstance(arg['letras'], list)):
        return False
    else:
        return True

def eh_humano(arg):
    """
    Verifica se o argumento corresponde a um jogador humano.

    Argumentos:
        arg: qualquer tipo de valor

    Devolve:
        True se o argumento for um dicionário que representa um jogador humano,
        ou False caso contrário.
    """
    if not eh_jogador(arg):
        return False
    return 'nome' in arg and isinstance(arg['nome'], str) and len(arg['nome'])>0

def eh_agente(arg):
    """
    Verifica se o argumento corresponde a um jogador agente (computador).

    Argumentos:
        arg: qualquer tipo de valor

    Devolve:
        True se o argumento for um dicionário que representa um agente
        ou False caso contrário.
    """
    if not eh_jogador(arg):
        return False
    return 'nivel' in arg and arg['nivel'] in ["FACIL", "MEDIO", "DIFICIL"]



def jogadores_iguais(j1,j2):
    """
    Verifica se dois jogadores são iguais.

    Argumentos:
        j1: dicionário que representa o primeiro jogador
        j2: dicionário que representa o segundo jogador

    Devolve:
        True se os dois jogadores forem válidos e tiverem:
            - o mesmo tipo de jogador (ambos humanos ou ambos agentes)
            - a mesma identidade (nome ou nível)
            - o mesmo número de pontos
            - as mesmas letras
        False caso contrário
    """
    if not (eh_jogador(j1) and eh_jogador(j2)):
        return False

    if eh_humano(j1) != eh_humano(j2):
        return False

    if jogador_identidade(j1) != jogador_identidade(j2):
        return False

    if jogador_pontos(j1) != jogador_pontos(j2):
        return False

    if jogador_letras(j1) != jogador_letras(j2):
        return False

    return True

def jogador_para_str(t):
    """
    Converte um jogador (humano ou agente) para uma representação em string

    Argumentos:
        t: dicionário que representa o jogador

    Devolve:
        Uma string no formato:
            - Para humano: "Nome (pontos): LETRAS"
            - Para agente: "BOT(nivel) (pontos): LETRAS"
    """
    pontos = jogador_pontos(t)
    letras=jogador_letras(t)
    letras_str = ' '.join(letras) if letras else ""

    if eh_humano(t):
        return f"{jogador_identidade(t)} ({pontos:3d}): {letras_str}".rstrip() # rstrip remove espaços do fim
    else:
        return f"BOT({jogador_identidade(t)}) ({pontos:3d}): {letras_str}".rstrip()
        


def distribui_letras(jog, saco, num):
    """
    Função de alto nível

    Retira um máximo de num letras do final da lista saco e acrescenta ao jogador
    Modifica destrutivamente o jogador e o saco

    Args:
        jog (jogador): Jogador a receber as letras
        saco (list): Lista de letras (modificada destrutivamente)
        num (int): Número máximo de letras a distribuir

    Returns:
        jogador: Jogador com as novas letras adicionadas
    """
    if num <=0:
        return jog

    if num < len(saco):
        num_retirar=num
    else: 
        num_retirar=len(saco)

    if num_retirar==0:
        return jog
    
    letras_retiradas=saco[-num_retirar:]

    del saco[-num_retirar:]

    for letra in letras_retiradas:
        recebe_letra(jog,letra)

    return jog


#TAD Vocabulário
# O TAD vocabulario é usado para representar o conjunto de palavras que podem ser
# utilizadas durante o jogo. Adicionalmente, o TAD vocabulario regista a pontuação das
# palavras utilizando a pontuação das letras.
# As operações básicas associadas a este TAD são:
LETRAS_VALIDAS_STR = ''.join(LETRAS_ABECEDARIO)+'ÁÀÂÃÉÊÍÓÔÕÚ'

def cria_vocabulario(v):
    """
    Cria a estrutura de dados que representa um vocabulário válido

    Argumentos:
        v: tuplo de strings onde cada string representa uma palavra válida

    Devolve:
        Um dicionário com duas chaves:
            - 'palavras': o tuplo original de palavras
            - 'estrutura': um dicionário que organiza as palavras por:
                - primeira letra
                - comprimento da palavra
              Exemplo:
               {'palavras': ('BATATA', 'FOFINHA', 'HEHHE'), 
               'estrutura': {'B': {6: ['BATATA']}, 'F': {7: ['FOFINHA']}, 'H': {5: ['HEHHE']}}}

    """
    if not isinstance(v, tuple) or len(v) == 0:
        raise ValueError("cria_vocabulario: argumento inválido")
    
    palavras_vistas = set()
    estrutura = {}

    for palavra in v:
        if not isinstance(palavra, str):
            raise ValueError("cria_vocabulario: argumento inválido")
        
        if len(palavra)<2 or len(palavra)>15:
            raise ValueError("cria_vocabulario: argumento inválido")
        
        if not palavra.isupper() or not all(c in LETRAS_VALIDAS_STR for c in palavra):
            raise ValueError("cria_vocabulario: argumento inválido")
            
        if palavra in palavras_vistas:
            raise ValueError("cria_vocabulario: argumento inválido")
            
        palavras_vistas.add(palavra)
        
        primeira_letra=palavra[0]
        comprimento=len(palavra)

        # Se a primeira letra ainda não existir na estrutura, cria um dicionário vazio para a guardar
        if primeira_letra not in estrutura:
            estrutura[primeira_letra] = {}

        # Se o comprimento ainda não existir para essa primeira letra, cria uma lista vazia
        if comprimento not in estrutura[primeira_letra]:
            estrutura[primeira_letra][comprimento] = []

        estrutura[primeira_letra][comprimento].append(palavra)
    
    vocabulario={'palavras':v , 'estrutura':estrutura}
    
    return vocabulario


def obtem_pontos(vocabulario, palavra):
    """
    Calcula a pontuação total de uma palavra com base na pontuação atribuída a cada letra

    Argumentos:
        vocabulario (dict): Um dicionário que contém as palavras válidas no jogo
        palavra (str): A palavra cuja pontuação será calculada

    Devolve:
        int: A pontuação total da palavra. Se a palavra não estiver no vocabulário ou contiver caracteres inválidos,
        devolve 0.
    """
    pontos=0
    if palavra not in vocabulario['palavras']:
        return 0
        
    pontos_letras = {
        'A': 1, 'B': 3, 'C': 2, 'Ç': 3, 'D': 2, 'E': 1, 'F': 4, 'G': 4,
        'H': 4, 'I': 1, 'J': 5, 'L': 2, 'M': 1, 'N': 3, 'O': 1, 'P': 2,
        'Q': 6, 'R': 1, 'S': 1, 'T': 1, 'U': 1, 'V': 4, 'X': 8, 'Z': 8
    }
        
    for letra in palavra:
        if letra in pontos_letras:
            pontos=pontos+pontos_letras[letra]
        else:
            return 0
    return pontos


LET_2_INDEX = dict(zip(LETRAS_ABECEDARIO, range(len(LETRAS_ABECEDARIO))))

def obtem_palavras(vocabulario,comp,letra):
    """
    Devolve todas as palavras do vocabulário que começam por uma determinada letra e têm um comprimento específico,
    juntamente com a respetiva pontuação, ordenadas por ordem decrescente de pontos

    Argumentos:
        vocabulario: dicionário criado por cria_vocabulario que contém:
            - 'palavras': tuplo com todas as palavras válidas
            - 'estrutura': dicionário indexado pela primeira letra e comprimento das palavras
        comp: inteiro correspondente ao comprimento das palavras a obter
        letra: caracter correspondente à primeira letra das palavras

    Devolve:
        Um tuplo de pares (palavra, pontos):
            - palavra: string com a palavra do vocabulário
            - pontos: valor inteiro correspondente à pontuação da palavra obtida atraves da obtem_pontos()
        O tuplo é ordenado:
            1. por pontuação decrescente
            2. se empatar ordena alfabeticamente pela ordem das letras (usando LET_2_INDEX)
    """
    if (letra not in vocabulario['estrutura'] or
        comp not in vocabulario['estrutura'][letra]):
        return ()

    lista_palavras=vocabulario['estrutura'][letra][comp]

    pares=[]

    for palavra in lista_palavras:
        pontos=obtem_pontos(vocabulario, palavra)
        pares.append((palavra, pontos))

    pares_ordenados = sorted(pares, key=lambda par: (-par[1],  # Pontos decrescente
        [LET_2_INDEX.get(letra, 99) for letra in par[0]]))
    return tuple(pares_ordenados)


def testa_palavra_padrao(vocabulario,palavra,padrao,letras):
    """
    Verifica se uma palavra é compatível com um padrão e com as letras disponíveis

    Argumentos:
        vocabulario: dicionário com as palavras válidas e respetivos pontos
        palavra: string
        padrao: string com pontos (.) e letras já fixas no tabuleiro
        letras: string ou lista com as letras do jogador

    Devolve:
        True se a palavra respeitar o padrão e puder ser formada com as letras dadas,
        False caso contrário.
    """
    if len(palavra) != len(padrao):
        return False

    if obtem_pontos(vocabulario, palavra) == 0:
        return False

    letras_restantes = list(letras)

    for i in range(len(palavra)):
        caracter_padrao = padrao[i]
        caracter_palavra = palavra[i]

        if caracter_padrao != '.':
            if caracter_padrao != caracter_palavra:
                return False

        else:
            if caracter_palavra not in letras_restantes:
                return False
            # Se a letra estiver no conjutno das letras restantes entao ela é removida para que não seja usada mais de uma vez
            letras_restantes.remove(caracter_palavra)
    return True


def ficheiro_para_vocabulario(nome_fich):
    """
    Lê um fichiero nome_fich e cria o vocabulário com as palavras válidas

    Argumentos:
        nome_fich: string com o nome do ficheiro que contém uma palavra por linha

    Devolve:
        Um dicionário (vocabulário) criado por cria_vocabulario(), que contem apenas
        palavras válidas (entre 2 e 15 letras maiúsculas e sem caracteres inválidos)
    """
    palavras_validas=[]
    palavras_set = set() # usar um set é melhor em termos de otimização

    with open(nome_fich, 'r', encoding='utf-8') as file:
        for line in file:
            palavra = line.strip().upper()

            if not palavra:
                continue

            if len(palavra)<2 or len(palavra)>15:
                continue

            if not palavra.isupper():
                continue

            if not all(c in LETRAS_VALIDAS_STR for c in palavra):
                continue
            
            if palavra not in palavras_set:
                palavras_set.add(palavra)
                palavras_validas.append(palavra)
        
    return cria_vocabulario(tuple(palavras_validas))
    
def vocabulario_para_str(vocabulario):
    """
    Converte o vocabulário num único texto com todas as palavras válidas,
    ordenadas por comprimento (2–15) e por ordem alfabética

    Argumentos:
        vocabulario: dicionário criado por cria_vocabulario()

    Devolve:
        Uma string com todas as palavras separadas por quebras de linha
    """
    lista_ordenada=[]

    for comprimento in range(2,16):
        for letra in LETRAS_ABECEDARIO:
            pares = obtem_palavras(vocabulario,comprimento, letra)

            for par in pares:
                palavra=par[0]
                lista_ordenada.append(palavra)

    return "\n".join(lista_ordenada)

def procura_palavra_padrao(vocabulario,padrao,letras, min_pontos):
    """
    Função de alto nível
    Procura no vocabulário a melhor palavra que se ajusta a um dado padrão

    Argumentos:
        vocabulario: dicionário criado por cria_vocabulario()
        padrao: string com pontos (.) e letras fixas que representam o padrão a preencher
        letras: string ou lista com as letras disponíveis do jogador
        min_pontos: valor mínimo de pontuação que a palavra deve ter

    Devolve:
        Um par (palavra, pontos) com a melhor palavra encontrada e a sua pontuação.
        Caso não exista nenhuma palavra viável, devolve ('', 0).
    """
    if padrao[0]!='.':

        primeira_letra=padrao[0]   
        pares_palavras_pontos=obtem_palavras(vocabulario, len(padrao), primeira_letra)
        # como o obtem palavras ja ordenada por ordem decrescente de pontos e ordem
        # lexicografica o primeiro par que encontrarmos que tenha o minimo de pontos
        # vai ser o melhor par
        for palavra, pontos in pares_palavras_pontos:
            if pontos < min_pontos:
                break
            if testa_palavra_padrao(vocabulario, palavra, padrao, letras):
                return (palavra, pontos)
            
        return ('',0)

    else:
        melhor_palavra=""
        melhor_pontuacao=0
        letras_unicas = sorted(set(letras))

        for letra in letras_unicas: # letra inicial da palavra é cada uma das 
                                     # letras disponiveis no conjunto de letras, por ordem lexicográfica
            pares_palavras_pontos=obtem_palavras(vocabulario, len(padrao), letra)

            for palavra, pontos in pares_palavras_pontos:
                if pontos < melhor_pontuacao:
                    break
                if pontos < min_pontos:
                    break

                if testa_palavra_padrao(vocabulario, palavra, padrao, letras):
                    if  pontos > melhor_pontuacao  or (pontos==melhor_pontuacao and palavra<melhor_palavra):
                        melhor_pontuacao=pontos
                        melhor_palavra=palavra

        if melhor_palavra=="":
            return ('', 0)

        return (melhor_palavra, melhor_pontuacao)


# TAD Tabuleiro
# O TAD tabuleiro é usado para representar um tabuleiro do jogo Scrabble e as letras nele colocadas.
# As operações básicas associadas a este TAD são:

def cria_tabuleiro():
    """
    Construtor
    Cria um tabuleiro vazio 15x15.
  
    Devolve:
        Lista com 15 listas, cada uma com 15 elementos '.' 
    """
    tabuleiro = []
    # Cria uma lista com 15 listas, cada uma com 15 elementos '.'
    for i in range(TAMANHO_TABULEIRO):
        linha = [CASA_LIVRE] * TAMANHO_TABULEIRO
        tabuleiro.append(linha)
    return tabuleiro


def obtem_letra(t,c):
    """
    Obtém o valor contido numa casa do tabuleiro.

    Argumentos:
        tabuleiro: tabuleiro do jogo (lista de listas)
        casa: coordenada (tuplo) da casa a consultar

    Devolve:
        Caracter que está nessa casa (letra ou '.')
    """
    linha=obtem_lin(c)
    coluna=obtem_col(c)
    # Agora para aceder a essa casa no tabuleiro temos que a converter, ou seja: subtrair 1 a cada
    # coordenada porque o tabuleiro começa em 0 e nao em 1
    return t[linha - 1][coluna - 1]


def insere_letra(t,c,l):
    """
    Insere uma letra num tabuleiro.
  
    Argumentos:
        tabuleiro: tabuleiro do jogo (lista de listas)
        casa: coordenada (tuplo) da casa a consultar
        letra: letra a inserir
    Devolve:
        tabuleiro com a letra inserida
    """
    linha=obtem_lin(c)
    coluna=obtem_col(c)
    t[linha - 1][coluna - 1] = l

    return t


def eh_tabuleiro(arg):
    """
    Verifica se o argumento corresponde a um tabuleiro válido.

    Argumentos:
        arg (any): Valor a verificar.

    Devolve:
        bool: True se for um tabuleiro válido, False caso contrário.
    """
    if not (isinstance(arg, list) and len(arg)==TAMANHO_TABULEIRO):
        return False
    
    for linha in arg:
        if not (isinstance(linha, list) and len(linha)==TAMANHO_TABULEIRO):
            return False
        
        for celula in linha:
            if not (celula == CASA_LIVRE or 
                   (isinstance(celula, str) and len(celula) == 1 and 
                    celula.isupper() and celula in LETRAS_ABECEDARIO)):
                return False
    return True

def eh_tabuleiro_vazio(arg):
    """
    Verifica se o argumento é um tabuleiro vazio.

    Argumentos: arg (any): Valor a verificar

    Devolve:bool: True se for um tabuleiro válido e todas as casas estiverem livres 
                    (CASA_LIVRE); False caso contrário.
    """
    if not eh_tabuleiro(arg):
        return False
    else:
        for linha in arg:
            for celula in linha:
                if celula != CASA_LIVRE:
                    return False
        return True
    

def tabuleiros_iguais(t1,t2):
    """
    Verifica se dois tabuleiros são iguais.

    Argumentos:
        t1 (list): Primeiro tabuleiro.
        t2 (list): Segundo tabuleiro.

    Devolve: bool: True se ambos forem tabuleiros válidos e todas as posições 
             tiverem o mesmo conteúdo; False caso contrário.
    """
    if not (eh_tabuleiro(t1) and eh_tabuleiro(t2)):
        return False
    else:
        for linha in range(TAMANHO_TABULEIRO):
            for coluna in range(TAMANHO_TABULEIRO):
                if t1[linha][coluna]!=t2[linha][coluna]:
                    return False
        return True
    
def tabuleiro_para_str(t):
    """
    Converte o tabuleiro para uma string

    Argumentos: tabuleiro do jogo

    Devolve: tabuleiro em string para o visualizarmos
    """
    resultado = ""
    resultado +="                       1 1 1 1 1 1\n"
    resultado +="     1 2 3 4 5 6 7 8 9 0 1 2 3 4 5\n"
    resultado +="   +-------------------------------+\n"

    for linha_num in range(1, 16):  # 1 a 15 linhas
        resultado += f"{linha_num:2d} |"

        for coluna_num in range(1, 16):  # 1 a 15 colunas
            valor = obtem_letra(t, (linha_num, coluna_num))
            resultado += f" {valor}"

        resultado += " |\n"

    resultado +="   +-------------------------------+"

    return resultado

def obtem_padrao(t, i, f):
    """
    Função alto nível

    Obtém o padrão (sequência de letras e casas livres) entre duas casas do tabuleiro

    Argumentos:
        t (lista): tabuleiro
        i (tuplo): casa inicial
        f (tuplo): casa final

    Devolve:
        str: Cadeia de caracteres correspondente ao conteúdo do tabuleiro
        entre as casas i e f (horizontal ou vertical)
    """
    linhai = obtem_lin(i)
    colunai = obtem_col(i)

    linhaf = obtem_lin(f)
    colunaf = obtem_col(f)

    if linhai!=linhaf and colunai!=colunaf: # nao podem ser incrementados na horizontal nem vertical
        return ""
    
    padrao=""

    if linhai==linhaf: # significa que a coluna é que vai aumentar ou seja horizontal
        inicio_col=min(colunai,colunaf)
        fim_col=max(colunai,colunaf)

        for col in range(inicio_col, fim_col+1):
            casa=cria_casa(linhai, col)
            padrao=padrao+obtem_letra(t, casa)

    else:  # a linha é que vai aumentar ou seja vertical
        inicio_lin=min(linhai,linhaf)
        fim_lin=max(linhai,linhaf)

        for lin in range(inicio_lin, fim_lin+1):
            casa=cria_casa(lin, colunai)
            padrao=padrao+obtem_letra(t, casa)

    return padrao


def insere_palavra(t,c,d,p):
    """
    Função alto nível

    Insere uma palavra no tabuleiro a partir de uma casa e direção

    Argumentos:
        t (lista): tabuleiro
        c (tuplo): Casa inicial
        d (str): Direção ('H' para horizontal, 'V' para vertical)
        p (str): Palavra a inserir

    Devolve:
        list: Novo tabuleiro com a palavra inserida.
    """
    tabuleiro_atual= t
    
    for i in range(len(p)):
        letra=p[i]
        casa_atual=incrementa_casa(c, d, i)
        tabuleiro_atual=insere_letra(tabuleiro_atual, casa_atual, letra)
    return tabuleiro_atual


def eh_subpadrao_viavel(padrao, subpadrao, i, f, l):
    """
    Função auxiliar

    Verifica se um subpadrão é viável segundo as regras do jogo

    Argumentos:
        padrao (str): padrão original do tabuleiro
        subpadrao (str): subpadrão a verificar
        i (int): inidice inicial do padrao original
        f (int): índice final do padrao original
        l (int): número máximo de casas livres permitidas

    Devolve:
        bool: True se o subpadrão for viável; False caso contrário.
    """
    num_espacos = subpadrao.count('.')

    if num_espacos>l:
        return False
    
    if num_espacos == len(subpadrao):
        return False
    
    if num_espacos==0:
        return False
    
    if subpadrao.count(".") > l:
        return False
    
    if i > 0 and padrao[i-1]!=".":
            return False
        
    if f < len(padrao) and padrao[f]!=".":
            return False   

    return True    
        

def obtem_subpadroes(t, i, f, l):
    """
    Função alto nível
    Gera todos os subpadrões com no máximo l espaços livres

    Argumentos:
        t: tabuleiro
        i: casa inicial
        f: casa final
        l (int): máximo de espaços livres permitidos

    Devolve:
        tuplos de tamanhos iguais
        1º tuplo: Contém todos os subpadrões viáveis ordenados gerados a partir do padrão original
                    contido no tabuleiro t entre as casas i e f 
        2º tuplo: O segundo tuplo contém a casa onde
                    começa cada um dos o subpadrões correspondentes do primeiro tuplo 
    """
    padrao=obtem_padrao(t, i, f)

    subpadroes_viaveis=[]
    casa_inicio=[]

    d = 'H' if obtem_lin(i) == obtem_lin(f) else 'V'
    
    for inicio in range(len(padrao)):
        for fim in range(len(padrao),inicio, -1):
            subpadrao=padrao[inicio:fim]

            if eh_subpadrao_viavel(padrao, subpadrao, inicio, fim, l):
                subpadroes_viaveis.append(subpadrao)
                casa_inicio.append(incrementa_casa(i, d, inicio))

    return tuple(subpadroes_viaveis), tuple(casa_inicio)

def gera_todos_padroes(t,l):
    """
    Função alto nível

    Argumentos:
            t : tabuleiro
            l (int):  máximo l espaços livres

    Devolve: devolve três tuplos de igual tamanho
            1º: O primeiro contém todos os sub-padrões viaveis do tabuleiro que contenham no máximo l espaços livres
            2º: Casas de início
            3º: Direção (’V’ ou ’H’) do sub-padrão correspondente do primeiro tuplo
    """
    todos_subpadroes=[]
    todas_casa_inicio=[]
    todas_direcoes=[]

    for lin in range(1,TAMANHO_TABULEIRO+1): # incrementa as linhas para obter primeira e ultima casa de cada uma delas
        casa_inicio=cria_casa(lin, 1)
        casa_fim=cria_casa(lin, TAMANHO_TABULEIRO)

        # obter subpadroes dessa linha
        subpadroes, casas=obtem_subpadroes(t, casa_inicio, casa_fim, l)

        for i in range(len(subpadroes)):
            todos_subpadroes.append(subpadroes[i])
            todas_casa_inicio.append(casas[i])
            todas_direcoes.append('H')

    for col in range(1, TAMANHO_TABULEIRO+1):  # incrementa as colunas para obter primeira e ultima casa de cada uma delas
        casa_inicio=cria_casa(1, col)
        casa_fim=cria_casa(TAMANHO_TABULEIRO, col)

        subpadroes, casas=obtem_subpadroes(t, casa_inicio, casa_fim, l)

        for i in range(len(subpadroes)):
            todos_subpadroes.append(subpadroes[i])
            todas_casa_inicio.append(casas[i])
            todas_direcoes.append('V')
    
    return tuple(todos_subpadroes), tuple(todas_casa_inicio), tuple(todas_direcoes)


def gera_numero_aleatorio(estado):
    """
    Algoritmo que gera número pseudoaleatório.

    Argumentos:
        estado: inteiro que representa o estado inicial do gerador de
                números aleatórios

    Devolve:
        Um número pseudoaleatório
    """
    estado ^= estado << 13 & 0xFFFFFFFF
    estado ^= estado >> 17 & 0xFFFFFFFF
    estado ^= estado << 5 & 0xFFFFFFFF
    return estado


def permuta_letras(letras, estado):
    """
    Permuta uma lista de letras através do algoritmo de Fisher-Yates.

    Argumentos:
        letras: lista de letras a ser permutada
        estado: inteiro positivo que representa o estado inicial do gerador

    Devolve:
        Lista de letras permutada
    """
    estado_atual = estado
    for i in range(len(letras) - 1, 0, -1):
        j = gera_numero_aleatorio(estado_atual)
        estado_atual = j
        j = j % (i + 1)
        letras[i], letras[j] = letras[j], letras[i]

def conjunto_para_lista_ordenada(conj_letras):
    """
    Converte conjunto para lista ordenada

    Argumentos:
        conj_letras: conjunto (dicionário) de letras
    Devolve:
        Lista ordenada com todas as letras do conjunto
    """
    lista_letras = []

    for letra in LETRAS_ABECEDARIO:
        if letra in conj_letras:
            lista_letras.extend([letra] * conj_letras[letra])  # conj_letras[letra] letra é a key do dicionario 
                                                               # que devolve o numero de vezes que a letra aparece no conjunto    
    return lista_letras


def baralha_conjunto(conj, estado):
    """
    Baralha um conjunto de letras e devolve uma lista baralhada.

    Argumentos:
        conj_letras: conjunto (dicionário) de letras
        estado: inteiro positivo que representa o estado do gerador de números pseudoaleatórios

    Devolve:
        Lista baralhada com todas as letras do conjunto
    """
    lista_ordenada = conjunto_para_lista_ordenada(conj)
    lista_baralhada=lista_ordenada.copy()
    permuta_letras(lista_baralhada, estado)
    return lista_baralhada


def baralha_saco(seed):
    """
    Baralha (com base na seed) as letras todas do saco de scrabble

    Devolve: lista de letras baralhadas
    """
    conjunto_de_ocorrencias_saco = {
                                    "A": 14, "B": 3, "C": 4, "Ç": 2, "D": 5, "E": 11,
                                    "F": 2, "G": 2, "H": 2, "I": 10, "J": 2,"L": 5,
                                    "M": 6, "N": 4, "O": 10, "P": 4, "Q": 1,"R": 6, 
                                    "S": 8, "T": 5, "U": 7, "V": 2, "X": 1, "Z": 1
                                    }
    return baralha_conjunto(conjunto_de_ocorrencias_saco, seed)


def joga_palavra(tab, palavra, casa, direcao,conj_letras,primeira, vocabulario):
    """
    Serve para colocar palavras no tabuleiro de acordo com as regras

    Argumentos:
            tab: tabuleiro do jogo
            palavra: palavra que se prentende inserir
            casa: coordenada inicial para a primeira letra da palavra
            direcao: 'H' ou 'V'
            conj_letras: conjuto de letras do jogador
            primeira: se for a primeira jogada é True
    Devolve: 
            tuplo com as letras utilizadas se a jogada for válida ou () se não for
    """
    linha=obtem_lin(casa)
    coluna=obtem_col(casa)
    tam_palavra = len(palavra)
    if tam_palavra < 2:
            return ()
    
    if palavra not in vocabulario['palavras']:
        return ()
    if direcao == "V" and linha + tam_palavra - 1 > TAMANHO_TABULEIRO:
        return ()
    elif direcao == "H" and coluna + tam_palavra - 1 > TAMANHO_TABULEIRO:
        return ()
 
    if direcao == "H":
        if coluna > 1:
            casa_antes = cria_casa(linha, coluna - 1)
            if obtem_letra(tab, casa_antes) != CASA_LIVRE:
                return ()
        
        if coluna + tam_palavra <= TAMANHO_TABULEIRO:
            casa_depois = cria_casa(linha, coluna + tam_palavra)
            if obtem_letra(tab, casa_depois) != CASA_LIVRE:
                return ()
    else:
        if linha > 1:
            casa_antes = cria_casa(linha - 1, coluna)
            if obtem_letra(tab, casa_antes) != CASA_LIVRE:
                return ()
        
        if linha + tam_palavra <= TAMANHO_TABULEIRO:
            casa_depois = cria_casa(linha + tam_palavra, coluna)
            if obtem_letra(tab, casa_depois) != CASA_LIVRE:
                return ()

    if primeira:
        passa_pelo_centro = False
        
        if direcao == "H":
            if coluna <= CASA_CENTRAL <= coluna + tam_palavra - 1 and linha == CASA_CENTRAL: # tira se 1 porque a primeira casa ja está incluida
                passa_pelo_centro = True
        else:  # "V"
            if linha <= CASA_CENTRAL <= linha + tam_palavra - 1 and coluna == CASA_CENTRAL:
                passa_pelo_centro = True
        
        if not passa_pelo_centro:
            return ()
        
    else:
        toca_numa_palavra = False
        
        for i in range(tam_palavra):
            casa_atual = incrementa_casa(casa, direcao, i)
            
            # Se a casa já tem uma letra, está a tocar numa palavra
            if obtem_letra(tab, casa_atual) != CASA_LIVRE:
                toca_numa_palavra = True
                break
        
        if not toca_numa_palavra:
            return ()

    conj_letras_provisorio = list(conj_letras)
    letras_utilizadas = []

    for i in range(tam_palavra):
        letra = palavra[i]
        casa_atual = incrementa_casa(casa, direcao, i)
        letra_tab = obtem_letra(tab, casa_atual)

        if letra_tab == CASA_LIVRE:
            if letra in conj_letras_provisorio:
                letras_utilizadas.append(letra)
                conj_letras_provisorio.remove(letra)
            else:
                return ()
        elif letra_tab != letra:
            return ()

    insere_palavra(tab, casa, direcao, palavra)

    return tuple(sorted(letras_utilizadas))

def jogada_humano(tab, jog, vocab, pilha):
        """
        Processa a jogada de um jogador humano

        Argumentos:
            tab (list): Tabuleiro atual.
            jog (dict): Jogador humano.
            vocab (dict): Vocabulário de palavras válidas
            pilha (list): Letras restantes para distribuição

        Devolve:
            bool: True se o jogador fizer uma jogada ou troca de letras,
                False se optar por passar.
        """
        while True:   
            print(f"Jogada {jogador_identidade(jog)}: ", end="") # O end="" serve para o input ficar na mesma linha do print
            jogada = input().strip()

            if not jogada:
                continue

            partes = jogada.strip().split()
            comando = partes[0].upper()

            primeira = all(
                obtem_letra(tab, cria_casa(l, c)) == CASA_LIVRE
                for l in range(1, TAMANHO_TABULEIRO + 1)
                for c in range(1, TAMANHO_TABULEIRO + 1)
            )

            if comando == "P":
                return False

            elif comando == "T": # aqui nao se escolhe a troca que se vai fazer, escolhe-se a 
                                             # letra para trocar e a que vem em troca é aleatoria
                if len(partes) < 2:
                    continue  # Volta a pedir input se não houver letras para trocar

                letras_para_trocar = [l.upper() for l in partes[1:]]
                letras_jogador = list(jogador_letras(jog))

                if any(l not in letras_jogador for l in letras_para_trocar):
                    continue
                if len(pilha) < len(letras_para_trocar):
                    continue

                for l in letras_para_trocar:
                    usa_letra(jog, l)
                distribui_letras(jog, pilha, len(letras_para_trocar))
                return True
                
            elif comando == "J":
                if len(partes) < 5:
                    continue

                try:
                    linha = int(partes[1])
                    coluna = int(partes[2])
                except ValueError:
                    continue

                direcao=partes[3].upper()
                palavra=partes[4].upper()

                if direcao not in ("H", "V"):
                    continue
                if not (1 <= linha <= TAMANHO_TABULEIRO and 1 <= coluna <= TAMANHO_TABULEIRO):
                    continue

                casa=cria_casa(linha, coluna)
                
                letras_utilizadas = joga_palavra(tab, palavra, casa, direcao, jogador_letras(jog), primeira, vocab)

                if letras_utilizadas == ():
                    continue  # Palavra inválida

                for l in letras_utilizadas:
                    usa_letra(jog, l)
                soma_pontos(jog, obtem_pontos(vocab, palavra))
                distribui_letras(jog, pilha, len(letras_utilizadas))
                return True

            else:
                continue
                
def jogada_agente(tab, jog, vocab, pilha):
    """
    Processa a jogada de um agente (BOT) a partir do seu nível de dificuldade

    Argumentos:
        tab (list): Tabuleiro atual
        jog (dict): Jogador agente
        vocab (dict): Vocabulário de palavras válidas
        pilha (list): Letras restantes para distribuição

    Devolve:
        bool: True se o agente fizer uma jogada ou troca de letras,
              False se optar por passar.
    """

    # passar jogada
    primeira=True
    for i in range(1, TAMANHO_TABULEIRO+1):
        for j in range(1, TAMANHO_TABULEIRO+1):
            casa_atual=cria_casa(i,j)
            if obtem_letra(tab,casa_atual)!=CASA_LIVRE:
                primeira=False
                break
        if not primeira:
            break

    if primeira:
        print(f"Jogada {jogador_identidade(jog)}: P")
        return False

    letras_jogador=jogador_letras(jog)
    num_letras= len(jogador_letras(jog))
    letras_str="".join(jogador_letras(jog)) # metodo que transforma lista em string

    padroes, casas, direcoes = gera_todos_padroes(tab,num_letras)
    nivel=jogador_identidade(jog)

    if nivel=="FACIL":
        N=100
    elif nivel=="MEDIO":
        N=50
    elif nivel=="DIFICIL":
        N=10

    padroes_selecionados=padroes[::N]
    casas_selecionadas=casas[::N]
    direcoes_selecionadas=direcoes[::N]

    melhor_palavra=""
    melhor_pontuacao=0
    melhor_casa=()
    melhor_direcao=""
    # aqui vamos procurar nos padroes selecionados a melhor palavra e é util a posicao i
    # para sabermos a casa e direcao correspondente à posicao do padrao selecionado
    for i in range(len(padroes_selecionados)):
        # como a funcao procura_palavra_padrao recebe vocab, str, str, int num_letras precisa de
        # ser convertido para str
        palavra_atual, pontuacao_atual = procura_palavra_padrao(vocab, padroes_selecionados[i], letras_str, 0)

        if pontuacao_atual > melhor_pontuacao:
            melhor_pontuacao=pontuacao_atual
            melhor_palavra=palavra_atual
            melhor_casa=casas_selecionadas[i]
            melhor_direcao=direcoes_selecionadas[i]
    
    if melhor_palavra=="":
        if len(pilha)>=7:
            letras_para_trocar=[]

            apresentar_letras=" "
            # o jogador tera sempre as letras que quer trocar porque sao trocadas todas as letras que ele tem
            for letra in letras_jogador:
                letras_para_trocar.append(letra)
                usa_letra(jog, letra)

            distribui_letras(jog, pilha, num_letras)

            print(f"Jogada {jogador_identidade(jog)}: T {' '.join(sorted((letras_para_trocar)))}")
            return True
        
        else:
            print(f"Jogada {jogador_identidade(jog)}: P")
            return False
    else:
        letras_usadas=[]

        for i in range(len(melhor_palavra)):
            letra=melhor_palavra[i]
            casa_letra=incrementa_casa(melhor_casa, melhor_direcao, i)

            if obtem_letra(tab ,casa_letra)==CASA_LIVRE:
                letras_usadas.append(letra)
                usa_letra(jog, letra)

        
        insere_palavra(tab, melhor_casa, melhor_direcao, melhor_palavra)
        soma_pontos(jog, melhor_pontuacao)
        distribui_letras(jog, pilha, len(letras_usadas))


        print(f"Jogada {jogador_identidade(jog)}: J {obtem_lin(melhor_casa)} {obtem_col(melhor_casa)} {melhor_direcao} {melhor_palavra}")
        return True


def scrabble2(jogadores, nome_fich, seed):
    """
    Executa uma partida completa de Scrabble2 com os jogadores fornecidos

    Argumentos:
        jogadores (tuplo[str]): Lista de nomes ou identificadores de agentes
        nome_fich (str): Nome do ficheiro com o vocabulário
        seed (int): Semente para embaralhar a pilha de letras

    Devolve:
        tuplo[int]: Pontuação final de cada jogador, na ordem da lista
    """
    if not isinstance(jogadores, tuple) or len(jogadores)<2 or len(jogadores)>4:
        raise ValueError("scrabble2: argumentos inválidos")
    
    if not isinstance(nome_fich,str) or nome_fich=="":
        raise ValueError("scrabble2: argumentos inválidos")
    
    if not isinstance(seed, int) or seed<=0:
        raise ValueError("scrabble2: argumentos inválidos")
    
    for jogador in jogadores:
        if not (isinstance (jogador, str)) or jogador=="":
            raise ValueError("scrabble2: argumentos inválidos")

        arroba=jogador[0]
        nivel=jogador[1:] # remove o @ e fica com o resto da palavra
        if arroba=="@" and nivel not in ["FACIL", "MEDIO", "DIFICIL"]:
            raise ValueError("scrabble2: argumentos inválidos")


    print("Bem-vindo ao SCRABBLE2.")
    tab=cria_tabuleiro()
    vocab=ficheiro_para_vocabulario(nome_fich)
    pilha=baralha_saco(seed)
    
    lista_jogadores=[]    

    for nome_ou_nivel in jogadores:
        if nome_ou_nivel.startswith('@'):
            nivel=nome_ou_nivel[1:]
            jogador=cria_agente(nivel)
        else:
            jogador=cria_humano(nome_ou_nivel)
        
        distribui_letras(jogador,pilha, 7)
        lista_jogadores.append(jogador)

    print(tabuleiro_para_str(tab))

    for jog in lista_jogadores:
        print(jogador_para_str(jog))

    turno=0
    passar_vez=0


    while passar_vez<len(lista_jogadores):
        jogador_atual=lista_jogadores[turno]

        if eh_agente(jogador_atual):
            jogada_atual=jogada_agente(tab, jogador_atual, vocab, pilha)
        else:
            jogada_atual=jogada_humano(tab, jogador_atual, vocab, pilha)

        print(tabuleiro_para_str(tab))
        for jogador in lista_jogadores:
            print(jogador_para_str(jogador))

        if jogada_atual:
            passar_vez=0

            if len(jogador_letras(jogador_atual))==0 and len(pilha)==0:
                break
        else:  # Se a jogada não for True significa que foi selecionado Passar
            passar_vez=passar_vez+1

        turno=(turno+1)% len(lista_jogadores)

    pontuacao_final=[]

    for jogador in lista_jogadores:
        pontuacao_final.append(jogador_pontos(jogador))

    return tuple(pontuacao_final)

jog = ('Maria', '@MEDIO', '@DIFICIL', )


scrabble2(jog, 'vocab25k.txt', 32)
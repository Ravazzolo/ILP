import os  # importa módulo para montar caminhos de arquivos de forma segura
import random  # importa módulo para sortear as posições das minas
import pygame  # importa a biblioteca pygame
import json  # importa módulo para ler e salvar o ranking em JSON

pygame.init()  # inicializa todos os módulos do pygame
fim_jogo = False  # controla se o loop principal do programa deve encerrar
tamanho_tela = (1500, 900)  # define largura e altura da janela em pixels
tela = pygame.display.set_mode(tamanho_tela)  # cria a janela do jogo com o tamanho definido
pygame.display.set_caption("Mines")  # define o título exibido na barra superior da janela

# Configurações da matriz 5x5
LINHAS, COLUNAS = 5, 5  # define que o tabuleiro terá 5 linhas e 5 colunas
TAM_CELULA = 96  # define largura e altura de cada célula em pixels
ESPACO = 12  # define o espaçamento entre uma célula e outra
BASE_PONTOS = 100  # pontuação base usada no cálculo de risco por acerto

# Modos de jogo: nome exibido e quantidade de minas
MODOS = [  # lista com os 4 modos combinados e suas respectivas minas
    {"nome": "Casual", "minas": 5},  # modo casual com 5 minas
    {"nome": "Médio", "minas": 10},  # modo médio com 10 minas
    {"nome": "Insano", "minas": 15},  # modo insano com 15 minas
    {"nome": "Duvido!", "minas": 20},  # modo duvido! com 20 minas
]

# Centraliza a grade na tela de 1500x900 deixando espaço para score em cima e controles embaixo
LARGURA_GRADE = COLUNAS * TAM_CELULA + (COLUNAS - 1) * ESPACO  # calcula largura total da grade
ALTURA_GRADE = LINHAS * TAM_CELULA + (LINHAS - 1) * ESPACO  # calcula altura total da grade
INICIO_X = (tamanho_tela[0] - LARGURA_GRADE) // 2  # calcula coordenada X inicial para centralizar
INICIO_Y = ((tamanho_tela[1] - ALTURA_GRADE) // 2) + 8  # centraliza verticalmente com leve ajuste

# Cores (R, G, B)
COR_FUNDO = (18, 22, 31)  # cor padrão de fundo da tela
COR_FLASH_VERDE = (20, 95, 58)  # cor do fundo ao acertar uma célula segura
COR_FLASH_VERMELHO = (120, 28, 36)  # cor do fundo ao clicar em uma mina
COR_PAINEL = (29, 36, 51)  # cor de fundo de cartões, input e painéis
COR_CELULA = (43, 54, 74)  # cor padrão de uma célula fechada
COR_HOVER = (61, 77, 105)  # cor da célula quando o mouse passa por cima
COR_REVELADA = (28, 124, 84)  # cor da célula revelada sem mina
COR_NAO_ABERTA_SEGURA = (34, 66, 62)  # cor discreta para casas seguras não abertas ao encerrar
COR_BOMBA = (175, 42, 52)  # cor da célula revelada com mina
COR_BORDA = (78, 95, 126)  # cor da borda padrão
COR_DESTAQUE = (56, 189, 248)  # cor de destaque para seleção ativa
COR_BOTAO_VERDE = (34, 157, 89)  # cor verde do botão de parar e salvar pontuação
COR_BOTAO_VERDE_HOVER = (44, 184, 106)  # cor verde ao passar o mouse no botão de salvar
COR_BOTAO_REINICIAR = (59, 130, 246)  # cor azul do botão de reiniciar
COR_BOTAO_REINICIAR_HOVER = (82, 148, 255)  # cor azul ao passar o mouse no botão reiniciar
COR_TEXTO = (241, 245, 249)  # cor principal dos textos claros
COR_TEXTO_SUAVE = (148, 163, 184)  # cor secundária para legendas e instruções

# Fontes do jogo
fonte_titulo = pygame.font.SysFont("arial", 46, bold=True)  # fonte grande para títulos e score principal
fonte_subtitulo = pygame.font.SysFont("arial", 22)  # fonte média para subtítulos e informações
fonte_botao = pygame.font.SysFont("arial", 24, bold=True)  # fonte destacada para botões
fonte_pequena = pygame.font.SysFont("arial", 18)  # fonte menor para dicas e status

# Carregamento e redimensionamento das imagens da subpasta assets
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))  # pega o caminho da pasta onde este script está salvo
TAM_ICONE = (62, 62)  # define o tamanho dos ícones dentro da célula de 96x96

img_check_original = pygame.image.load(os.path.join(PASTA_BASE, "assets", "check.png")).convert_alpha()  # carrega check.png com transparência
img_bomb_original = pygame.image.load(os.path.join(PASTA_BASE, "assets", "bomb.png")).convert_alpha()  # carrega bomb.png com transparência

img_check = pygame.transform.smoothscale(img_check_original, TAM_ICONE)  # redimensiona a imagem de verificado suavemente
img_bomb = pygame.transform.smoothscale(img_bomb_original, TAM_ICONE)  # redimensiona a imagem da bomba suavemente


def matrizes():
    """Cria a matriz 5x5 com a posição (Rect) e o estado de cada célula."""
    matriz = []  # cria a lista principal que armazenará as linhas

    for linha in range(LINHAS):  # percorre os índices de linha de 0 até LINHAS - 1
        linha_atual = []  # cria uma nova lista para representar a linha atual

        for coluna in range(COLUNAS):  # percorre os índices de coluna de 0 até COLUNAS - 1
            x = INICIO_X + coluna * (TAM_CELULA + ESPACO)  # calcula posição X da célula na tela
            y = INICIO_Y + linha * (TAM_CELULA + ESPACO)  # calcula posição Y da célula na tela
            rect = pygame.Rect(x, y, TAM_CELULA, TAM_CELULA)  # cria o retângulo de posição e colisão da célula

            celula = {  # cria um dicionário com as propriedades da célula
                "linha": linha,  # guarda o índice da linha
                "coluna": coluna,  # guarda o índice da coluna
                "rect": rect,  # guarda o objeto pygame.Rect da célula
                "tem_mina": False,  # indica se há mina na célula (começa como False)
                "revelada": False,  # indica se a célula já foi revelada (começa como False)
            }
            linha_atual.append(celula)  # adiciona a célula na linha atual

        matriz.append(linha_atual)  # adiciona a linha completa dentro da matriz

    return matriz  # retorna a matriz 5x5 pronta


def sortear_minas(matriz, quantidade):
    """Sorteia posições únicas na matriz e marca 'tem_mina' como True."""
    posicoes = []  # lista auxiliar para guardar todas as coordenadas (linha, coluna)

    for linha in range(LINHAS):  # percorre todas as linhas da matriz
        for coluna in range(COLUNAS):  # percorre todas as colunas da matriz
            posicoes.append((linha, coluna))  # adiciona a coordenada atual na lista

    minas_sorteadas = random.sample(posicoes, quantidade)  # escolhe 'quantidade' de posições sem repetir

    for linha, coluna in minas_sorteadas:  # percorre cada coordenada sorteada como mina
        matriz[linha][coluna]["tem_mina"] = True  # marca a célula correspondente como tendo mina


def calcular_pontos_acerto(acertos_anteriores, num_minas):
    """Calcula os pontos do acerto atual com base na probabilidade restante do passo."""
    total_casas = LINHAS * COLUNAS  # total de casas do tabuleiro (25 no 5x5)
    casas_restantes = total_casas - acertos_anteriores  # casas ainda não abertas antes deste acerto
    seguras_restantes = casas_restantes - num_minas  # casas seguras restantes antes deste acerto

    if seguras_restantes <= 0:  # proteção para evitar divisão por zero se todas já tiverem sido abertas
        return BASE_PONTOS  # retorna valor base como fallback seguro

    fator_risco = casas_restantes / seguras_restantes  # quanto menor a chance de acertar, maior o fator
    return round(BASE_PONTOS * fator_risco)  # arredonda e devolve os pontos conquistados no clique


def preparar_nova_rodada(num_minas):
    """Gera uma nova matriz, sorteia as minas e zera os estados da rodada."""
    nova_matriz = matrizes()  # cria matriz limpa 5x5
    sortear_minas(nova_matriz, num_minas)  # sorteia a quantidade de minas do modo escolhido
    return nova_matriz, 0, 0, False, ""  # retorna matriz, pontos_rodada, acertos_rodada, encerrada e mensagem


# Bloco do ranking da turma salvo automaticamente em ranking.json na mesma pasta do jogo
ARQUIVO_RANKING = os.path.join(PASTA_BASE, "ranking.json")  # caminho do arquivo ranking.json


def carregar_ranking():
    """Carrega a lista de recordes do arquivo ranking.json, se existir."""
    if not os.path.exists(ARQUIVO_RANKING):  # se o arquivo ainda não existe na pasta
        return []  # retorna lista vazia
    try:  # tenta ler o arquivo JSON com segurança
        with open(ARQUIVO_RANKING, "r", encoding="utf-8") as arquivo:  # abre arquivo em modo leitura
            dados = json.load(arquivo)  # converte o conteúdo JSON para Python
            return dados if isinstance(dados, list) else []  # retorna apenas se for lista
    except (json.JSONDecodeError, OSError):  # se o arquivo estiver vazio ou com problema de leitura
        return []  # retorna lista vazia sem travar o jogo


def ordenar_ranking(ranking):
    """Ordena o ranking do maior para o menor score."""
    return sorted(ranking, key=lambda item: item.get("pontos", 0), reverse=True)  # ordena decrescente por pontos


def salvar_recorde_jogador(nome, pontos, modo_nome):
    """Atualiza o maior recorde do jogador no ranking.json e retorna a lista ordenada."""
    ranking = carregar_ranking()  # carrega os recordes salvos anteriormente
    nome_limpo = nome.strip() if nome.strip() else "Jogador 1"  # limpa espaços ou usa nome padrão

    if pontos <= 0:  # só grava se houver pontuação maior que zero
        return ordenar_ranking(ranking)  # retorna ranking atual sem alterar

    encontrado = False  # marca se o jogador já existe no ranking
    for registro in ranking:  # percorre registros já salvos
        if registro.get("nome", "").lower() == nome_limpo.lower():  # compara nomes ignorando maiúsculas/minúsculas
            encontrado = True  # indica que encontrou o jogador
            if pontos > registro.get("pontos", 0):  # só atualiza se a pontuação nova for maior que o recorde anterior
                registro["pontos"] = pontos  # atualiza maior pontuação
                registro["modo"] = modo_nome  # atualiza o modo em que o recorde foi feito
            break  # para o loop após achar o jogador

    if not encontrado:  # se o jogador ainda não estava no ranking
        ranking.append({  # adiciona um novo registro de recorde
            "nome": nome_limpo,  # nome do jogador
            "pontos": pontos,  # maior pontuação obtida
            "modo": modo_nome,  # modo do recorde
        })

    ranking_ordenado = ordenar_ranking(ranking)  # ordena do maior para o menor score
    with open(ARQUIVO_RANKING, "w", encoding="utf-8") as arquivo:  # abre (ou cria automaticamente) ranking.json
        json.dump(ranking_ordenado, arquivo, ensure_ascii=False, indent=4)  # grava os dados formatados no arquivo

    return ranking_ordenado  # devolve a lista ordenada


def desenhar_tela_ranking(tela_alvo, largura, ranking_lista, nome_atual, mouse_pos, rect_voltar):
    """Desenha a tela de ranking da turma com os maiores recordes por jogador."""
    titulo = fonte_titulo.render("RANKING DA TURMA", True, COR_TEXTO)  # renderiza título da tela de ranking
    tela_alvo.blit(titulo, titulo.get_rect(center=(largura // 2, 95)))  # centraliza título no topo

    subtitulo = fonte_subtitulo.render(  # renderiza subtítulo explicativo
        "Maior recorde por colega (ordenado do maior para o menor)", True, COR_TEXTO_SUAVE
    )
    tela_alvo.blit(subtitulo, subtitulo.get_rect(center=(largura // 2, 142)))  # centraliza subtítulo

    top_lista = ranking_lista[:8]  # exibe até os 8 primeiros colocados

    if not top_lista:  # se ainda não houver recordes salvos
        vazio = fonte_subtitulo.render(  # mensagem para quando o ranking ainda está vazio
            "Nenhuma pontuação salva ainda. Jogue e clique em 'Parar e Salvar pontuação'!", True, COR_TEXTO_SUAVE
        )
        tela_alvo.blit(vazio, vazio.get_rect(center=(largura // 2, 360)))  # centraliza mensagem
    else:  # se existirem recordes salvos
        largura_linha = 760  # largura de cada linha da tabela
        altura_linha = 54  # altura de cada linha
        inicio_x = (largura - largura_linha) // 2  # centraliza horizontalmente
        inicio_y = 200  # posição Y da primeira linha

        for idx, item in enumerate(top_lista):  # percorre os jogadores do top
            y_linha = inicio_y + idx * (altura_linha + 10)  # calcula Y de cada linha
            rect_linha = pygame.Rect(inicio_x, y_linha, largura_linha, altura_linha)  # retângulo da linha

            eh_jogador_atual = bool(nome_atual) and item.get("nome", "").lower() == nome_atual.lower()  # verifica jogador ativo
            cor_linha = (42, 64, 96) if eh_jogador_atual else COR_PAINEL  # destaca linha se for o jogador atual
            cor_borda_linha = COR_DESTAQUE if eh_jogador_atual else COR_BORDA  # destaca borda se for o jogador atual

            pygame.draw.rect(tela_alvo, cor_linha, rect_linha, border_radius=10)  # desenha fundo da linha
            pygame.draw.rect(tela_alvo, cor_borda_linha, rect_linha, width=2, border_radius=10)  # desenha borda da linha

            pos_surf = fonte_botao.render(f"{idx + 1}º", True, COR_DESTAQUE if idx < 3 else COR_TEXTO)  # posição (1º, 2º, 3º...)
            nome_surf = fonte_botao.render(str(item.get("nome", "Jogador")), True, COR_TEXTO)  # nome do colega
            modo_surf = fonte_pequena.render(f"Modo: {item.get('modo', '-')}", True, COR_TEXTO_SUAVE)  # modo do recorde
            pts_surf = fonte_botao.render(f"{item.get('pontos', 0)} pts", True, COR_BOTAO_VERDE_HOVER)  # pontuação do recorde

            tela_alvo.blit(pos_surf, pos_surf.get_rect(midleft=(rect_linha.x + 22, rect_linha.centery)))  # desenha posição
            tela_alvo.blit(nome_surf, nome_surf.get_rect(midleft=(rect_linha.x + 90, rect_linha.centery)))  # desenha nome
            tela_alvo.blit(modo_surf, modo_surf.get_rect(midright=(rect_linha.right - 170, rect_linha.centery)))  # desenha modo
            tela_alvo.blit(pts_surf, pts_surf.get_rect(midright=(rect_linha.right - 22, rect_linha.centery)))  # desenha pontos

    hover_voltar = rect_voltar.collidepoint(mouse_pos)  # verifica hover no botão Voltar
    cor_voltar = COR_BOTAO_REINICIAR_HOVER if hover_voltar else COR_BOTAO_REINICIAR  # escolhe cor do botão Voltar
    pygame.draw.rect(tela_alvo, cor_voltar, rect_voltar, border_radius=10)  # desenha botão Voltar
    voltar_surf = fonte_botao.render("Voltar", True, COR_TEXTO)  # renderiza texto Voltar
    tela_alvo.blit(voltar_surf, voltar_surf.get_rect(center=rect_voltar.center))  # centraliza texto no botão Voltar


# Estados do menu inicial e do jogador em memória (enquanto o programa estiver aberto)
tela_atual = "MENU"  # começa na tela inicial ("MENU"), pode ir para "JOGO" ou "RANKING"
tela_anterior_ranking = "MENU"  # lembra de onde veio ao abrir o ranking para o botão Voltar retornar certo
nome_jogador = ""  # guarda o nome digitado pelo jogador
input_ativo = True  # indica se a caixa de texto do nome está focada para digitação
modo_selecionado_idx = 0  # índice do modo selecionado na lista MODOS (0 = Casual)
ranking_turma = carregar_ranking()  # carrega o ranking logo ao abrir o jogo

# Pontuações e estados da partida
score_salvo = 0  # total de pontos já salvos pelo jogador nesta sessão
pontos_rodada = 0  # pontos pendentes acumulados apenas na rodada atual
acertos_rodada = 0  # quantidade de casas seguras abertas na rodada atual
rodada_encerrada = False  # indica se a rodada terminou (por bomba ou por sacar)
mensagem_status = ""  # texto curto explicando o desfecho da rodada

# Controle do flash de 1 segundo no fundo
cor_flash_atual = None  # cor temporária do fundo (verde ou vermelho)
tempo_fim_flash = 0  # instante em milissegundos em que o flash termina

# Retângulos da tela inicial (MENU)
input_rect = pygame.Rect((tamanho_tela[0] - 460) // 2, 250, 460, 56)  # caixa de texto do nome
botoes_modo = []  # lista que guardará os retângulos dos 4 botões de modo no menu
largura_modo = 205  # largura de cada botão de modo
espaco_modo = 16  # espaço entre botões de modo
largura_total_modos = len(MODOS) * largura_modo + (len(MODOS) - 1) * espaco_modo  # largura do grupo de modos
inicio_modos_x = (tamanho_tela[0] - largura_total_modos) // 2  # centraliza o grupo de modos na tela

for idx in range(len(MODOS)):  # cria os retângulos dos modos Casual, Médio, Insano e Duvido!
    bx = inicio_modos_x + idx * (largura_modo + espaco_modo)  # posição X de cada botão de modo
    by = 385  # posição Y comum aos botões de modo
    botoes_modo.append(pygame.Rect(bx, by, largura_modo, 76))  # adiciona o pygame.Rect na lista

botao_jogar_rect = pygame.Rect((tamanho_tela[0] - 260) // 2, 520, 260, 64)  # botão centralizado de Jogar
botao_ranking_menu_rect = pygame.Rect((tamanho_tela[0] - 260) // 2, 600, 260, 52)  # botão Ranking no menu inicial

# Botão centralizado na parte inferior durante a rodada ("Parar e Salvar pontuação")
botao_salvar_rect = pygame.Rect((tamanho_tela[0] - 340) // 2, 795, 340, 58)  # botão verde embaixo durante o jogo

# Controles da parte inferior quando a rodada encerra: Reiniciar, Trocar jogador, Ranking + modos
botao_reiniciar_rect = pygame.Rect((tamanho_tela[0] // 2) - 265, 768, 210, 48)  # botão Reiniciar
botao_trocar_jogador_rect = pygame.Rect((tamanho_tela[0] // 2) - 43, 768, 210, 48)  # botão Trocar jogador
botao_ranking_fim_rect = pygame.Rect((tamanho_tela[0] // 2) + 179, 768, 150, 48)  # botão Ranking pós-rodada

botoes_modo_fim = []  # lista dos 4 botões compactos para trocar de modo após encerrar a rodada
largura_modo_fim = 150  # largura de cada botão de modo na barra inferior de fim de rodada
espaco_modo_fim = 12  # espaço entre os botões de modo na barra inferior
largura_total_modos_fim = len(MODOS) * largura_modo_fim + (len(MODOS) - 1) * espaco_modo_fim  # largura total da faixa de modos
inicio_modos_fim_x = (tamanho_tela[0] - largura_total_modos_fim) // 2  # centraliza faixa de modos embaixo

for idx in range(len(MODOS)):  # cria os botões compactos de troca rápida de modo após encerrar
    mx = inicio_modos_fim_x + idx * (largura_modo_fim + espaco_modo_fim)  # posição X do botão de modo
    my = 828  # posição Y logo abaixo dos botões de ação de fim de rodada
    botoes_modo_fim.append(pygame.Rect(mx, my, largura_modo_fim, 38))  # adiciona o pygame.Rect na lista

# Botão Voltar da tela de ranking
botao_voltar_ranking_rect = pygame.Rect((tamanho_tela[0] - 220) // 2, 685, 220, 54)  # botão Voltar na tela de ranking

# Matriz inicial preparada (será recriada ao clicar em Jogar)
matriz = matrizes()  # cria matriz base inicial

while not fim_jogo:  # mantém o loop do jogo rodando até fim_jogo virar True
    pos_mouse = pygame.mouse.get_pos()  # captura a posição atual (x, y) do mouse
    agora = pygame.time.get_ticks()  # captura o tempo atual em milissegundos

    for evento in pygame.event.get():  # percorre todos os eventos do quadro
        if evento.type == pygame.QUIT:  # se clicou no X da janela
            fim_jogo = True  # encerra o loop principal

        if tela_atual == "MENU":  # trata eventos quando está na tela inicial
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:  # clique esquerdo no menu
                input_ativo = input_rect.collidepoint(evento.pos)  # ativa ou desativa foco da caixa de nome

                for idx, rect_modo in enumerate(botoes_modo):  # verifica clique em algum dos 4 modos
                    if rect_modo.collidepoint(evento.pos):  # se clicou no botão do modo idx
                        modo_selecionado_idx = idx  # atualiza o modo escolhido

                if botao_ranking_menu_rect.collidepoint(evento.pos):  # se clicou no botão Ranking no menu
                    ranking_turma = carregar_ranking()  # atualiza ranking a partir do arquivo
                    tela_anterior_ranking = "MENU"  # guarda que veio do menu
                    tela_atual = "RANKING"  # abre a tela de ranking

                elif botao_jogar_rect.collidepoint(evento.pos):  # se clicou no botão Jogar
                    if nome_jogador.strip() == "":  # se o jogador deixou o nome vazio
                        nome_jogador = "Jogador 1"  # define um nome padrão caso não tenha digitado nada
                    else:  # se digitou um nome
                        nome_jogador = nome_jogador.strip()  # remove espaços extras nas pontas

                    num_minas_modo = MODOS[modo_selecionado_idx]["minas"]  # lê minas do modo escolhido
                    matriz, pontos_rodada, acertos_rodada, rodada_encerrada, mensagem_status = preparar_nova_rodada(
                        num_minas_modo  # inicia nova rodada limpa com as minas do modo
                    )
                    cor_flash_atual = None  # garante que não há flash ativo ao iniciar a rodada
                    tela_atual = "JOGO"  # muda da tela de menu para a tela do jogo

            if evento.type == pygame.KEYDOWN and input_ativo:  # se pressionou tecla com a caixa de nome ativa
                if evento.key == pygame.K_BACKSPACE:  # se apertou Backspace
                    nome_jogador = nome_jogador[:-1]  # apaga o último caractere digitado
                elif evento.key == pygame.K_RETURN:  # se apertou Enter
                    if nome_jogador.strip() == "":  # se estiver vazio
                        nome_jogador = "Jogador 1"  # usa nome padrão
                    else:  # se houver texto
                        nome_jogador = nome_jogador.strip()  # limpa espaços laterais
                    num_minas_modo = MODOS[modo_selecionado_idx]["minas"]  # pega minas do modo atual
                    matriz, pontos_rodada, acertos_rodada, rodada_encerrada, mensagem_status = preparar_nova_rodada(
                        num_minas_modo  # inicia a rodada
                    )
                    cor_flash_atual = None  # limpa qualquer flash anterior
                    tela_atual = "JOGO"  # entra na tela de jogo
                else:  # para caracteres normais digitados
                    if len(nome_jogador) < 16 and evento.unicode.isprintable():  # limita a 16 caracteres imprimíveis
                        nome_jogador += evento.unicode  # adiciona a letra/número digitado ao nome

        elif tela_atual == "JOGO":  # trata eventos quando está na partida
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:  # clique esquerdo na tela do jogo
                num_minas_modo = MODOS[modo_selecionado_idx]["minas"]  # quantidade de minas do modo atual
                nome_modo_atual = MODOS[modo_selecionado_idx]["nome"]  # nome do modo atual

                if not rodada_encerrada:  # enquanto a rodada estiver ativa
                    # Verifica clique nas células da matriz
                    for linha in matriz:  # percorre linhas da matriz
                        for celula in linha:  # percorre células da linha
                            if celula["rect"].collidepoint(evento.pos) and not celula["revelada"]:  # clique em célula fechada
                                celula["revelada"] = True  # marca a célula como revelada

                                if celula["tem_mina"]:  # se acertou uma mina
                                    cor_flash_atual = COR_FLASH_VERMELHO  # fundo fica vermelho
                                    tempo_fim_flash = agora + 1000  # dura 1 segundo (1000 ms)
                                    pontos_rodada = 0  # perde os pontos pendentes desta rodada em andamento
                                    rodada_encerrada = True  # encerra a partida
                                    mensagem_status = "BOOM! Você acertou uma mina e perdeu os pontos da rodada."  # mensagem de derrota

                                    # Revela todas as minas e mostra casas seguras restantes disponíveis
                                    for l_fim in matriz:  # percorre todas as linhas ao encerrar
                                        for c_fim in l_fim:  # percorre todas as células ao encerrar
                                            c_fim["revelada"] = True  # marca todas como reveladas para exibir minas e seguras restantes
                                else:  # se a célula é segura (sem mina)
                                    ganho = calcular_pontos_acerto(acertos_rodada, num_minas_modo)  # calcula pontos conforme probabilidade
                                    pontos_rodada += ganho  # soma pontos pendentes da rodada
                                    acertos_rodada += 1  # incrementa número de acertos seguros na rodada
                                    cor_flash_atual = COR_FLASH_VERDE  # fundo fica verde
                                    tempo_fim_flash = agora + 1000  # dura 1 segundo (1000 ms)

                    # Verifica clique no botão verde inferior "Parar e Salvar pontuação"
                    if not rodada_encerrada and botao_salvar_rect.collidepoint(evento.pos):  # clicou em Parar e Salvar
                        score_salvo += pontos_rodada  # transfere pontos da rodada para o score salvo total
                        ranking_turma = salvar_recorde_jogador(nome_jogador, score_salvo, nome_modo_atual)  # salva no ranking.json
                        mensagem_status = f"Você parou e salvou +{pontos_rodada} pontos no ranking!"  # mensagem de confirmação
                        pontos_rodada = 0  # zera pontos pendentes da rodada já encerrada
                        rodada_encerrada = True  # encerra a rodada atual

                        # Revela o tabuleiro para o jogador ver onde estavam as minas e seguras restantes
                        for l_fim in matriz:  # percorre todas as linhas
                            for c_fim in l_fim:  # percorre todas as células
                                c_fim["revelada"] = True  # revela todas as casas ao encerrar a rodada

                else:  # quando a rodada já está encerrada
                    if botao_ranking_fim_rect.collidepoint(evento.pos):  # clicou em Ranking após a rodada
                        ranking_turma = carregar_ranking()  # atualiza ranking do arquivo
                        tela_anterior_ranking = "JOGO"  # guarda que veio da tela de jogo
                        tela_atual = "RANKING"  # abre a tela de ranking

                    elif botao_trocar_jogador_rect.collidepoint(evento.pos):  # clicou em Trocar jogador
                        nome_jogador = ""  # limpa o nome para o próximo colega digitar
                        score_salvo = 0  # zera o score salvo da sessão anterior
                        pontos_rodada = 0  # zera pontos da rodada
                        acertos_rodada = 0  # zera acertos
                        rodada_encerrada = False  # reseta estado da rodada
                        mensagem_status = ""  # limpa mensagem de status
                        cor_flash_atual = None  # limpa flash
                        input_ativo = True  # foca a caixa de nome no menu
                        tela_atual = "MENU"  # volta ao menu inicial

                    else:  # verifica troca rápida de modo ou botão Reiniciar
                        trocou_modo = False  # indica se trocou de modo nesta ação
                        for idx, rect_modo_fim in enumerate(botoes_modo_fim):  # percorre os 4 botões rápidos de modo
                            if rect_modo_fim.collidepoint(evento.pos):  # se clicou em um modo
                                modo_selecionado_idx = idx  # atualiza o modo selecionado
                                novo_num_minas = MODOS[modo_selecionado_idx]["minas"]  # lê minas do novo modo
                                matriz, pontos_rodada, acertos_rodada, rodada_encerrada, mensagem_status = preparar_nova_rodada(
                                    novo_num_minas  # reinicia a rodada com o novo modo
                                )
                                cor_flash_atual = None  # limpa flash anterior
                                trocou_modo = True  # marca que já reiniciou trocando de modo
                                break  # sai do loop

                        if not trocou_modo and botao_reiniciar_rect.collidepoint(evento.pos):  # clicou no botão Reiniciar
                            matriz, pontos_rodada, acertos_rodada, rodada_encerrada, mensagem_status = preparar_nova_rodada(
                                num_minas_modo  # reinicia nova rodada mantendo o modo atual
                            )
                            cor_flash_atual = None  # limpa flash anterior ao reiniciar

        elif tela_atual == "RANKING":  # trata eventos quando está na tela do ranking
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:  # clique esquerdo na tela do ranking
                if botao_voltar_ranking_rect.collidepoint(evento.pos):  # se clicou em Voltar
                    tela_atual = tela_anterior_ranking  # retorna para a tela anterior (MENU ou JOGO)

    # Atualiza temporizador do flash de 1 segundo no fundo
    if cor_flash_atual is not None and agora >= tempo_fim_flash:  # se passou 1 segundo desde o clique
        cor_flash_atual = None  # volta o fundo para a cor padrão

    fundo_atual = cor_flash_atual if cor_flash_atual is not None else COR_FUNDO  # escolhe cor do flash ou fundo normal
    tela.fill(fundo_atual)  # pinta toda a tela com a cor escolhida

    if tela_atual == "MENU":  # desenha a tela inicial de configuração
        titulo_surf = fonte_titulo.render("MINES — CONFIGURAÇÃO INICIAL", True, COR_TEXTO)  # renderiza título principal
        tela.blit(titulo_surf, titulo_surf.get_rect(center=(tamanho_tela[0] // 2, 110)))  # centraliza título no topo

        sub_surf = fonte_subtitulo.render(  # renderiza subtítulo explicativo
            "Digite seu nome, escolha o modo e clique em Jogar", True, COR_TEXTO_SUAVE  # texto em cinza suave
        )
        tela.blit(sub_surf, sub_surf.get_rect(center=(tamanho_tela[0] // 2, 160)))  # centraliza subtítulo

        label_nome = fonte_subtitulo.render("Seu nome (salvo apenas enquanto esta janela estiver aberta):", True, COR_TEXTO)  # rótulo do campo
        tela.blit(label_nome, label_nome.get_rect(center=(tamanho_tela[0] // 2, 218)))  # posiciona acima da caixa de texto

        borda_input = COR_DESTAQUE if input_ativo else COR_BORDA  # destaca borda se a caixa estiver selecionada
        pygame.draw.rect(tela, COR_PAINEL, input_rect, border_radius=10)  # desenha fundo da caixa de texto
        pygame.draw.rect(tela, borda_input, input_rect, width=2, border_radius=10)  # desenha borda da caixa de texto

        texto_exibido_nome = nome_jogador if nome_jogador else "Digite aqui..."  # mostra placeholder se vazio
        cor_texto_nome = COR_TEXTO if nome_jogador else COR_TEXTO_SUAVE  # muda cor se for placeholder
        nome_surf = fonte_botao.render(texto_exibido_nome, True, cor_texto_nome)  # renderiza texto do nome
        tela.blit(nome_surf, nome_surf.get_rect(midleft=(input_rect.x + 18, input_rect.centery)))  # alinha texto dentro do input

        label_modo = fonte_subtitulo.render("Escolha o modo de jogo:", True, COR_TEXTO)  # rótulo da seção de modos
        tela.blit(label_modo, label_modo.get_rect(center=(tamanho_tela[0] // 2, 350)))  # centraliza rótulo dos modos

        for idx, modo in enumerate(MODOS):  # percorre os 4 modos para desenhar seus botões
            rect_modo = botoes_modo[idx]  # pega o retângulo do modo atual
            selecionado = idx == modo_selecionado_idx  # verifica se este modo está selecionado
            hover_modo = rect_modo.collidepoint(pos_mouse)  # verifica se o mouse está em cima

            cor_fundo_modo = (52, 68, 96) if selecionado or hover_modo else COR_PAINEL  # destaca botão selecionado/hover
            cor_borda_modo = COR_DESTAQUE if selecionado else COR_BORDA  # borda azul se selecionado

            pygame.draw.rect(tela, cor_fundo_modo, rect_modo, border_radius=12)  # desenha botão do modo
            pygame.draw.rect(tela, cor_borda_modo, rect_modo, width=3 if selecionado else 2, border_radius=12)  # desenha borda

            nome_modo_surf = fonte_botao.render(modo["nome"], True, COR_TEXTO)  # renderiza nome do modo (ex.: Casual)
            minas_modo_surf = fonte_pequena.render(f"{modo['minas']} minas", True, COR_TEXTO_SUAVE)  # renderiza qtd de minas

            tela.blit(nome_modo_surf, nome_modo_surf.get_rect(center=(rect_modo.centerx, rect_modo.y + 26)))  # posiciona nome do modo
            tela.blit(minas_modo_surf, minas_modo_surf.get_rect(center=(rect_modo.centerx, rect_modo.y + 54)))  # posiciona qtd de minas

        hover_jogar = botao_jogar_rect.collidepoint(pos_mouse)  # verifica hover no botão Jogar
        cor_jogar = COR_BOTAO_VERDE_HOVER if hover_jogar else COR_BOTAO_VERDE  # escolhe cor do botão Jogar
        pygame.draw.rect(tela, cor_jogar, botao_jogar_rect, border_radius=12)  # desenha botão Jogar
        jogar_surf = fonte_botao.render("JOGAR", True, COR_TEXTO)  # renderiza texto JOGAR
        tela.blit(jogar_surf, jogar_surf.get_rect(center=botao_jogar_rect.center))  # centraliza texto no botão Jogar

        hover_rk_menu = botao_ranking_menu_rect.collidepoint(pos_mouse)  # verifica hover no botão Ranking do menu
        cor_rk_menu = (52, 68, 96) if hover_rk_menu else COR_PAINEL  # escolhe cor de fundo
        pygame.draw.rect(tela, cor_rk_menu, botao_ranking_menu_rect, border_radius=10)  # desenha botão Ranking no menu
        pygame.draw.rect(tela, COR_DESTAQUE, botao_ranking_menu_rect, width=2, border_radius=10)  # desenha borda destacada
        rk_menu_surf = fonte_pequena.render("Ranking da Turma", True, COR_TEXTO)  # renderiza texto do botão
        tela.blit(rk_menu_surf, rk_menu_surf.get_rect(center=botao_ranking_menu_rect.center))  # centraliza texto no botão

    elif tela_atual == "JOGO":  # desenha a tela principal da partida
        modo_atual = MODOS[modo_selecionado_idx]  # obtém dicionário do modo atual

        # Score bem em cima e centralizado na tela
        score_topo_surf = fonte_titulo.render(f"SCORE: {score_salvo} pts", True, COR_TEXTO)  # renderiza score salvo no topo
        tela.blit(score_topo_surf, score_topo_surf.get_rect(center=(tamanho_tela[0] // 2, 46)))  # centraliza score no topo

        info_topo_surf = fonte_subtitulo.render(  # renderiza jogador, modo e pontos pendentes da rodada
            f"Jogador: {nome_jogador}   |   Modo: {modo_atual['nome']} ({modo_atual['minas']} minas)   |   Rodada atual: +{pontos_rodada} pts",
            True,
            COR_TEXTO_SUAVE,
        )
        tela.blit(info_topo_surf, info_topo_surf.get_rect(center=(tamanho_tela[0] // 2, 88)))  # centraliza linha de status no topo

        if mensagem_status:  # se houver mensagem de fim de rodada ou salvamento
            msg_surf = fonte_pequena.render(mensagem_status, True, COR_DESTAQUE)  # renderiza mensagem de status
            tela.blit(msg_surf, msg_surf.get_rect(center=(tamanho_tela[0] // 2, 118)))  # exibe logo abaixo da info do topo

        # Desenha a matriz 5x5
        for linha in matriz:  # percorre cada linha da matriz
            for celula in linha:  # percorre cada célula da linha
                rect = celula["rect"]  # pega o retângulo da célula

                if celula["revelada"]:  # se a célula está revelada
                    if celula["tem_mina"]:  # se contém mina
                        cor_atual = COR_BOMBA  # cor vermelha para mina
                    elif rodada_encerrada:  # se a rodada terminou e a célula segura não foi clicada pelo jogador
                        cor_atual = COR_NAO_ABERTA_SEGURA  # diferencia casa segura não aberta das já clicadas
                    else:  # célula segura aberta durante a rodada
                        cor_atual = COR_REVELADA  # cor verde para célula segura revelada
                elif rect.collidepoint(pos_mouse) and not rodada_encerrada:  # hover em célula fechada durante partida ativa
                    cor_atual = COR_HOVER  # cor de destaque ao passar o mouse
                else:  # célula fechada normal
                    cor_atual = COR_CELULA  # cor padrão da célula fechada

                pygame.draw.rect(tela, cor_atual, rect, border_radius=10)  # desenha corpo arredondado da célula
                pygame.draw.rect(tela, COR_BORDA, rect, width=2, border_radius=10)  # desenha borda da célula

                if celula["revelada"]:  # se estiver revelada, desenha o ícone correspondente
                    if celula["tem_mina"]:  # se for bomba
                        icone = img_bomb  # usa imagem da bomba
                        tela.blit(icone, icone.get_rect(center=rect.center))  # centraliza bomba na célula
                    elif not rodada_encerrada:  # se for célula segura aberta pelo jogador durante a partida
                        icone = img_check  # usa imagem de verificado
                        tela.blit(icone, icone.get_rect(center=rect.center))  # centraliza check na célula

        # Controles inferiores conforme estado da rodada
        if not rodada_encerrada:  # durante a rodada ativa, exibe botão verde centralizado de Parar e Salvar
            hover_salvar = botao_salvar_rect.collidepoint(pos_mouse)  # verifica hover no botão de salvar
            cor_salvar = COR_BOTAO_VERDE_HOVER if hover_salvar else COR_BOTAO_VERDE  # escolhe tom de verde
            pygame.draw.rect(tela, cor_salvar, botao_salvar_rect, border_radius=12)  # desenha botão verde
            pygame.draw.rect(tela, COR_TEXTO, botao_salvar_rect, width=2, border_radius=12)  # desenha borda do botão
            salvar_surf = fonte_botao.render("Parar e Salvar pontuação", True, COR_TEXTO)  # renderiza texto do botão
            tela.blit(salvar_surf, salvar_surf.get_rect(center=botao_salvar_rect.center))  # centraliza texto no botão
        else:  # quando a rodada encerra, exibe Reiniciar, Trocar jogador, Ranking e os 4 modos
            hover_reiniciar = botao_reiniciar_rect.collidepoint(pos_mouse)  # verifica hover no botão Reiniciar
            cor_reiniciar = COR_BOTAO_REINICIAR_HOVER if hover_reiniciar else COR_BOTAO_REINICIAR  # escolhe tom de azul
            pygame.draw.rect(tela, cor_reiniciar, botao_reiniciar_rect, border_radius=10)  # desenha botão Reiniciar
            pygame.draw.rect(tela, COR_TEXTO, botao_reiniciar_rect, width=2, border_radius=10)  # desenha borda
            reiniciar_surf = fonte_botao.render("Reiniciar", True, COR_TEXTO)  # renderiza texto Reiniciar
            tela.blit(reiniciar_surf, reiniciar_surf.get_rect(center=botao_reiniciar_rect.center))  # centraliza texto

            hover_trocar = botao_trocar_jogador_rect.collidepoint(pos_mouse)  # verifica hover no botão Trocar jogador
            cor_trocar = (52, 68, 96) if hover_trocar else COR_PAINEL  # define cor do botão Trocar jogador
            pygame.draw.rect(tela, cor_trocar, botao_trocar_jogador_rect, border_radius=10)  # desenha botão Trocar jogador
            pygame.draw.rect(tela, COR_BORDA, botao_trocar_jogador_rect, width=2, border_radius=10)  # desenha borda
            trocar_surf = fonte_pequena.render("Trocar jogador", True, COR_TEXTO)  # renderiza texto Trocar jogador
            tela.blit(trocar_surf, trocar_surf.get_rect(center=botao_trocar_jogador_rect.center))  # centraliza texto

            hover_rk_fim = botao_ranking_fim_rect.collidepoint(pos_mouse)  # verifica hover no botão Ranking pós-rodada
            cor_rk_fim = (52, 68, 96) if hover_rk_fim else COR_PAINEL  # define cor do botão Ranking
            pygame.draw.rect(tela, cor_rk_fim, botao_ranking_fim_rect, border_radius=10)  # desenha botão Ranking
            pygame.draw.rect(tela, COR_DESTAQUE, botao_ranking_fim_rect, width=2, border_radius=10)  # desenha borda
            rk_fim_surf = fonte_pequena.render("Ranking", True, COR_TEXTO)  # renderiza texto Ranking
            tela.blit(rk_fim_surf, rk_fim_surf.get_rect(center=botao_ranking_fim_rect.center))  # centraliza texto

            for idx, modo in enumerate(MODOS):  # desenha botões compactos de troca rápida de modo
                rect_modo_fim = botoes_modo_fim[idx]  # pega retângulo do modo idx
                selecionado = idx == modo_selecionado_idx  # verifica se é o modo atual
                hover_m_fim = rect_modo_fim.collidepoint(pos_mouse)  # verifica hover no botão do modo

                cor_m_fundo = (52, 68, 96) if selecionado or hover_m_fim else COR_PAINEL  # define cor de fundo
                cor_m_borda = COR_DESTAQUE if selecionado else COR_BORDA  # define cor da borda

                pygame.draw.rect(tela, cor_m_fundo, rect_modo_fim, border_radius=8)  # desenha botão do modo
                pygame.draw.rect(tela, cor_m_borda, rect_modo_fim, width=2, border_radius=8)  # desenha borda

                texto_m = f"{modo['nome']} ({modo['minas']})"  # texto compacto com nome e minas do modo
                m_surf = fonte_pequena.render(texto_m, True, COR_TEXTO)  # renderiza texto do modo
                tela.blit(m_surf, m_surf.get_rect(center=rect_modo_fim.center))  # centraliza texto no botão

    elif tela_atual == "RANKING":  # desenha a tela do ranking da turma
        desenhar_tela_ranking(  # chama a função que desenha a tabela e o botão Voltar
            tela,  # superfície principal do jogo
            tamanho_tela[0],  # largura da janela (1500)
            ranking_turma,  # lista ordenada de recordes
            nome_jogador,  # nome do jogador atual para destaque
            pos_mouse,  # posição do mouse para efeito hover
            botao_voltar_ranking_rect,  # retângulo do botão Voltar
        )

    pygame.time.wait(1)  # aguarda 1 milissegundo por iteração do loop
    pygame.display.flip()  # atualiza a janela exibindo tudo o que foi desenhado

pygame.quit()  # finaliza o pygame e fecha a janela com segurança
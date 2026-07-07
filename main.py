"""
O objetivo é obter a maior pontuação somando os dados em um tabuleiro 3 x 3, 
com regras de multiplicação de pares e remoção de dados do adversário.

Como funciona o jogoTabuleiro: 
- Cada jogador possui um tabuleiro com 3 colunas e 3 espaços.
- Rodadas: Os jogadores rolam e colocam um dado por vez, alternadamente, em uma coluna de sua escolha.
- Multiplicadores: Se você colocar dados com o mesmo número na mesma coluna, 
  o valor deles é multiplicado pelo total de dados iguais naquela coluna (ex: dois dados 5 na mesma coluna somam 20 pontos).
- Ataque: Se você colocar um dado de um número que o seu oponente já tem na mesma coluna correspondente, 
  todos os dados iguais do tabuleiro dele são destruídos.

"""

import random

# Cria um tabuleiro vazio
def create_board(columns=3, rows=3):
    board = []
    for _ in range(rows):
        board.append([0] * columns)
    return board

def print_board(board):
    for row in board:
        print(row)

# Cria um dado (gera aleatoriamente um número entre 1 e 6)
def roll_dice():
    return random.randint(1, 6)
  
# Escolhe uma coluna 
def choose_column(player):
    while True:       
        try:
            column = int(input(f"Player {player['player']} escolha uma coluna de 1-3: "))
            if not 1<= column <= 3:
                print('Escolha apenas números da coluna (1 a 3)')
            else:
                break
        except ValueError:
            print('Escolha apenas números da coluna (1 a 3)')
            continue
    return column -1

def is_column_full(board, column):
    for row in board:
        if row[column] == 0:
            return False
    return True

# Procurar o primeiro 0 (de cima para baixo) na coluna escolhida. 
# Então a primeira linha onde 'board[linha][coluna] == 0' é onde o valor do dado entra
# Linha é índice vertical (0, 1, 2) — de cima para baixo
# Coluna é índice horizontal (0, 1, 2) — da esquerda para a direita
# Ex.: Se o player escolher col 2 (index 1, pq faz column -1):
#          col 0   col 1   col 2
# linha 0 [  0,     3,      0  ] -> 'board[0][1] == 3' (ocupada)
# linha 1 [  0,     5,      0  ] -> 'board[1][1] == 5' (ocupada)
# linha 2 [  0,     0,      0  ] -> 'board[2][1] == 0' (vazia) coloca o valor do dado nessa posição

def fill_board_spot(board, column, value):
    if board[0][column] == 0:
        board[0][column] = value
    elif board[1][column] == 0:
        board[1][column] = value
    elif board[2][column] == 0:
        board[2][column] = value
    return board

def is_board_full(current_board):
    for row in current_board:
        for cell in row:
            if cell == 0:
                return False
    return True

# Se valor do dado do player atual == valor de alguma linha da coluna do oponente, destrói o valor no board oponente
def attack(opponent_board, column, value):
    for row_index, row in enumerate(opponent_board):
        if value == opponent_board[row_index][column]:
            opponent_board[row_index][column] = 0

# Escrever a função pra rodar os turnos
def play_turn(current_player):
    dice_value = roll_dice()
    print(f'O valor do dado é: {dice_value}')
    column_choice = choose_column(current_player)    
    while is_column_full(current_player['board'], column_choice):
        column_choice = choose_column(current_player) 
    updated_board = fill_board_spot(current_player['board'], column_choice, dice_value)
    opponent = players[1] if current_player['player'] == 1 else players[0]
    attack(opponent['board'], column_choice, dice_value)
    return updated_board

# Se o dado for igual ao do anterior, multiplica o valor do dado pelo total de dados iguais na coluna
def score_calculator(player):
    score = 0
    for column_index in range(3):
        column = []
        for row in player['board']:
            column.append(row[column_index])
        for value in set(column):
            score += value * column.count(value) ** 2
    return score

if __name__ == '__main__':

    players = [{'player': 1, 'board': create_board()}, {'player': 2, 'board': create_board()}]
    current_player = players[0]

    while not is_board_full(players[0]['board']) and not is_board_full(players[1]['board']):
        print(f'Tabuleiro do Player {players[0]['player']}')
        print_board(players[0]['board'])
        print(f'Tabuleiro do Player {players[1]['player']}')
        print_board(players[1]['board'])
        play_turn(current_player)
        current_player = players[1] if current_player['player'] == 1 else players[0]
    else:    
        print(f'Tabuleiro do Player {players[0]['player']}')
        print_board(players[0]['board'])
        print(f'Tabuleiro do Player {players[1]['player']}')
        print_board(players[1]['board'])
                
    score_p1 = score_calculator(players[0])
    score_p2 = score_calculator(players[1])

    if score_p1 > score_p2:
        print(f'O vencedor foi o Jogador {players[0]['player']}')
    elif score_p1 == score_p2:
        print('Empate')
    else:
        print(f'O vencedor foi o Jogador {players[1]['player']}')

    print(f'A pontuação final do Jogador 1 é: {score_p1}')
    print(f'A pontuação final do Jogador 2 é: {score_p2}')

            






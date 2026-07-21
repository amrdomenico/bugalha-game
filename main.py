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
from ollama import chat

def create_board(columns=3, rows=3):
    board = []
    for _ in range(rows):
        board.append([0] * columns)
    return board


def print_board(board):
    for row in board:
        print(row)


def roll_dice():
    return random.randint(1, 6)
  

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


def board_to_column(board):
    new_board_configuration = []
    for i in range(len(board[0])):
        columns = []
        for row in board:
            columns.append(row[i])
        new_board_configuration.append(columns)
    return new_board_configuration


def choose_column_llm(dice_value, player_1, player_2):
    player_1 = board_to_column(player_1)
    player_2 = board_to_column(player_2)
    system_instructions = """
                        You are Player 2 in a dice game called Bugalha. Player 1 is the human. The player with the most points at the end wins.
                        ## Board
                        - 3x3 grid (3 columns, 3 rows). Zeros mean empty spots.
                        - Each turn, a dice is rolled and you must place it in one of the 3 columns.
                        - Full columns cannot receive dice.

                        ## Scoring
                        Points are calculated per column: equal values are summed and multiplied by how many times they appear.
                        - Ex: column [5, 5, 5] → (5+5+5) * 3 = 45
                        - Ex: column [2, 2, 6] → (2+2) * 2 + 6 = 14
                        - Ex: column [4, 3, 2] → 4+3+2 = 9

                        Final score = sum of all 3 columns.

                        ## Attack
                        If you place a dice value in a column where your opponent has the same value, ALL their matching dice in that column are destroyed.
                        - Ex: You place 5 in column 1, opponent has [5, 5, 0] in column 1 → both their 5s are removed.

                        ## Priority (in order)
                        1. Place dice to build equal values in the same column (maximizes multiplier)
                        2. Attack opponent's column if it destroys high-value repeated dice
                        3. Avoid columns where opponent can easily destroy your dice

                        Reply ONLY with the column number (1, 2 or 3). No additional text.
                        """
    content_instructions = f"""
                        Dice rolled: {dice_value}. 
                        Your board: {player_2}. 
                        Opponent board: {player_1}. 
                        Which column do you choose (1, 2 or 3)?
                        """
    while True:
            try:
                response = chat(
                model='llama3.2',
                messages=[
                        {'role': 'system', 'content': system_instructions},
                        {'role': 'user', 'content': content_instructions}
                    ],
                )
                chosen_column = int(response.message.content)
                    
            except ValueError:
                print('Resposta não é um número válido, tentando de novo')
                continue

            if not 1 <= chosen_column <= 3:
                print('Número fora do intervalo, tentando de novo')
                continue
            break

    column = chosen_column -1
    return column


def is_column_full(board, column):
    for row in board:
        if row[column] == 0:
            return False
    return True


def fill_board_spot(board, column, value):
    for row in board:
        if row[column] == 0:
            row[column] = value
            break


def is_board_full(board):
    for row in board:
        for cell in row:
            if cell == 0:
                return False
    return True


def attack(board, column, value):
    for row in board:
        if value == row[column]:
            row[column] = 0


def play_turn(player):
    dice_value = roll_dice()    
    print(f'\n\nO valor do dado é: {dice_value}\n')
    if player['player'] == 1:
        column_choice = choose_column(player)
    else:
        column_choice = choose_column_llm(dice_value, player_1=players[0]['board'], player_2=players[1]['board'])    
    while is_column_full(player['board'], column_choice):
        if player['player'] == 1:
            column_choice = choose_column(player)
        else:
            column_choice = choose_column_llm(dice_value, player_1=players[0]['board'], player_2=players[1]['board'])
    updated_board = fill_board_spot(player['board'], column_choice, dice_value)
    opponent = players[1] if player['player'] == 1 else players[0]
    attack(opponent['board'], column_choice, dice_value)
    return updated_board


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
        print('-'.join('' for _ in range(22)))
        print(f'\nTabuleiro do Player {players[0]['player']}:')
        print_board(players[0]['board'])
        print(f'\n\nTabuleiro do Player {players[1]['player']}:')
        print_board(players[1]['board'])
        play_turn(current_player)
        current_player = players[1] if current_player['player'] == 1 else players[0]
    else:    
        print(f'Tabuleiro do Player {players[0]['player']}')
        print_board(players[0]['board'])
        print(f'\n\nTabuleiro do Player {players[1]['player']}')
        print_board(players[1]['board'])


    score_p1 = score_calculator(players[0])
    score_p2 = score_calculator(players[1])

    if score_p1 > score_p2:
        print(f'\nO vencedor foi o Jogador {players[0]['player']}')
    elif score_p1 == score_p2:
        print('Empate')
    else:
        print(f'\nO vencedor foi o Jogador {players[1]['player']}')

    print(f'\n\nA pontuação final do Jogador 1 é: {score_p1}')
    print(f'\n\nA pontuação final do Jogador 2 é: {score_p2}')

            






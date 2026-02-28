🎮 JOGO DA VELHA – VERSÃO COMENTADA
# Importamos a função randrange do módulo random
# Ela será usada para o computador escolher uma posição aleatória
from random import randrange


# ----------------------------------------------------------
# FUNÇÃO PARA MOSTRAR O TABULEIRO NA TELA
# ----------------------------------------------------------
def display_board(board):
    """
    Recebe o tabuleiro (lista de listas) e imprime
    exatamente no formato solicitado.
    """
    print("+-------+-------+-------+")
    for row in range(3):
        print("|       |       |       |")
        print(f"|   {board[row][0]}   |   {board[row][1]}   |   {board[row][2]}   |")
        print("|       |       |       |")
        print("+-------+-------+-------+")


# ----------------------------------------------------------
# FUNÇÃO PARA O USUÁRIO FAZER UMA JOGADA
# ----------------------------------------------------------
def enter_move(board):
    """
    Solicita ao usuário um número de 1 a 9.
    Verifica se é válido e se a posição está livre.
    Se estiver tudo certo, coloca um 'O' na posição escolhida.
    """
    while True:

        move = input("Digite seu movimento (1-9): ")

        # Verifica se é número
        if not move.isdigit():
            print("Erro: você deve digitar um número inteiro.")
            continue

        move = int(move)

        # Verifica se está entre 1 e 9
        if move < 1 or move > 9:
            print("Erro: escolha um número entre 1 e 9.")
            continue

        # Converte número para linha e coluna
        # Exemplo:
        # 1 -> (0,0)
        # 5 -> (1,1)
        # 9 -> (2,2)
        row = (move - 1) // 3
        col = (move - 1) % 3

        # Verifica se já está ocupado
        if board[row][col] in ["X", "O"]:
            print("Erro: essa posição já está ocupada.")
            continue

        # Se passou por todas as validações, marca o movimento
        board[row][col] = "O"
        break


# ----------------------------------------------------------
# FUNÇÃO QUE RETORNA LISTA DE POSIÇÕES LIVRES
# ----------------------------------------------------------
def make_list_of_free_fields(board):
    """
    Percorre o tabuleiro e retorna uma lista
    com as posições livres.
    Cada posição é uma tupla (linha, coluna).
    """
    free = []

    for row in range(3):
        for col in range(3):
            if board[row][col] not in ["X", "O"]:
                free.append((row, col))

    return free


# ----------------------------------------------------------
# FUNÇÃO QUE VERIFICA SE ALGUÉM GANHOU
# ----------------------------------------------------------
def victory_for(board, sign):
    """
    Verifica se o jogador (X ou O)
    completou linha, coluna ou diagonal.
    """

    # Verifica linhas
    for row in range(3):
        if board[row][0] == sign and board[row][1] == sign and board[row][2] == sign:
            return True

    # Verifica colunas
    for col in range(3):
        if board[0][col] == sign and board[1][col] == sign and board[2][col] == sign:
            return True

    # Verifica diagonais
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
        return True

    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return True

    return False


# ----------------------------------------------------------
# FUNÇÃO PARA O COMPUTADOR JOGAR
# ----------------------------------------------------------
def draw_move(board):
    """
    O computador escolhe uma posição livre aleatória
    e marca com 'X'.
    """
    free = make_list_of_free_fields(board)

    # Escolhe um índice aleatório dentro da lista de posições livres
    index = randrange(len(free))

    row, col = free[index]

    board[row][col] = "X"


# ----------------------------------------------------------
# FUNÇÃO PRINCIPAL DO JOGO
# ----------------------------------------------------------
def main():

    # Criamos o tabuleiro como lista de listas
    board = [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"]
    ]

    # O computador começa jogando no meio
    board[1][1] = "X"

    # Mostra tabuleiro inicial
    display_board(board)

    # Loop principal do jogo
    while True:

        # Jogada do usuário
        enter_move(board)
        display_board(board)

        # Verifica se usuário venceu
        if victory_for(board, "O"):
            print("🎉 Você ganhou!")
            break

        # Verifica empate
        if not make_list_of_free_fields(board):
            print("🤝 Empate!")
            break

        # Jogada do computador
        draw_move(board)
        display_board(board)

        # Verifica se computador venceu
        if victory_for(board, "X"):
            print("💻 O computador ganhou!")
            break

        # Verifica empate novamente
        if not make_list_of_free_fields(board):
            print("🤝 Empate!")
            break


# Executa o programa
main()
📚 O QUE ESSE PROJETO ENSINA PARA OS ALUNOS

✔ Listas aninhadas (matriz 3x3)
✔ Estrutura de repetição while
✔ Validação de entrada
✔ Funções organizadas
✔ Lógica de jogo
✔ Uso de módulo (random)
✔ Conversão matemática posição → linha/coluna"# Tic-Tac-Toe" 

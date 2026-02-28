from random import randrange

def display_board(board):
    # Aparência exatamente no estilo do exemplo
    print("+-------+-------+-------+")
    for row in range(3):
        print("|       |       |       |")
        print(f"|   {board[row][0]}   |   {board[row][1]}   |   {board[row][2]}   |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

def enter_move(board):
    while True:
        move_str = input("Digite seu movimento: ").strip()

        # precisa ser inteiro
        if not move_str.isdigit():
            print("Movimento inválido. Digite um número inteiro de 1 a 9.")
            continue

        move = int(move_str)

        # precisa estar entre 1 e 9
        if move < 1 or move > 9:
            print("Movimento inválido. Digite um número de 1 a 9.")
            continue

        # converter 1..9 -> (row, col)
        row = (move - 1) // 3
        col = (move - 1) % 3

        # precisa estar livre (a célula ainda contém o número)
        if board[row][col] in ("X", "O"):
            print("Esse campo já está ocupado. Escolha outro.")
            continue

        board[row][col] = "O"
        break

def make_list_of_free_fields(board):
    free = []
    for r in range(3):
        for c in range(3):
            if board[r][c] not in ("X", "O"):
                free.append((r, c))
    return free

def victory_for(board, sign):
    # linhas
    for r in range(3):
        if board[r][0] == sign and board[r][1] == sign and board[r][2] == sign:
            return True

    # colunas
    for c in range(3):
        if board[0][c] == sign and board[1][c] == sign and board[2][c] == sign:
            return True

    # diagonais
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
        return True
    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return True

    return False

def draw_move(board):
    free = make_list_of_free_fields(board)
    if not free:
        return

    # escolha aleatória usando randrange()
    idx = randrange(len(free))
    r, c = free[idx]
    board[r][c] = "X"

def main():
    # tabuleiro como lista de 3 listas (linhas), contendo "O", "X" ou número
    board = [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"]
    ]

    # primeiro movimento do computador no meio
    board[1][1] = "X"

    display_board(board)

    while True:
        # vez do usuário
        enter_move(board)
        display_board(board)

        if victory_for(board, "O"):
            print("Você ganhou!")
            break

        if not make_list_of_free_fields(board):
            print("Empate!")
            break

        # vez do computador
        draw_move(board)
        display_board(board)

        if victory_for(board, "X"):
            print("O computador ganhou!")
            break

        if not make_list_of_free_fields(board):
            print("Empate!")
            break

if __name__ == "__main__":
    main()
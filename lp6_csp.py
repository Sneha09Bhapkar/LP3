def print_solution(board):
    for row in board:
        print(row)
    print()

def is_safe(board, row, col, n):
   
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper right diagonal
    i, j = row, col
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True

def solve(board, row, n):
    if row == n:
        print_solution(board)
        return True  # Return True to stop after first solution
        # Return False here and remove comment below to find all solutions

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            if solve(board, row + 1, n):
                return True
            board[row][col] = 0  # Backtrack

    return False

def solve_nqueens(n):
    board = [[0 for _ in range(n)] for _ in range(n)]
    if not solve(board, 0, n):
        print("No solution exists")

# Example usage
n = 4  # You can change n to any number
solve_nqueens(n)


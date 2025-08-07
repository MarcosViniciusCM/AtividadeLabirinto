import time
from maze import Maze
from collections import deque

stack = deque()
maze_csv_path = "labirinto1.txt"
maze = Maze() 
maze.load_from_csv(maze_csv_path)
maze.init_player()
maze.run()

initial_pos = maze.get_init_pos_player()
stack.append(initial_pos)
path_found = False
print("Iniciando a busca pelo tesouro...")

while stack:
    current_pos = stack.pop()
    maze.mov_player(current_pos)

    if maze.find_prize(current_pos):
        path_found = True
        print("Tesouro encontrado na posição:", current_pos)
        break

    time.sleep(0.01)
    row, col = current_pos
    neighbors = [
        (row - 1, col),
        (row + 1, col),
        (row, col + 1),
        (row, col - 1)   
    ]

    for neighbor_pos in neighbors:
        if maze.is_free(neighbor_pos):
            stack.append(neighbor_pos)

if not path_found:
    print("Não foi possível encontrar o tesouro. A pilha está vazia.")
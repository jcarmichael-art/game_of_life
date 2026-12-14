"""
Conway's Game of Life

The Game of Life is a cellular automaton invented by British mathematician
John Horton Conway in 1970 and made famous by Martin Gardner's "Mathematical
Games" column in Scientific American. It is a "zero-player game": you set up
a starting pattern on a grid of cells, and from then on the game plays itself.

Each cell is either alive or dead, and every generation the whole grid
updates at once using four simple rules:

    1. A live cell with fewer than 2 live neighbors dies (underpopulation).
    2. A live cell with 2 or 3 live neighbors survives.
    3. A live cell with more than 3 live neighbors dies (overpopulation).
    4. A dead cell with exactly 3 live neighbors comes alive (reproduction).

From these rules come surprisingly rich behavior: patterns that never change
(still lifes), patterns that repeat (oscillators), patterns that travel
across the grid (spaceships like the glider), and tiny starting patterns that
grow for thousands of generations. The Game of Life is even Turing complete,
meaning it can in theory perform any computation a computer can.

This project is a recreation of the game in Python.
"""

import copy
import time
from mixin_helpers import Neighborhood_Mixin, Next_Generation_Mixin
from premade_patterns import achims_p16, block, beehive, toad, pulsar, pentadecathlon, glider

empty_cell = '.'
filled_cell = '■'
#Edit this was you please

empty_pattern = [
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", ".", ".", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", ".", "·", ".", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", ".", "·", "·", "·", "·", ".", "·", ".", ".", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", ".", ".", "·", "·", "·", "·", "·", ".", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", ".", "·", "·", ".", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", ".", ".", ".", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", ".", ".", ".", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", ".", "·", "·", ".", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", ".", "·", "·", "·", "·", "·", ".", ".", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", ".", ".", "·", ".", "·", "·", "·", "·", ".", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", ".", "·", ".", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", ".", ".", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"],
    ["·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·", "·"]
]

class Board(Next_Generation_Mixin):
    '''the central object that ties all logic together'''
    def __init__(self, board: list[list]) -> None:
        self.height = len(board) -1
        self.width = len(board[0]) -1

        #I dont wanna talk about it
        self.board_matrix = copy.deepcopy(board)
        self.new_board_matrix = copy.deepcopy(board)

board_object = Board(glider)
while True:
    board_object.life_cycle()
    board_object.print_board()        
    print()
    time.sleep(.25)


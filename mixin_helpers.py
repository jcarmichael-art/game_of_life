'''some unsexy code for getting back sexy data'''
import copy

class Neighborhood_Mixin:
    '''handles all things relevent to learning where a cell lives and who its neighbors are'''

    def is_corner(self, row: int, col:int) -> bool: 
            '''Checks if the row and column provided are a corner or not'''
            if row == 0 and col == 0:
                return True
            elif row == 0 and col == self.width:
                return True
            elif row == self.height and col == 0:
                return True
            elif row == self.height and col == self.width:
                return True
            else:
                return False
    
    def get_cornor_nighbor(self, row: int, col: int) -> list[str]:
        '''locates all neighbors to a corner'''
        neighbors = []
        if row == 0 and col == 0:
            neighbors.append(self.board_matrix[row][col+1])
            neighbors.append(self.board_matrix[row+1][col])
            neighbors.append(self.board_matrix[row+1][col+1])
            return neighbors
        elif row == 0 and col == self.width:
            neighbors.append(self.board_matrix[row][self.width-1])
            neighbors.append(self.board_matrix[row+1][self.width-1])
            neighbors.append(self.board_matrix[row+1][self.width])
            return neighbors
        elif row == self.height and col == 0:
            neighbors.append(self.board_matrix[self.height][col+1])
            neighbors.append(self.board_matrix[self.height-1][col])
            neighbors.append(self.board_matrix[self.height-1][col+1])
            return neighbors
        elif row == self.height and col == self.width:
            neighbors.append(self.board_matrix[self.height][col-1])
            neighbors.append(self.board_matrix[self.height-1][col])
            neighbors.append(self.board_matrix[self.height-1][col-1])
            return neighbors
        else:
            return False        

    def is_edge(self, row: int, col: int) -> bool:
        '''Checks if the row and column provided is an edge or not'''
        if row == 0 or row == self.height or col == 0 or col == self.width:
            return True
        else:
            return False

    def get_edge_neighbor(self, row: int, col: int) -> list[str]:
        '''locates all neighbors to a cell on an edge'''
        neighbors = []
        #print('edge')
        if row == 0:
            neighbors.append(self.board_matrix[row][col-1])    
            neighbors.append(self.board_matrix[row][col+1])
            neighbors.append(self.board_matrix[row+1][col-1])
            neighbors.append(self.board_matrix[row+1][col])
            neighbors.append(self.board_matrix[row+1][col+1])      
            return neighbors
        elif row == self.height:
            neighbors.append(self.board_matrix[row][col-1])    
            neighbors.append(self.board_matrix[row][col+1])
            neighbors.append(self.board_matrix[row-1][col-1])
            neighbors.append(self.board_matrix[row-1][col])
            neighbors.append(self.board_matrix[row-1][col+1])
            return neighbors
        elif col == 0:
            neighbors.append(self.board_matrix[row-1][col])    
            neighbors.append(self.board_matrix[row-1][col+1])
            neighbors.append(self.board_matrix[row][col+1])
            neighbors.append(self.board_matrix[row+1][col+1])
            neighbors.append(self.board_matrix[row+1][col])
            return neighbors    
        elif col == self.width:
            neighbors.append(self.board_matrix[row-1][col])    
            neighbors.append(self.board_matrix[row-1][col-1])
            neighbors.append(self.board_matrix[row][col-1])
            neighbors.append(self.board_matrix[row+1][col-1])
            neighbors.append(self.board_matrix[row+1][col])
            return neighbors       

    def get_center_neighbor(self, row: int, col: int) -> list[str]:
        '''locates all neighbors to surrounded cell'''
        neighbors = []
        #print('center')
        neighbors.append(self.board_matrix[row-1][col-1])    
        neighbors.append(self.board_matrix[row-1][col])
        neighbors.append(self.board_matrix[row-1][col+1])
        neighbors.append(self.board_matrix[row][col-1])
        neighbors.append(self.board_matrix[row][col+1])
        neighbors.append(self.board_matrix[row+1][col-1])
        neighbors.append(self.board_matrix[row+1][col])
        neighbors.append(self.board_matrix[row+1][col+1])
        return neighbors


    def print_board(self) -> None:
        '''prints the board'''
        for row in range(self.height+1):
            for column in range(self.width+1):
                print(self.board_matrix[row][column], end = ' ')
            print('')

class Next_Generation_Mixin(Neighborhood_Mixin):
    '''where life cycle behavior lives'''   
    def life_cycle(self) -> None:
        '''life cycle runner for every cell'''
        #iterate through the board
        for row in range(len(self.board_matrix)):
            for col in range(len(self.board_matrix[0])):
                #I need to learn what kind of cell I am looking at to determine how to search for its neighbors

                #check if the current coordinates is a corner
                if self.is_corner(row, col):
                    self.find_state(self.get_cornor_nighbor(row, col), row, col)

                #check if current coordinate is an edge
                elif self.is_edge(row, col):
                    self.find_state(self.get_edge_neighbor(row, col), row, col)

                #by process of elimination the coordinate is completly surrounded
                else:
                    self.find_state(self.get_center_neighbor(row, col), row, col)

        #preps the board for the to begin the next generation
        self.board_matrix = copy.deepcopy(self.new_board_matrix)

    def find_state(self, neighbors: list[int], row: int, col: int) -> None:
        '''determins what should happen to a cell based on its neighbors'''
        #at this point I have learned what kind of cell I am looking at and have located all of its neighbors
        #now I need to figure out what happens to the cell based on its number of neighbors\

        #count the neighbors
        cell_count = 0
        for cell in neighbors:
            if cell == '■':
                cell_count += 1

        #survival
        if cell_count == 2 and self.board_matrix[row][col] == '■':
            self.new_board_matrix[row][col] = self.board_matrix[row][col]

        #survival/repopulation
        elif cell_count == 3:
            self.new_board_matrix[row][col] = '■'

        #underpopulation/overpopulation
        else:
            self.new_board_matrix[row][col] = '·'
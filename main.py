from random import random
MX = 16
MY = 7
MM = 12

class Game:
    def __init__(self, _MX, _MY, _MM):
        self.MX = _MX
        self.MY = _MY
        self.MM = _MM
        self.field = [[-1 for i in range(self.MX)] for i in range(self.MY)]
        self.mouse = (0,0)

        self.game()

    def game(self):
        is_end = 0
        self.field_gen()
        while not is_end:
            self.field_print()
            self.round(input())
            is_end = self.field_check()
            print('\n\n\n')
        self.field_print()
        if is_end == 1:
            input('YOU WIN')
        elif is_end == 2:
            input('YOU LOSE')
        else:
            input(f'ERROR INVALID END CODE "{is_end}"')

    def field_gen(self):
        mines = MM
        for y in range(self.MY):
            for x in range(self.MX):
                if mines/(self.MX*self.MY - (y*self.MX+x)) >= random():
                    mines -= 1
                    self.field[y][x] = -10
                    for _y, _x in [(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1),(1,0)]:
                        if x+_x in range(0,self.MX) and y+_y in range(0,self.MY):
                            if self.field[y+_y][x+_x] != -10:
                                self.field[y+_y][x+_x] -= 1

    def chr_print(self, n):
        if n == 0:
            return ' '
        if n in range(1,9):
            return str(n)
        if n == 9:
            return '*'
        if n < 0:
            return '!'
        return 'E'

    def field_print(self):
        for y in range(self.MY):
            for x in range(self.MX):
                if (x,y) == self.mouse:
                    print('\033[7m',end='')

                print(self.chr_print(self.field[y][x]),end='')

                if (x,y) == self.mouse:
                    print('\033[0m',end='')
            print('')

    def open(self, xy):
        if self.field[xy[1]][xy[0]] >= 0:
            return
        if self.field[xy[1]][xy[0]] == -1:
            self.field[xy[1]][xy[0]] = -1 - self.field[xy[1]][xy[0]]

            for _y, _x in [(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1),(1,0)]:
                if xy[0]+_x in range(0,self.MX) and xy[1]+_y in range(0,self.MY):
                    self.open((xy[0]+_x,xy[1]+_y))

            return
        self.field[xy[1]][xy[0]] = -1 - self.field[xy[1]][xy[0]]

    def round(self, inp):
        s=''
        if len(inp) > 0:
            s=inp[-1]
        if len(inp) > 1:
            self.round(inp[:-1])

        if s in ['w','a','s','d']:
            if s == 'w':
                self.mouse = (self.mouse[0], self.mouse[1]-1)
                return
            if s == 'a':
                self.mouse = (self.mouse[0]-1, self.mouse[1])
                return
            if s == 's':
                self.mouse = (self.mouse[0], self.mouse[1]+1)
                return
            if s == 'd':
                self.mouse = (self.mouse[0]+1, self.mouse[1])
                return
        else:
            self.open(self.mouse)

    def field_check(self):
        closed = 0
        for y in range(self.MY):
            for x in range(self.MX):
                if self.field[y][x] < 0:
                    closed += 1
                if self.field[y][x] == 9:
                    return 2

        return 0 if closed > self.MM else 1


game = Game(MX,MY,MM)

import random, time

class Maze():
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.startPoint = [1,0]
        self.grid = []
        self.generating = False
        self.canVisit = []

        for x in range(width):
            self.row = []
            for y in range(height):
                if x == 0 or x == width - 1 or y == 0 or y == height - 1 or x%2 == 0 or y%2 ==0:
                    self.row.append('#')
                else:
                    self.row.append('/')
                    self.canVisit.append([x,y])
            self.grid.append(self.row)

        self.canVisit.sort()

    def generate(self):
        self.generating = True
        self.pointer = [1, 1]
        self.visited = []
        while self.generating:
            self.checkList = []
            self.available = []
            self.grid[self.pointer[0]][self.pointer[1]] = " "
            if self.pointer not in self.visited:
                self.visited.append(self.pointer)
            self.stopCondition()

            try:
                if self.grid[self.pointer[0] + 2][self.pointer[1]] == "/":
                    self.available.append([self.pointer[0] + 2,self.pointer[1]])
            except:
                pass
            try:
                if self.grid[self.pointer[0]][self.pointer[1] + 2] == "/":
                    self.available.append([self.pointer[0],self.pointer[1] + 2])
            except:
                pass
            try:
                if self.grid[self.pointer[0] - 2][self.pointer[1]] == "/":
                    self.available.append([self.pointer[0] - 2,self.pointer[1]])
            except:
                pass

            try:
                if self.grid[self.pointer[0]][self.pointer[1] - 2] == "/":
                    self.available.append([self.pointer[0],self.pointer[1] - 2])
            except:
                pass

            if len(self.available) > 0:
                choice = random.choice(self.available)
                self.available.clear()
                self.grid[self.pointer[0]][self.pointer[1]] = " "
                if [self.pointer[0], self.pointer[1]] not in self.visited:
                    self.visited.append([self.pointer[0], self.pointer[1]])

                result = [b - a for a, b in zip(choice, self.pointer)]
                result = [abs(result[0]),abs(result[1])]
                wall_x = (self.pointer[0] + choice[0]) // 2
                wall_y = (self.pointer[1] + choice[1]) // 2
                self.grid[wall_x][wall_y] = " "
            else:
                choice = random.choice(self.visited)
            self.pointer = choice

        self.grid[self.startPoint[0]][self.startPoint[1]] = " "
        self.grid[self.width - 2][self.height -1] = " "

    def stopCondition(self):
        self.visited.sort()
        if self.visited == self.canVisit:
            self.generating = False


    def displayMaze(self):
        print('\n')
        print('\n'.join(' '.join(str(x) for x in row) for row in self.grid))

newMaze = Maze(1001,1001)
newMaze.generate()
newMaze.displayMaze()

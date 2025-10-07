import random, time
import sys

import pygame
from pygame.transform import scale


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

    def writeToFile(self):
        newFile = open("maze.txt", "w")
        for row in self.grid:
            for cell in row:
                if cell == " ":
                    newFile.write(str(0))
                elif cell == "#":
                    newFile.write(str(1))


    def displayMaze(self):
        print('\n')
        print('\n'.join(' '.join(str(x) for x in row) for row in self.grid))


class Screen():
    def __init__(self, width, height, scale):
        pygame.init()
        self.scale = scale
        self.width = width * self.scale
        self.height = height * self.scale
        self.screen = pygame.display.set_mode((self.height, self.width))
        pygame.display.set_caption('Maze')
        self.clock = pygame.time.Clock()
        self.surface = pygame.Surface((self.width, self.height))


    def runWindow(self):
        running = True
        self.display()
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

    def display(self):
        self.screen.fill((255,255,255))
        pointer = (0,0)
        index = 0
        file = open("maze.txt", "r")
        for row in file:
            for i in row:
                if i == "1":
                    self.surface.set_at(pointer,(0,0,0))
                elif i == "0":
                    self.surface.set_at(pointer,(255,255,255))
                if index % self.height == 0 and index != 0:
                    pointer = (pointer[0] + 1, 0)
                index += 1
                pointer = (pointer[0],pointer[1]+1)

                print(pointer)
        self.screen.blit(self.surface, (0, 0))


        pygame.display.flip()



newMaze = Maze(31,71)
newMaze.generate()
newMaze.displayMaze()
newMaze.writeToFile()

screen = Screen(newMaze.width,newMaze.height, 1)
screen.runWindow()
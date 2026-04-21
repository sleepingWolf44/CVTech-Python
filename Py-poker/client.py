import random
import pygame
import time

pygame.init()

screen_width = 1000
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("poker")
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((53, 101, 77))
    def num(Carddeck):
        i = []
        for x in Carddeck:
            x = x.replace('d', '')
            x = x.replace('h', '')
            x = x.replace('s', '')
            x = x.replace('c', '')
            i+=int(x)
        return i
    def suits(Carddeck):
        i = []
        for x in Carddeck:
            x = x.replace('1', '')
            x = x.replace('2', '')
            x = x.replace('3', '')
            x = x.replace('4', '')
            x = x.replace('5', '')
            x = x.replace('6', '')
            x = x.replace('7', '')
            x = x.replace('8', '')
            x = x.replace('9', '')
            x = x.replace('10', '')
            x = x.replace('A', '')
            x = x.replace('J', '')
            x = x.replace('K', '')
            x = x.replace('Q', '')
            i+=x
        return i
    card = suits(["c2","d2","h2","s2","c3","d3","h3","s3","c4","d4","h4","s4","c5","d5","h5","s5","c6","d6","h6","s6","c7","d7","h7","s7","c8","d8","h8","s8","c9","d9","h9","s9","c10","d10","h10","s10","cJ","dJ","hJ","sJ","cQ","dQ","hQ","sQ","cK","dK","hK","sK","cA","dA","hA","sA"])
    print(card)
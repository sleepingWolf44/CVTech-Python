import pygame
import random
import time
values = ["cherry", "bell", "bar", "seven", "lemon", "grape", "orange"]
weights = [15, 10, 20, 20, 20, 20, 10]
bet = 100
money = 1000
# activate the pygame library .
pygame.init()
X = 600
Y = 350

# create the display surface object
# of specific dimension..e(X, Y).
scrn = pygame.display.set_mode((X, Y))

# set the pygame window name
pygame.display.set_caption('slots')

# create a surface object, image is drawn on it.
# imp = pygame.image.load(card).convert()
scrn.fill((0, 0, 0))
# Using blit to copy content from one surface to other
# scrn.blit(imp, (0, 0))
def alert(strng,money, bet):
            time.sleep(1)
            scrn.fill((0))
            bigestfont = pygame.font.Font('freesansbold.ttf', 25)
            alert = bigestfont.render(strng, True, (255,255,255))
            ARect = alert.get_rect()
            ARect.center = (300,150)
            scrn.blit(alert, ARect)
            smallfont = pygame.font.Font('freesansbold.ttf', 24)
            pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(0, 300, 600, 200))
            mon = smallfont.render("money:", True, (0,0,0))
            moneyvar = smallfont.render(str(money), True, (0,0,0))
            MRect = mon.get_rect()
            MonRect = moneyvar.get_rect()
            MRect.center = (40,325)
            MonRect.center = (160,325)
            scrn.blit(mon, MRect)
            scrn.blit(moneyvar, MonRect)
            bets = smallfont.render("Bet:", True, (0,0,0))
            betvar = smallfont.render(str(bet), True, (0,0,0))
            BRect = mon.get_rect()
            betRect = moneyvar.get_rect()
            BRect.center = (500,325)
            betRect.center = (560,325)
            scrn.blit(bets, BRect)
            scrn.blit(betvar, betRect)
            pygame.display.update()
            time.sleep(2)
            update(money, bet)
def details(money,bet):
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(180, 0, 20, 300))
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(400, 0, 20, 300))
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(0, 100, 180, 2))
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(0, 200, 180, 2))
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(180, 100, 400, 2))
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(180, 200, 400, 2))
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(400, 100, 600, 2))
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(400, 200, 600, 2))
   smallfont = pygame.font.Font('freesansbold.ttf', 24)
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(0, 300, 600, 200))
   mon = smallfont.render("money:", True, (0,0,0))
   moneyvar = smallfont.render(str(money), True, (0,0,0))
   MRect = mon.get_rect()
   MonRect = moneyvar.get_rect()
   MRect.center = (40,325)
   MonRect.center = (160,325)
   scrn.blit(mon, MRect)
   scrn.blit(moneyvar, MonRect)
   bets = smallfont.render("Bet:", True, (0,0,0))
   betvar = smallfont.render(str(bet), True, (0,0,0))
   BRect = mon.get_rect()
   betRect = moneyvar.get_rect()
   BRect.center = (500,325)
   betRect.center = (560,325)
   scrn.blit(bets, BRect)
   scrn.blit(betvar, betRect)
   pygame.display.update()
def toprow():
   top = random.choices(values, weights=weights, k=3)
   location = 60
   for i in top:
      img = "C:/Users/kdeakins/Desktop/Py-slots/slotImg/" + i + ".png"
      imp = pygame.image.load(img).convert()
      if i == "bar":
         scrn.blit(imp, (location,10))
      else:
         scrn.blit(imp, (location,25))
      pygame.display.flip()
      pygame.display.update()
      location+=200
def update(money, bet):
   scrn.fill((0))
   details(money, bet)
   mid()
   toprow()
   bottomrow()
def mid():
   mid = random.choices(values, weights=weights, k=3)
   location = 60
   for i in mid:
      img = "C:/Users/kdeakins/Desktop/Py-slots/slotImg/" + i + ".png"
      imp = pygame.image.load(img).convert()
      if i == "bar":
         scrn.blit(imp, (location,110))
      else:
         scrn.blit(imp, (location,125))
      pygame.display.flip()
      pygame.display.update()
      location+=200
def bottomrow():
   bottom = random.choices(values, weights=weights, k=3)
   location = 60
   for i in bottom:
      img = "C:/Users/kdeakins/Desktop/Py-slots/slotImg/" + i + ".png"
      imp = pygame.image.load(img).convert()
      if i == "bar":
         scrn.blit(imp, (location,210))
      else:
         scrn.blit(imp, (location,225))
      pygame.display.flip()
      pygame.display.update()
      location+=200
def roll(result, money, bet):
   for i in range(500):
      update(money, bet)
   realmid(result, money, bet)
def changeinfo(money, bet):
   smallfont = pygame.font.Font('freesansbold.ttf', 24)
   pygame.draw.rect(scrn, (255, 255, 255), pygame.Rect(0, 300, 600, 200))
   mon = smallfont.render("money:", True, (0,0,0))
   moneyvar = smallfont.render(str(money), True, (0,0,0))
   MRect = mon.get_rect()
   MonRect = moneyvar.get_rect()
   MRect.center = (40,325)
   MonRect.center = (160,325)
   scrn.blit(mon, MRect)
   scrn.blit(moneyvar, MonRect)
   bets = smallfont.render("Bet:", True, (0,0,0))
   betvar = smallfont.render(str(bet), True, (0,0,0))
   BRect = mon.get_rect()
   betRect = moneyvar.get_rect()
   BRect.center = (500,325)
   betRect.center = (560,325)
   scrn.blit(bets, BRect)
   scrn.blit(betvar, betRect)
   pygame.display.update()
   
def realmid(result, money, bet):
   scrn.fill((0,0,0))
   details(money, bet)
   toprow()
   bottomrow()
   location = 60
   for i in result:
      img = "C:/Users/kdeakins/Desktop/Py-slots/slotImg/" + i + ".png"
      imp = pygame.image.load(img).convert()
      scrn.blit(imp, (location,125))
      pygame.display.flip()
      pygame.display.update()
      location+=200

update(money, bet)
pygame.display.flip()
status = True
while (status):
    if bet>money:
      bet=money
      changeinfo(money, bet)
    elif money ==0:
       alert("Bankrupt",money, bet)
       exit()
    for event in pygame.event.get():
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_UP:
           if bet<money:
            bet+=50
            changeinfo(money, bet)
        if event.key == pygame.K_DOWN:
           if bet>0:
            bet-=50
            changeinfo(money, bet)
        if event.key == pygame.K_RIGHT:
            bet = money
            changeinfo(money, bet) 
        if event.key == pygame.K_LEFT:
            bet = 0
            changeinfo(money, bet)    
        if event.key == pygame.K_SPACE:
          results = random.choices(values, weights=weights, k=3)
          roll(results,money, bet)
          Ocount = 0
          Lcount = 0
          Ccount = 0
          Bcount = 0
          Scount = 0
          Gcount = 0
          Barcount = 0
          for i in results:
              if i == "orange":
                Ocount+=1
              if i == "lemon":
                Lcount+=1
              if i == "cherry":
                Ccount+=1
              if i == "bell":
                Bcount+=1
              if i == "seven":
                Scount+=1
              if i == "bar":
                Barcount+=1
              if i == "grape":
                Gcount+=1
          if Bcount == 3:
             money +=bet*10
             alert("x10",money, bet)
          elif Barcount == 3:
             money +=bet*20
             alert("x20",money, bet)
          elif Scount == 3:
             money +=bet*30
             alert("x30",money, bet)
          elif Lcount == 3:
             money +=bet*40
             alert("x40!",money, bet)
          elif Gcount == 3:
             money +=bet*60
             alert("x60!",money, bet)
          elif Ocount == 3:
             money +=bet*100
             alert("x100!!",money, bet)
          elif Ccount == 3:
             money +=bet*10
             alert("x10",money, bet)
          elif Ccount == 2:
             money +=bet*5
             alert("x5",money, bet)
          elif Ccount == 1:
             money += bet*2
             alert("x2",money, bet)
          else:
             money -= bet
             alert("you lose",money, bet)
      if event.type == pygame.QUIT:
          status = False

# deactivates the pygame library
pygame.quit()
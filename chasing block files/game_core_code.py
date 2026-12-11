import pygame 
import random 

pygame.init()

#setting my window where my game gonna run 
screen = pygame.display.set_mode((800,600))

#this line of code , just create virtual clock
clock = pygame.time.Clock()

#from this i can change the name of game :->
pygame.display.set_caption("Chase Game :->")

#from this i can set icon of my game , ohhhh yeah
icon = pygame.image.load("icon.png")
pygame.display.set_icon(icon)

##------------------------------------------##
#frome this i will add a enemy_object , it ake that png from same folder where this code file  is saved
enemy_object = pygame.image.load("enemy_object.png").convert_alpha()
size = 20


#position of my enemy_object 
x,y = 400 , 300

#current direction of my enemy_object
vx , vy = 0,0
timer = 0


##-------------------------------------------##

'''**------------------------------**'''

#frome this i will add a player , it ake that png from same folder where this code file  is saved
player = pygame.image.load("player.png").convert_alpha()

#position of my player
x1,y1 = 100 , 100

#player speed
player_speed = 3



'''**---------------------------------**'''

#$$-----------SCORE-BOARD---------------$$#
score = 0
font = pygame.font.Font("Silkscreen-Bold.ttf",24)
point_sound = pygame.mixer.Sound("poop_coin.wav")
hundreath_point = pygame.mixer.Sound("100n_point.wav")

#$$-------------------------------------$$#

#%%----------------DANGER---------%%#
danger = pygame.image.load("danger.png").convert_alpha()
dx2 , dy2 = 600 , 400
dvx , dvy = 0 , 0
danger_timer = 0

#%%-------------------------------%%#
#this code will help me to store best score , in case something fking thing happen , it will automatically put best score best score  = 0

try :
    with open ("best_score.txt","r") as f:
        best_score = int(f.read())

except :
    best_score = 0

##___________________MAIN~CODE___________________##

baby_run = True
game_over = False
game_over_sound_effect = 0
game_over_sound = pygame.mixer.Sound("Game _over_sound.ogg")
while baby_run == True :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            baby_run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                baby_run = False
            if event.key == pygame.K_r and game_over:
            # reset everything to the starting values
                score = 0
                x, y = 400, 300
                vx, vy = 0, 0
                timer = 0
                x1, y1 = 100, 100
                dx2, dy2 = 600, 400
                dvx, dvy = 0, 0
                danger_timer = 0
                game_over = False
                game_over_sound_effect = 0

    if not game_over:

#--------------------------------------------------
        timer += 1
        if timer >= 20:
            vx = random.choice([-4,0,4])
            vy = random.choice([-4,0,4])
            timer =0

        x += vx
        y += vy

        x = max(0,min(x,800 - size ))
        y = max(0,min(y,600 - size ))

#------------------------------------------------------

        danger_timer +=1
        if danger_timer >=21:
            dvx = random.choice([-5,0,5])
            dvy = random.choice([-5,0,5])
            danger_timer = 0

        dx2 += dvx
        dy2 += dvy

        dx2 = max(0,min(dx2,800-size))
        dy2 = max(0,min(dy2,600-size))


#-----------------------------------------------------------
     

    #player movment 
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            x1-= player_speed
        if keys[pygame. K_RIGHT] or keys[ pygame.K_d]:
            x1+=player_speed
        if keys[pygame.K_UP ]or keys[ pygame.K_w]:
            y1-=player_speed
        if keys[pygame.K_DOWN ]or keys [pygame.K_s]:
            y1+=player_speed
    
        x1 = max(0,min(x1,800-size))
        y1 = max(0,min(y1,600-size))


    #for enemy_object
        screen.fill((20, 20, 30))      #  paint the whole window dark blue-grey
        screen.blit(enemy_object, (x, y))      #  draw the face at its current position


    #for player 
        screen.blit(player, (x1, y1))      #  draw the face at its current position

    #for danger
        screen.blit(danger ,(dx2,dy2))

    #score
        score_text = font.render("Score: " + str(score),True,(255,255,255))
        screen.blit(score_text,(10,10))
        best_score_txt = font.render(f"Best Score : {best_score}",True,(255,255,255))
        screen.blit(best_score_txt,(500,10))

    #imagnery reactangle around png
        player_rect = pygame.Rect(x1,y1,size,size)

    #imagnery reactangle around png
        enemy_object_rect = pygame.Rect(x,y,size,size)

    #imagnery rectangle for danger 
        danger_rect = pygame.Rect(dx2,dy2,size,size)
        if player_rect.colliderect(danger_rect):
            game_over = True

        if player_rect.colliderect(enemy_object_rect):
            score += 1
            point_sound.play()
            if score%100 == 0 :
                hundreath_point.play() 
            x=random.randint(0,800-size) #teleport enemy
            y=random.randint(0,600-size)


    if game_over:
        over_text = font.render("GAME OVER",True,(255,80,80))
        final_score = font.render(f"Score : {score}",True,(255,255,255))
        screen.blit(over_text,(330,250))
        screen.blit(final_score,(330,320))
        if game_over_sound_effect == 0:
            game_over_sound.play()
            game_over_sound_effect = 1

            if score > best_score :
                best_score = score
                with open("best_score.txt","w") as f:
                    f.write(str(best_score))


    pygame.display.flip()          #  show the fi,nished frame on the screen
    
    


    #fps and speed decider 
    clock.tick(60)

pygame.quit()

import pygame 
import random 

pygame.init()

#setting my window where my game gonna run 
HUD = 40
screen = pygame.display.set_mode((800,600 + HUD))
play_area = pygame.Rect(0,HUD,800,600)

#this line of code , just create virtual clock
clock = pygame.time.Clock()

#from this i can change the name of game :->
pygame.display.set_caption("Chasing Block :->")

#from this i can set icon of my game , ohhhh yeah
icon = pygame.image.load("icon.png")
pygame.display.set_icon(icon)

##------------------------------------------##
#frome this i will add a enemy_object , it ake that png from same folder where this code file  is saved
enemy_object = pygame.image.load("enemy_object.png").convert_alpha()
size = 20


#position of my enemy_object 
x,y = 400 , 300+HUD

#current direction of my enemy_object
vx , vy = 0,0
timer = 0


##-------------------------------------------##

'''**------------------------------**'''

#frome this i will add a player , it ake that png from same folder where this code file  is saved
player = pygame.image.load("player.png").convert_alpha()

#position of my player
x1,y1 = 100 , 100+HUD

#player speed
player_speed = 3

'''**---------------------------------**'''

#**-------------------HISTORY-----------------------**#

with open("history.txt","a+") as f:
    f.seek(0)
    history = f.read().splitlines()[-10:]




#**-------------------------------------------------**#

#$$-----------SCORE-BOARD---------------$$#
score = 0
font = pygame.font.Font("Silkscreen-Bold.ttf",24)
point_sound = pygame.mixer.Sound("poop_coin.ogg")
hundreath_point = pygame.mixer.Sound("100n_point.ogg")

#$$-------------------------------------$$#

#%%----------------DANGER---------%%#
danger = pygame.image.load("danger.png").convert_alpha()
dx2 , dy2 = 600 , 400+HUD
dvx , dvy = 0 , 0
danger_timer = 0
speed_multiplyer = 1

#%%-------------------------------%%#
#this code will help me to store best score , in case something fking thing happen , it will automatically put best score best score  = 0

try :
    with open ("best_score.txt","r") as f:
        best_score = int(f.read())

except :
    best_score = 0

#%%---------------------------%%#
#below code will help in pause menu 
paused  = False
frozen_frame = None
resume_button = pygame.Rect(300,240,200,60)
quit_button = pygame.Rect(300,320,200,60)

##___________________MAIN~CODE___________________##

baby_run = True
game_over = False
game_started = False
start_button = pygame.Rect(300,260,200,60)
menu_quit_button = pygame.Rect(300 , 340 , 200,60)
small_font = pygame.font.Font("Silkscreen-Bold.ttf",14)
big_font = pygame.font.Font("Silkscreen-Bold.ttf",52)
menu_clik_sound = pygame.mixer.Sound("menu_click_sound.ogg")
game_over_sound_effect = 0
game_over_sound = pygame.mixer.Sound("Game _over_sound.ogg")

play_time = 0
dt = 0

show_history = False
history_icon = pygame.image.load("history_icon.png").convert_alpha()
history_button = history_icon.get_rect(topright=(780,20))
back_icon = pygame.image.load("back_icon.png").convert_alpha()
back_button = back_icon.get_rect(topleft=(20,20))

while baby_run == True :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            baby_run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE :
                menu_clik_sound.play()
                if not game_started:
                    if show_history:
                        show_history = False
                    else:
                        baby_run = False
                elif not game_over:
                    paused = not paused
                    if paused :
                        frozen_frame = screen.copy()
                    #i can add here music command to stop it in future
                #else :
                    #i cam add here music command to not stop it in future
                
            if event.key in (pygame.K_SPACE , pygame.K_RETURN )and not game_started and not show_history:
                game_started = True
                menu_clik_sound.play()

            if event.key == pygame.K_r and game_over:
                        # reset everything to the starting values
                score = 0
                x, y = 400, 300+HUD
                vx, vy = 0, 0
                timer = 0
                x1, y1 = 100, 100+HUD
                dx2, dy2 = 600, 400+HUD
                dvx, dvy = 0, 0
                danger_timer = 0
                game_over = False
                game_over_sound_effect = 0
                speed_multiplyer = 1
                play_time = 0
                

        if event.type == pygame.MOUSEBUTTONDOWN and not game_started:
            if show_history:
                if back_button.collidepoint(event.pos):
                    show_history = False
                    menu_clik_sound.play()

            elif history_button.collidepoint(pygame.mouse.get_pos()):
                show_history = True
                menu_clik_sound.play()
            elif start_button.collidepoint(event.pos):
                game_started = True
                menu_clik_sound.play()
            elif menu_quit_button.collidepoint(event.pos):
                baby_run = False
                menu_clik_sound.play()
            

        if event.type == pygame.MOUSEBUTTONDOWN and paused:
            if resume_button.collidepoint(event.pos):
                paused = False
                menu_clik_sound.play()
                #music unpause()

            elif quit_button.collidepoint(event.pos):
                baby_run = False
                menu_clik_sound.play()

            

            
    if not game_started and show_history:
        screen.fill((20,21,30))
        for i,row in enumerate(reversed(history)):
            s,m,sec = row.split("\t")
            line = f"{i+1}.    {s} pts {int(m):02}:{int(sec):02}"
            text = font.render(line,True,(255,255,255))
            screen.blit(text,text.get_rect(center=(400,140+i*38)))

        screen.blit(back_icon,back_button)
        

    elif not game_started:
        screen.fill((20,21,30))

        title = big_font.render("CHASING BLOCK",True,(100,200,1))
        screen.blit(title , title.get_rect(center = (400,100)))

        best_txt = font.render(f"Best Score : {best_score}",True,(255,215,1))
        screen.blit(best_txt , best_txt.get_rect(center = (400,210))) 

        mouse = pygame.mouse.get_pos()
        for button , label in ((start_button,"START"),(menu_quit_button,"QUIT")):
            color = (80 , 200 , 120) if button.collidepoint(mouse) else (50,150,90)
            pygame.draw.rect(screen,color,button)
            text = font.render(label,True , (255,255,255))
            screen.blit(text,text.get_rect(center = button.center))

        hint = small_font.render(f"Arrow Keys / WASD to move - ESC to pause {"\n"}          Enjoy The Game Brother :-) {"\n"}        Also Plz Give advice also , plz",True,(161,161,178))
        screen.blit(hint,hint.get_rect(center = (400,450)))

        screen.blit(history_icon,history_button)
               
    elif paused:
        screen.blit(frozen_frame , (0,0))

        overlay = pygame.Surface((800,600+HUD))
        overlay.set_alpha(150)
        overlay.fill((0,0,1))
        screen.blit(overlay,(0,0))

        title = font.render("PAUSED",True , (255,255,254))
        screen.blit(title,title.get_rect(center=(400,180)))

        mouse = pygame.mouse.get_pos()
        for button,label in ((resume_button , "RESUME"),(quit_button , "QUIT")):
            color = (80,200,120) if button.collidepoint(mouse) else (50,150,90)
            pygame.draw.rect(screen,color,button)
            text = font.render(label,True,(255,255,255))
            screen.blit(text,text.get_rect(center = button.center))
    
    elif not game_over:
        play_time += dt
#--------------------------------------------------
        timer += 1
        if timer >= 20:
            vx = random.choice([-4,0,4])
            vy = random.choice([-4,0,4])
            timer =0

        x += vx
        y += vy

        x = max(0,min(x,800 - size ))
        y = max(HUD,min(y,HUD+600 - size ))

#------------------------------------------------------

        danger_timer +=1
        if danger_timer >=21:
            dvx = random.choice([(-5)*speed_multiplyer,0,(5)*speed_multiplyer])
            dvy = random.choice([(-5)*speed_multiplyer,0,(5)*speed_multiplyer])
            danger_timer = 0

        dx2 += dvx  
        dy2 += dvy

        dx2 = max(0,min(dx2,800-size))
        dy2 = max(HUD,min(dy2,HUD+600-size))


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
        y1 = max(HUD,min(y1,HUD+600-size))
        screen.fill((20, 20, 30)) 
        pygame.draw.rect(screen,(45,45,70),(0,0,800,HUD))
    #for enemy_object
             #  paint the whole window dark blue-grey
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
        minutes , seconds = divmod(int(play_time),60)
        time_text = font.render(f"{minutes:02}:{seconds:02}",True,(255,255,255))
        screen.blit(time_text,time_text.get_rect(center = (350,HUD//2 + 5)))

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
            if score % 11 == 0 and speed_multiplyer < 2.2 :
                speed_multiplyer = speed_multiplyer + 0.1
            x=random.randint(0,800-size) #teleport enemy
            y=random.randint(HUD,HUD+600-size)


    if game_over:
        over_text = font.render("GAME OVER",True,(255,80,80))
        final_score = font.render(f"Score : {score}",True,(255,255,255))
        hint_1 = font.render("Press R to Try Again",True,(100,100,100))
        screen.blit(hint_1,(265,400))
        screen.blit(over_text,(330,250))
        screen.blit(final_score,(330,320))

        
        if game_over_sound_effect == 0:
            game_over_sound.play()
            game_over_sound_effect = 1

            history.append(f"{score}\t{minutes}\t{seconds}")
            history = history[-10:]
            with open("history.txt","w") as f:
                f.write("\n".join(history))

            if score > best_score :
                best_score = score
                with open("best_score.txt","w") as f:
                    f.write(str(best_score))

    
    pygame.display.flip()          #  show the fi,nished frame on the screen
    
    


    #fps and speed decider 
    dt = clock.tick(60)/1000

pygame.quit()

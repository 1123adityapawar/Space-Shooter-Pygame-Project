import pygame
import sys

def start_screen(screen, screen_h, screen_w, GAME_LEFT, GAME_RIGHT, bkg, font):
    menu_exit = False
    blink_interval = 750 #every 0.75sec
    last_blinked = 0
    text_visible = True
    

    while not menu_exit :

        current_time = pygame.time.get_ticks()

        for event in pygame.event.get() :
            if event.type == pygame.QUIT :
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN :
                if event.key == pygame.K_RETURN : # K_RETURN stands for Enter key on KB
                    menu_exit = True


        screen.blit(bkg, (GAME_LEFT,0))

        display_text = font.render("Press ENTER To START", True, "white")
        text_x = (GAME_LEFT+GAME_RIGHT)//2 - display_text.get_width()//2 #centers the text horizontally
        text_y = screen_h//2 #centers the text vertically

        #FOR TEXT BLINKING
        if (current_time - last_blinked >= blink_interval) :
            text_visible = not text_visible
            last_blinked = current_time

        if text_visible : 
            display_text.set_alpha(255)
        else : 
            display_text.set_alpha(0)

        screen.blit(display_text, (text_x,text_y))

        pygame.display.flip()



def game_over_screen(screen, screen_h, screen_w, GAME_LEFT, GAME_RIGHT, bkg, font, score):
    menu_exit = False

    blink_interval = 750 #every 0.75sec
    last_blinked = 0
    text_visible = True

    while not menu_exit :

        current_time = pygame.time.get_ticks()

        for event in pygame.event.get() :
            if event.type == pygame.QUIT :
                pygame.quit()
                sys.exit()
        
            if event.type == pygame.KEYDOWN :
                if event.key == pygame.K_RETURN : # K_RETURN stands for Enter key on KB
                    menu_exit = True

        screen.fill((0,0,0))
        screen.blit(bkg, (GAME_LEFT,0))
        
        display_text1 = font.render("GAME OVER", True, "red")
        text1_x = (GAME_LEFT+GAME_RIGHT)//2 - display_text1.get_width()//2 #centers the text horizontally
        text1_y = int(screen_h*0.45) # 45% of game screen height

        display_text2 = font.render(f"Score : {score}", True, "white")
        text2_x = (GAME_LEFT+GAME_RIGHT)//2 - display_text2.get_width()//2
        text2_y = text1_y + display_text1.get_height() + (display_text1.get_height()//2)

        display_text3 = font.render("Press ENTER To RESTART", True, "white")
        text3_x = (GAME_LEFT+GAME_RIGHT)//2 - display_text3.get_width()//2
        text3_y = text2_y + display_text2.get_height() + (display_text1.get_height()//2)

        if (current_time - last_blinked >= blink_interval) : #Blinking for Press ENTER To RESTART line
            text_visible = not text_visible
            last_blinked = current_time
        
        if text_visible : 
            display_text3.set_alpha(255)
        else : 
            display_text3.set_alpha(0)

        screen.blit(display_text1, (text1_x, text1_y))        
        screen.blit(display_text2, (text2_x, text2_y))        
        screen.blit(display_text3, (text3_x, text3_y))     

        pygame.display.flip()   
        
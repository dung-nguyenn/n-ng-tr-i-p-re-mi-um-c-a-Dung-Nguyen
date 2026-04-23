import pygame
import sys

def show_intro(width, height, screen, clock, bg):
    """Hiển thị màn hình mở đầu"""
    
    # Font cho title
    title_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 60)
    subtitle_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 40)
    btn_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 36)
    
    waiting = True
    
    while waiting:
        screen.blit(bg, (0, 0))
        
        # Vẽ semi-transparent overlay
        overlay = pygame.Surface((width, height))
        overlay.set_alpha(50)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Vẽ title
        title = title_font.render("SKY DEFENDER: AGRI WAR", True, (255, 215, 0))
        title_shadow = title_font.render("SKY DEFENDER: AGRI WAR", True, (100, 50, 0))
        screen.blit(title_shadow, (width//2 - title.get_width()//2 + 3, height//2 - 150 + 3))
        screen.blit(title, (width//2 - title.get_width()//2, height//2 - 150))
        
        # Vẽ nút Play
        play_btn_width = 200
        play_btn_height = 80
        play_btn_x = width//2 - play_btn_width//2
        play_btn_y = height//2 + 50
        
        # Draw button background
        pygame.draw.rect(screen, (180, 140, 70), (play_btn_x - 5, play_btn_y - 5, play_btn_width + 10, play_btn_height + 10))
        pygame.draw.rect(screen, (220, 180, 100), (play_btn_x, play_btn_y, play_btn_width, play_btn_height))
        pygame.draw.rect(screen, (255, 255, 200), (play_btn_x, play_btn_y, play_btn_width, play_btn_height), 3)
        
        # Draw button text
        play_text = btn_font.render("PLAY", True, (50, 20, 0))
        screen.blit(play_text, (play_btn_x + play_btn_width//2 - play_text.get_width()//2, 
                                play_btn_y + play_btn_height//2 - play_text.get_height()//2))
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                
                # Check if clicked on play button
                if (play_btn_x < mx < play_btn_x + play_btn_width and 
                    play_btn_y < my < play_btn_y + play_btn_height):
                    waiting = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    waiting = False
        
        pygame.display.flip()
        clock.tick(60)

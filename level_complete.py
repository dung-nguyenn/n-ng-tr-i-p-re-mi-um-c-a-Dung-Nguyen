import pygame
import sys

def show_level_complete(width, height, screen, clock, bg, level_num, final_score, target_score):
    """Hiển thị màn hình qua màn"""
    
    title_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 80)
    text_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 40)
    small_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 32)
    
    waiting = True
    start_time = pygame.time.get_ticks()
    
    while waiting:
        screen.blit(bg, (0, 0))
        
        # Overlay
        overlay = pygame.Surface((width, height))
        overlay.set_alpha(100)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Animation - fade in/out
        elapsed = (pygame.time.get_ticks() - start_time) / 1000.0
        alpha = int(255 * abs(1 - (elapsed % 2) / 2))
        
        # Title
        title = title_font.render("QUA MÀN!", True, (0, 255, 100))
        title.set_alpha(alpha)
        screen.blit(title, (width//2 - title.get_width()//2, height//2 - 150))
        
        # Score info
        score_text = text_font.render(f"Điểm của bạn: {final_score}/{target_score}", True, (255, 255, 100))
        screen.blit(score_text, (width//2 - score_text.get_width()//2, height//2 + 20))
        
        # Next level
        if level_num < 3:
            next_text = small_font.render(f"Sắp vào MÀN {level_num + 1}...", True, (200, 200, 255))
            screen.blit(next_text, (width//2 - next_text.get_width()//2, height//2 + 100))
        else:
            end_text = small_font.render("Chúc mừng bạn hoàn thành tất cả màn!", True, (255, 100, 100))
            screen.blit(end_text, (width//2 - end_text.get_width()//2, height//2 + 100))
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                if elapsed > 2:  # Phải đợi 2 giây
                    waiting = False
        
        pygame.display.flip()
        clock.tick(60)

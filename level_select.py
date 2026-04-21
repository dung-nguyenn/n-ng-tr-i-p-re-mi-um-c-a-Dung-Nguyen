import pygame
import sys

def show_level_select(width, height, screen, clock, bg, font):
    """Hiển thị màn hình chọn level"""
    
    title_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 60)
    level_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 32)
    
    # Các level
    levels = [
        {"id": 1, "target": 100, "time": 120, "name": "MÀN 1"},
        {"id": 2, "target": 200, "time": 180, "name": "MÀN 2"},
        {"id": 3, "target": 300, "time": 240, "name": "MÀN 3"},
    ]
    
    selected_level = 1
    
    waiting = True
    
    while waiting:
        screen.blit(bg, (0, 0))
        
        # Overlay
        overlay = pygame.Surface((width, height))
        overlay.set_alpha(80)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Title
        title = title_font.render("CHỌN MÀN", True, (255, 255, 255))
        screen.blit(title, (width//2 - title.get_width()//2, 40))
        
        # Tổng điểm
        score_text = level_font.render("Tổng điểm", True, (255, 255, 200))
        score_value = level_font.render("0", True, (255, 215, 0))
        screen.blit(score_text, (50, 150))
        screen.blit(score_value, (50, 210))
        
        # Draw levels
        btn_width = 120
        btn_height = 100
        start_x = 250
        start_y = 150
        spacing = 150
        
        for i, level in enumerate(levels):
            x = start_x + i * spacing
            y = start_y
            
            # Button background
            color = (100, 150, 255) if level["id"] == selected_level else (70, 100, 150)
            pygame.draw.rect(screen, color, (x, y, btn_width, btn_height))
            pygame.draw.rect(screen, (255, 255, 255), (x, y, btn_width, btn_height), 2)
            
            # Level text
            level_text = level_font.render(f"{level['id']:02d}", True, (255, 255, 100))
            screen.blit(level_text, (x + btn_width//2 - level_text.get_width()//2, y + 20))
            
            # Target
            target_text = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 18).render(f"Mục tiêu: {level['target']}", True, (200, 200, 200))
            screen.blit(target_text, (x + 10, y + 60))
        

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                
                # Check level buttons
                for i, level in enumerate(levels):
                    x = start_x + i * spacing
                    if x < mx < x + btn_width and start_y < my < start_y + btn_height:
                        selected_level = level["id"]
                
                # Check if double clicked to play
                if event.button == 1:  # Left click
                    for i, level in enumerate(levels):
                        x = start_x + i * spacing
                        if x < mx < x + btn_width and start_y < my < start_y + btn_height:
                            waiting = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    waiting = False
        
        pygame.display.flip()
        clock.tick(60)
    
    # Return selected level info
    for level in levels:
        if level["id"] == selected_level:
            return level
    
    return levels[0]

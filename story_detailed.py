import pygame
import sys

def show_story_detailed(width, height, screen, clock, bg, gun_img):
    """Hiển thị cốt truyện chi tiết"""
    
    title_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 50)
    text_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 28)
    small_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 24)
    
    story_lines = [
        "🌊 CỐT TRUYỆN",
        "",
        "Đại dương từng rất yên bình…",
        "Cho đến khi một nguồn năng lượng bí ẩn xuất hiện,",
        "khiến các sinh vật biển trở nên hung dữ",
        "và mất kiểm soát.",
        "",
        "Bạn là thợ săn được chọn,",
        "mang theo khẩu súng năng lượng để tiêu diệt",
        "những sinh vật bị biến đổi",
        "và khôi phục lại sự cân bằng cho biển cả.",
        "",
        "Hãy chiến đấu, thu thập sức mạnh…",
        "và đối mặt với sinh vật trùm",
        "đang ẩn sâu dưới đáy đại dương.",
        "",
        "👉 Nhấn SPACE để bắt đầu hành trình!"
    ]
    
    waiting = True
    
    while waiting:
        screen.blit(bg, (0, 0))
        
        # Overlay
        overlay = pygame.Surface((width, height))
        overlay.set_alpha(120)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Vẽ text
        y_offset = 40
        for i, line in enumerate(story_lines):
            if line.startswith("🌊"):  # Title
                text_surface = title_font.render(line, True, (0, 200, 255))
                screen.blit(text_surface, (width//2 - text_surface.get_width()//2, y_offset))
                y_offset += 70
            elif line.startswith("👉"):  # Instruction
                text_surface = small_font.render(line, True, (255, 255, 100))
                screen.blit(text_surface, (width//2 - text_surface.get_width()//2, y_offset))
                y_offset += 50
            elif line == "":
                y_offset += 30
            else:
                text_surface = text_font.render(line, True, (255, 255, 255))
                screen.blit(text_surface, (width//2 - text_surface.get_width()//2, y_offset))
                y_offset += 40
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    waiting = False
        
        pygame.display.flip()
        clock.tick(60)
    
    # Hiển thị súng và dòng chữ trước khi vào game
    show_gun_screen(width, height, screen, clock, bg, gun_img)

def show_gun_screen(width, height, screen, clock, bg, gun_img):
    """Hiển thị súng và dòng chữ trước khi vào game"""
    
    gun_font = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 36)
    message_font = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 28)
    
    gun_screen_time = 0
    
    while gun_screen_time < 240:  # 4 giây @ 60fps
        screen.blit(bg, (0, 0))
        
        # Overlay
        overlay = pygame.Surface((width, height))
        overlay.set_alpha(100)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Vẽ súng ở giữa
        screen.blit(gun_img, (width//2 - gun_img.get_width()//2, height//2 - gun_img.get_height()//2 - 50))
        
        # Dòng chữ
        message = "Sẽ có những con cá phải trả giá..."
        message_surface = message_font.render(message, True, (255, 100, 0))
        screen.blit(message_surface, (width//2 - message_surface.get_width()//2, height//2 + 100))
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        pygame.display.flip()
        clock.tick(60)
        gun_screen_time += 1

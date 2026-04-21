import pygame
import sys

def show_story(width, height, screen, clock, bg):
    """Hiển thị cốt truyện chi tiết (có thể bỏ qua bằng SPACE hoặc click)"""
    
    # Font cho tiêu đề cốt truyện (sử dụng font file hỗ trợ Việt)
    title_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 48)
    text_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 24)
    small_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 20)
    
    # Cốt truyện chi tiết
    story_text = [
        "🌊 CỐT TRUYỆN",
        "",
        "Đại dương từng rất yên bình…",
        "",
        "Cho đến khi một nguồn năng lượng bí ẩn xuất hiện,",
        "khiến các sinh vật biển trở nên hung dữ",
        "và mất kiểm soát.",
        "",
        "Bạn là thợ săn được chọn, mang theo",
        "khẩu súng năng lượng để tiêu diệt những sinh vật",
        "bị biến đổi và khôi phục lại sự cân bằng cho biển cả.",
        "",
        "Hãy chiến đấu, thu thập sức mạnh…",
        "và đối mặt với sinh vật trùm",
        "đang ẩn sâu dưới đáy đại dương.",
        "",
        "👉 Nhấn để bắt đầu hành trình!"
    ]
    
    waiting = True
    
    while waiting:
        screen.blit(bg, (0, 0))
        
        # Vẽ overlay
        overlay = pygame.Surface((width, height))
        overlay.set_alpha(120)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Vẽ text cốt truyện
        y_offset = height // 2 - len(story_text) * 22
        for i, line in enumerate(story_text):
            if i == 0:  # Title "🌊 CỐT TRUYỆN"
                text_surface = title_font.render(line, True, (0, 150, 255))
                screen.blit(text_surface, (width//2 - text_surface.get_width()//2, y_offset))
            elif line:  # Story text
                text_surface = text_font.render(line, True, (200, 240, 255))
                screen.blit(text_surface, (width//2 - text_surface.get_width()//2, y_offset))
            
            y_offset += 45
        
        # Vẽ "Press SPACE to continue"
        space_text = small_font.render("Nhấn SPACE để tiếp tục →", True, (255, 255, 100))
        screen.blit(space_text, (width//2 - space_text.get_width()//2, height - 50))
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                waiting = False
        
        pygame.display.flip()
        clock.tick(60)
    
    # Hiển thị súng và dòng chữ "sẽ có những con cá phải trả gió..."
    show_gun_transition(width, height, screen, clock, bg)


def show_gun_transition(width, height, screen, clock, bg):
    """Hiển thị súng và transition text trước khi vào game"""
    
    gun_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 32)
    transition_text = "Sẽ có những con cá phải trả gió..."
    
    # Load gun image
    gun_img = pygame.image.load("TaiNguyen/sung.png")
    gun_img = pygame.transform.scale(gun_img, (150, 150))
    
    show_transition = True
    transition_time = 0
    max_transition_time = 180  # 3 giây (60 FPS * 3)
    
    while show_transition and transition_time < max_transition_time:
        clock.tick(60)
        transition_time += 1
        
        screen.blit(bg, (0, 0))
        
        # Overlay
        overlay = pygame.Surface((width, height))
        overlay.set_alpha(100)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        # Vẽ súng ở giữa
        gun_rect = gun_img.get_rect(center=(width//2, height//2 - 50))
        screen.blit(gun_img, gun_rect)
        
        # Vẽ text
        text_surface = gun_font.render(transition_text, True, (255, 100, 0))
        screen.blit(text_surface, (width//2 - text_surface.get_width()//2, height//2 + 100))
        
        # Skip text
        skip_text = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 18).render("(Nhấn SPACE hoặc click để bỏ qua)", True, (200, 200, 200))
        screen.blit(skip_text, (width//2 - skip_text.get_width()//2, height - 40))
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                show_transition = False
        
        pygame.display.flip()

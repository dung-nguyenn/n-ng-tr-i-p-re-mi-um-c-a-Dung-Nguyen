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
        "� CỐT TRUYỆN",
        "",
        "Trong một tương lai gần, các nông trại trên khắp thế giới",
        "bị tàn phá bởi những loài côn trùng đột biến như ong sát thủ",
        "và sâu hại khổng lồ.",
        "",
        "Trước nguy cơ mất trắng mùa màng, một kỹ sư trẻ",
        "đã chế tạo ra một chiếc drone chiến đấu để bảo vệ",
        "nông trại của mình.",
        "",
        "Từ trên không, người chơi điều khiển máy bay tiêu diệt",
        "từng đợt côn trùng tấn công, bảo vệ cây trồng",
        "và thu thập tài nguyên để nâng cấp vũ khí.",
        "",
        "Càng tiến sâu, người chơi phát hiện ra nguyên nhân",
        "của thảm họa không chỉ là tự nhiên mà còn liên quan",
        "đến một loại virus sinh học bí ẩn.",
        "",
        "Để cứu lấy nông trại và ngăn chặn thảm họa lan rộng,",
        "bạn phải chiến đấu qua nhiều đợt tấn công",
        "và cuối cùng đối đầu với 'Nữ hoàng côn trùng'.",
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
    """Hiển thị drone và transition text trước khi vào game"""
    
    gun_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 32)
    transition_text = "loading..."
    
    # Load gun image
    gun_img = pygame.image.load("TaiNguyen/sung sieu cap.png")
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

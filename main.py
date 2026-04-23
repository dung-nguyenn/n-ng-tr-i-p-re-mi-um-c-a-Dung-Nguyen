"""Điểm vào chính của game Ban Ca.

File này khởi tạo pygame, nạp tài nguyên dùng chung và điều phối luồng:
intro -> story -> 3 màn chơi -> màn hoàn thành.
"""

import os
import pygame
import random
import math
from intro import show_intro
from story import show_story
from level_select import show_level_select
from game import play_game
from level_complete import show_level_complete

BASE_DIR = os.path.dirname(__file__)

pygame.init()

# ================== CẤU HÌNH ==================
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BAN CA")

clock = pygame.time.Clock()

try:
    font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 32)
except Exception:
    font = pygame.font.SysFont("Tahoma", 32)

try:
    btn_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 24)
except Exception:
    btn_font = pygame.font.SysFont("Tahoma", 24)

# ================== HELPER ==================

def load_image(path, size=None, placeholder_text=None, placeholder_color=(120, 120, 180)):
    full_path = os.path.join(BASE_DIR, path)
    if os.path.exists(full_path):
        try:
            image = pygame.image.load(full_path).convert_alpha()
            if size:
                image = pygame.transform.scale(image, size)
            return image
        except Exception:
            pass

    if size is None:
        size = (80, 80)
    surface = pygame.Surface(size, pygame.SRCALPHA)
    surface.fill((30, 30, 30, 255))
    pygame.draw.rect(surface, placeholder_color, surface.get_rect(), border_radius=8)
    if placeholder_text:
        try:
            placeholder_font = pygame.font.SysFont("Tahoma", min(24, max(12, size[1] // 4)))
        except Exception:
            placeholder_font = pygame.font.Font(None, min(24, max(12, size[1] // 4)))
        text_surface = placeholder_font.render(placeholder_text, True, (255, 255, 255))
        surface.blit(text_surface, text_surface.get_rect(center=(size[0] // 2, size[1] // 2)))
    return surface

# ================== LOAD ẢNH ==================

bg = load_image("TaiNguyen/backgroud.jpg", (WIDTH, HEIGHT), "BG")

def existing_image(path):
    return os.path.exists(os.path.join(BASE_DIR, path))

fish_imgs = []
for path, size, label in [
    ("TaiNguyen/ca1.png", (60, 40), "F1"),
    ("TaiNguyen/ca2.png", (70, 50), "F2"),
    ("TaiNguyen/ca3.png", (90, 60), "F3"),
]:
    if existing_image(path):
        fish_imgs.append(load_image(path, size, label))
    else:
        fish_imgs.append(load_image("TaiNguyen/sau 1.png" if existing_image("TaiNguyen/sau 1.png") else path, size, label))

if not any(existing_image(path) for path in ["TaiNguyen/ca1.png", "TaiNguyen/ca2.png", "TaiNguyen/ca3.png"]):
    fish_imgs = [
        load_image("TaiNguyen/sau 1.png", (60, 40), "S1"),
        load_image("TaiNguyen/sau 2.png", (70, 50), "S2"),
        load_image("TaiNguyen/sau 3.png", (90, 60), "S3"),
    ]

gun_img = load_image("TaiNguyen/sung.png", (80, 80), "GUN")
if not existing_image("TaiNguyen/sung.png"):
    gun_img = load_image("TaiNguyen/sung sieu cap.png", (80, 80), "GUN")

smoke_img = load_image("TaiNguyen/khoi.png", (40, 40), "SMK")
xu_img = load_image("TaiNguyen/xu.png", (40, 40), "XU")

# ================== MAIN LOOP ==================
running = True
show_once = True

while running:
    if show_once:
        # Hiển thị intro (chỉ lần đầu)
        show_intro(WIDTH, HEIGHT, screen, clock, bg)
        
        # Hiển thị story (chỉ lần đầu)
        show_story(WIDTH, HEIGHT, screen, clock, bg)
        show_once = False
    
    # Chơi 3 màn level
    for current_level in range(1, 4):
        # Tạo level data
        level_data = {
            "id": current_level,
            "target": 5 * current_level,  # Màn 1: 5, Màn 2: 10, Màn 3: 15
            "time": 120 + (current_level - 1) * 60  # Màn 1: 120s, Màn 2: 180s, Màn 3: 240s
        }
        
        # Chơi game cho đến khi đạt điểm hoặc exit
        while True:
            final_score = play_game(WIDTH, HEIGHT, screen, clock, font, bg, fish_imgs, gun_img, smoke_img, btn_font, level_data, xu_img)
            
            if final_score == -1:
                # Người dùng chọn chơi lại - tiếp tục vòng lặp
                continue
            elif final_score == -3:
                # Người dùng chọn quay về menu - thoát khỏi vòng level hiện tại
                # Không hiển thị màn level_complete
                show_once = True
                running = False
                break
            else:
                # Người dùng đã đạt điểm - qua màn tiếp theo
                break
        
        # Nếu quay về menu, không hiển thị level_complete
        if final_score == -3:
            continue
        
        # Hiển thị màn hình "Qua màn"
        show_level_complete(WIDTH, HEIGHT, screen, clock, bg, current_level, final_score, level_data["target"])
    
    # Loop lại từ đầu
    show_once = True

pygame.quit()

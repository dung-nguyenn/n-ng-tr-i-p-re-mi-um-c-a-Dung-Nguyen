"""Điểm vào chính của game Ban Ca.

File này khởi tạo pygame, nạp tài nguyên dùng chung và điều phối luồng:
intro -> story -> 3 màn chơi -> màn hoàn thành.
"""

import pygame
import random
import math
from intro import show_intro
from story import show_story
from level_select import show_level_select
from game import play_game
from level_complete import show_level_complete

pygame.init()

# ================== CẤU HÌNH ==================
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BAN CA")

clock = pygame.time.Clock()
font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 32)
btn_font = pygame.font.Font("C:/Windows/Fonts/tahoma.ttf", 24)

# ================== LOAD ẢNH ==================
bg = pygame.image.load("TaiNguyen/boicanh.jpg")
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

fish_imgs = [
    pygame.transform.scale(pygame.image.load("TaiNguyen/ca1.png"), (60, 40)),
    pygame.transform.scale(pygame.image.load("TaiNguyen/ca2.png"), (70, 50)),
    pygame.transform.scale(pygame.image.load("TaiNguyen/ca3.png"), (90, 60)),
]

gun_img = pygame.image.load("TaiNguyen/sung.png")
gun_img = pygame.transform.scale(gun_img, (80, 80))

smoke_img = pygame.image.load("TaiNguyen/khoi.png")
smoke_img = pygame.transform.scale(smoke_img, (40, 40))

xu_img = pygame.image.load("TaiNguyen/xu.png")
xu_img = pygame.transform.scale(xu_img, (40, 40))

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
            "target": 100 * current_level,  # Màn 1: 100, Màn 2: 200, Màn 3: 300
            "time": 120 + (current_level - 1) * 60  # Màn 1: 120s, Màn 2: 180s, Màn 3: 240s
        }
        
        # Chơi game cho đến khi đạt điểm hoặc exit
        while True:
            final_score = play_game(WIDTH, HEIGHT, screen, clock, font, bg, fish_imgs, gun_img, smoke_img, btn_font, level_data, xu_img)
            
            if final_score == -1:
                # Người dùng chọn chơi lại - tiếp tục vòng lặp
                continue
            else:
                # Người dùng đã đạt điểm - qua màn tiếp theo
                break
        
        # Hiển thị màn hình "Qua màn"
        show_level_complete(WIDTH, HEIGHT, screen, clock, bg, current_level, final_score, level_data["target"])
    
    # Loop lại từ đầu
    show_once = True

pygame.quit()

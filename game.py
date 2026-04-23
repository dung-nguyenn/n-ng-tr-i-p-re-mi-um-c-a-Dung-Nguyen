"""Main gameplay loop for the fishing game."""

import math
import random

import cv2
import pygame

from hand_detection import HandControl


TEXT_TARGET = "\u004d\u1ee4\u0043 \u0054\u0049\u00ca\u0055 \u0043\u1ea6\u004e \u0110\u1ea0\u0054"
TEXT_GOAL = "\u004d\u1ee5\u0063 \u0074\u0069\u00ea\u0075"
TEXT_AMMO = "\u0110\u1ea1\u006e"
TEXT_GOLD = "\u0058\u0075 \u0076\u00e0\u006e\u0067"
TEXT_FIST = "\u004e\u1eae\u004d - \u0042\u1eae\u004e"
TEXT_OPEN = "\u0058\u00d2\u0045 - \u004b\u0048\u00d4\u004e\u0047 \u0042\u1eae\u004e"
TEXT_NO_HAND = "\u004b\u0048\u00d4\u004e\u0047 \u0054\u0048\u1ea4\u0059 \u0054\u0041\u0059"
TEXT_GAMEOVER_FAIL = "\u004b\u0048\u00d4\u004e\u0047 \u0110\u1ea0\u0054 \u0110\u0049\u1ec2\u004d!"
TEXT_SCORE = "\u0110\u0069\u1ec3\u006d"
TEXT_RETRY = "\u0043\u0048\u01a0\u0049 \u004c\u1ea0\u0049"


def play_game(width, height, screen, clock, font, bg, fish_imgs, gun_img, smoke_img, btn_font, level_data, xu_img):
    level = level_data["id"]
    score = 0
    target_score = level_data["target"]
    time_remaining = level_data["time"]
    ammo = 500

    power = 1
    pause = False
    sound_on = True

    freeze_time = 0
    rapid_time = 0

    active_item_type = None
    active_item_time = 0

    fish_list = []
    bullets = []
    smokes = []
    items = []

    gun_x = width // 2
    gun_y = height - 120
    boom_active = False
    early_exit = False  # Cờ đánh dấu thoát sớm

    hand_controller = None
    use_hand_control = False
    hand_fire_cooldown = 0
    hand_fire_rate = 4

    try:
        hand_controller = HandControl()
        if hand_controller.start_camera():
            use_hand_control = True
    except Exception:
        use_hand_control = False

    def draw_button(x, y, w, h, text, color, text_color):
        pygame.draw.rect(screen, color, (x, y, w, h))
        pygame.draw.rect(screen, (255, 255, 255), (x, y, w, h), 2)
        btn_text = btn_font.render(text, True, text_color)
        text_rect = btn_text.get_rect(center=(x + w // 2, y + h // 2))
        screen.blit(btn_text, text_rect)
        return pygame.Rect(x, y, w, h)

    def draw_hud():
        minutes = int(time_remaining) // 60
        seconds = int(time_remaining) % 60
        timer_text = font.render(f"{minutes}:{seconds:02d}", True, (255, 255, 0))
        screen.blit(timer_text, (20, 10))

        target_title = btn_font.render(TEXT_TARGET, True, (255, 255, 255))
        target_value = font.render(f"x {target_score}", True, (255, 215, 0))
        screen.blit(target_title, (width // 2 - target_title.get_width() // 2, 10))

        xu_x = width // 2 - xu_img.get_width() // 2 - target_value.get_width() // 2 - 10
        screen.blit(xu_img, (xu_x, 35))
        screen.blit(target_value, (xu_x + xu_img.get_width() + 10, 40))

        pygame.draw.rect(screen, (30, 60, 120), (0, height - 80, width, 80))
        pygame.draw.line(screen, (100, 150, 255), (0, height - 80), (width, height - 80), 3)
        pygame.draw.line(screen, (100, 150, 255), (0, height - 80), (0, height), 3)
        pygame.draw.line(screen, (100, 150, 255), (width - 1, height - 80), (width - 1, height), 3)

        hud_small_font = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 18)
        score_label = hud_small_font.render(TEXT_GOAL, True, (200, 200, 200))
        score_text = font.render(f"{score}/", True, (0, 255, 100))
        score_target_text = font.render(f"{target_score}", True, (100, 150, 255))
        screen.blit(score_label, (20, height - 70))
        screen.blit(score_text, (20, height - 45))
        screen.blit(score_target_text, (70, height - 45))

        ammo_text = font.render(f"{TEXT_AMMO}: {ammo}", True, (0, 255, 0))
        screen.blit(ammo_text, (300, height - 70))

        power_text = font.render(f"{TEXT_GOLD}: {power * 100}", True, (255, 215, 0))
        screen.blit(power_text, (600, height - 70))

        if active_item_time > 0:
            item_time_seconds = max(0, active_item_time / 60)
            item_font = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 24)
            if active_item_type == "dannhanh":
                item_text = item_font.render(f"NHANH: {item_time_seconds:.1f}s", True, (255, 165, 0))
            elif active_item_type == "boom":
                item_text = item_font.render("BOOM: READY", True, (255, 0, 0))
            else:
                item_text = None

            if item_text is not None:
                screen.blit(item_text, (width - 250, 10))

    running = True
    while running:
        clock.tick(60)
        screen.blit(bg, (0, 0))

        if use_hand_control:
            frame = hand_controller.update()
            if frame is not None:
                frame_resized = cv2.resize(frame, (200, 150))
                frame_rgb = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB)
                frame_surface = pygame.image.fromstring(frame_rgb.tobytes(), (frame_rgb.shape[1], frame_rgb.shape[0]), "RGB")
                screen.blit(frame_surface, (10, 65))

                if hand_controller.hand_visible and hand_controller.is_fist:
                    status = TEXT_FIST
                    status_color = (255, 0, 0)
                elif hand_controller.hand_visible:
                    status = TEXT_OPEN
                    status_color = (0, 255, 0)
                else:
                    status = TEXT_NO_HAND
                    status_color = (255, 255, 255)

                status_text = btn_font.render(status, True, status_color)
                screen.blit(status_text, (10, 220))

                hand_pos = hand_controller.get_hand_position()
                if hand_pos:
                    mouse_x = int(hand_pos[0] * width)
                    mouse_y = int(hand_pos[1] * height)
                    mouse_x = max(0, min(width, mouse_x))
                    mouse_y = max(0, min(height, mouse_y))
                else:
                    mouse_x, mouse_y = pygame.mouse.get_pos()
            else:
                mouse_x, mouse_y = pygame.mouse.get_pos()
        else:
            mouse_x, mouse_y = pygame.mouse.get_pos()

        angle = math.degrees(math.atan2(gun_y - mouse_y, mouse_x - gun_x))
        angle = max(0, min(180, angle))

        menu_btn = draw_button(width - 330, 10, 80, 40, "Menu", (100, 100, 200), (255, 255, 255))
        mute_btn = draw_button(width - 230, 10, 80, 40, "Mute" if sound_on else "Sound", (150, 100, 100), (255, 255, 255))
        pause_btn = draw_button(width - 130, 10, 110, 40, "Pause" if not pause else "Resume", (100, 150, 100), (255, 255, 255))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if score < target_score:
                    early_exit = True
                    running = False
                else:
                    return -2

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    pause = not pause
                if event.key == pygame.K_UP:
                    power = min(10, power + 1)
                if event.key == pygame.K_DOWN:
                    power = max(1, power - 1)

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if menu_btn.collidepoint(mx, my):
                    # Nếu chưa đủ điểm, coi là thua
                    if score < target_score:
                        early_exit = True
                        running = False
                    else:
                        # Đủ điểm thì cho thoát bình thường
                        running = False
                if mute_btn.collidepoint(mx, my):
                    sound_on = not sound_on
                if pause_btn.collidepoint(mx, my):
                    pause = not pause
                elif width - 110 < mx < width - 10 and 10 < my < 60:
                    # Click ngoài vùng button (có thể close game)
                    if score < target_score:
                        early_exit = True
                    running = False
                elif ammo >= power and my < height - 80:
                    ammo -= power
                    for i in range(power):
                        spread = (i - power // 2) * 5
                        r = math.radians(angle + spread)
                        speed = 7 if rapid_time > 0 else 4
                        vx = math.cos(r) * speed
                        vy = -math.sin(r) * speed
                        bullets.append([gun_x, gun_y, vx, vy, boom_active])
                    if boom_active:
                        boom_active = False

        if use_hand_control and hand_controller.hand_visible:
            hand_fire_cooldown = max(0, hand_fire_cooldown - 1)
            if hand_controller.is_fist and ammo >= power and hand_fire_cooldown == 0:
                ammo -= power
                for i in range(power):
                    spread = (i - power // 2) * 5
                    r = math.radians(angle + spread)
                    speed = 7 if rapid_time > 0 else 4
                    vx = math.cos(r) * speed
                    vy = -math.sin(r) * speed
                    bullets.append([gun_x, gun_y, vx, vy, boom_active])
                if boom_active:
                    boom_active = False
                hand_fire_cooldown = hand_fire_rate
            elif not hand_controller.is_fist:
                hand_fire_cooldown = 0

        if pause:
            text = font.render("PAUSED", True, (255, 0, 0))
            screen.blit(text, (width // 2 - 50, height // 2))
            pygame.display.flip()
            continue

        if random.randint(1, 50) == 1:
            y = random.randint(50, height - 200)
            direction = random.choice([-1, 1])
            x = -50 if direction == 1 else width + 50
            img = random.choice(fish_imgs)
            speed = random.randint(2, 4)
            fish_size = "big" if random.randint(1, 100) <= 30 else "small"
            durability = 2 if fish_size == "big" else 1
            fish_list.append([x, y, speed * direction, img, fish_size, durability])

        for fish in fish_list[:]:
            if freeze_time <= 0:
                fish[0] += fish[2]
            fish_img = fish[3]
            if fish[2] < 0:
                fish_img = pygame.transform.flip(fish_img, True, False)
            screen.blit(fish_img, (fish[0], fish[1]))
            if fish[0] < -100 or fish[0] > width + 100:
                fish_list.remove(fish)

        for bullet in bullets[:]:
            bullet[0] += bullet[2]
            bullet[1] += bullet[3]
            pygame.draw.circle(screen, (255, 255, 0), (int(bullet[0]), int(bullet[1])), 5)
            if bullet[0] < 0 or bullet[0] > width or bullet[1] < 0:
                bullets.remove(bullet)

        for fish in fish_list[:]:
            for bullet in bullets[:]:
                if abs(fish[0] - bullet[0]) < 30 and abs(fish[1] - bullet[1]) < 30:
                    is_boom = len(bullet) > 4 and bullet[4]
                    if bullet in bullets:
                        bullets.remove(bullet)
                    smokes.append([fish[0], fish[1], 20])

                    if is_boom:
                        for other_fish in fish_list[:]:
                            if abs(other_fish[0] - fish[0]) < 100 and abs(other_fish[1] - fish[1]) < 100:
                                if other_fish in fish_list:
                                    fish_list.remove(other_fish)
                                    points = 4 if other_fish[4] == "big" else 1
                                    score += points
                                    smokes.append([other_fish[0], other_fish[1], 20])
                    else:
                        fish[5] -= 1
                        if fish[5] <= 0:
                            if fish in fish_list:
                                fish_list.remove(fish)
                            points = 4 if fish[4] == "big" else 1
                            score += points

                            item_chance = random.randint(1, 100)
                            if item_chance <= 10:
                                items.append([fish[0], fish[1], 0, 0.2, "dannhanh", 1800])
                            elif item_chance <= 15:
                                items.append([fish[0], fish[1], 0, 0.2, "boom", 1])

                            if score >= target_score:
                                running = False

        for smoke in smokes[:]:
            screen.blit(smoke_img, (smoke[0], smoke[1]))
            smoke[2] -= 1
            if smoke[2] <= 0:
                smokes.remove(smoke)

        for item in items[:]:
            item[0] += item[2]
            item[1] += item[3]
            item[3] += 0.02

            if item[4] == "dannhanh":
                pygame.draw.circle(screen, (255, 100, 0), (int(item[0]), int(item[1])), 8)
            elif item[4] == "boom":
                pygame.draw.circle(screen, (255, 0, 0), (int(item[0]), int(item[1])), 8)

            item[5] -= 1
            if item[5] <= 0 or item[1] > height:
                items.remove(item)

        for item in items[:]:
            for bullet in bullets[:]:
                if abs(item[0] - bullet[0]) < 20 and abs(item[1] - bullet[1]) < 20:
                    if bullet in bullets:
                        bullets.remove(bullet)
                    if item[4] == "dannhanh":
                        rapid_time = 600
                        active_item_type = "dannhanh"
                        active_item_time = 600
                    elif item[4] == "boom":
                        boom_active = True
                        active_item_type = "boom"
                        active_item_time = 10
                    if item in items:
                        items.remove(item)

        rotated_gun = pygame.transform.rotate(gun_img, angle - 90)
        rect = rotated_gun.get_rect(center=(gun_x, gun_y))
        screen.blit(rotated_gun, rect)

        draw_hud()

        freeze_time -= 1
        rapid_time -= 1
        if active_item_time > 0:
            active_item_time -= 1
        else:
            active_item_type = None

        if not pause:
            time_remaining -= 1 / 60

        if time_remaining <= 0 and score < target_score:
            running = False

        pygame.display.flip()

    if score < target_score:
        retry = True
        while retry:
            screen.blit(bg, (0, 0))
            overlay = pygame.Surface((width, height))
            overlay.set_alpha(150)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))

            game_over_text = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 60).render("GAME OVER", True, (255, 0, 0))
            fail_text = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 40).render(TEXT_GAMEOVER_FAIL, True, (255, 100, 100))
            score_text = font.render(f"{TEXT_SCORE}: {score}/{target_score}", True, (255, 200, 100))

            btn_w, btn_h = 180, 60
            
            # Nút "Chơi lại" ở bên trái
            retry_btn_x = width // 2 - btn_w - 20
            retry_btn_y = height // 2 + 80
            pygame.draw.rect(screen, (100, 150, 255), (retry_btn_x, retry_btn_y, btn_w, btn_h))
            pygame.draw.rect(screen, (255, 255, 255), (retry_btn_x, retry_btn_y, btn_w, btn_h), 3)
            retry_text = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 28).render("Chơi lại", True, (255, 255, 255))
            screen.blit(retry_text, (retry_btn_x + btn_w // 2 - retry_text.get_width() // 2, retry_btn_y + btn_h // 2 - retry_text.get_height() // 2))
            
            # Nút "Menu" ở bên phải
            menu_btn_x = width // 2 + 20
            menu_btn_y = height // 2 + 80
            pygame.draw.rect(screen, (150, 100, 100), (menu_btn_x, menu_btn_y, btn_w, btn_h))
            pygame.draw.rect(screen, (255, 255, 255), (menu_btn_x, menu_btn_y, btn_w, btn_h), 3)
            menu_text = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 28).render("Menu", True, (255, 255, 255))
            screen.blit(menu_text, (menu_btn_x + btn_w // 2 - menu_text.get_width() // 2, menu_btn_y + btn_h // 2 - menu_text.get_height() // 2))

            screen.blit(game_over_text, (width // 2 - game_over_text.get_width() // 2, height // 2 - 150))
            screen.blit(fail_text, (width // 2 - fail_text.get_width() // 2, height // 2 - 80))
            screen.blit(score_text, (width // 2 - score_text.get_width() // 2, height // 2))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    import sys
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = pygame.mouse.get_pos()
                    # Nút "Chơi lại"
                    if retry_btn_x < mx < retry_btn_x + btn_w and retry_btn_y < my < retry_btn_y + btn_h:
                        return -1
                    # Nút "Menu"
                    if menu_btn_x < mx < menu_btn_x + btn_w and menu_btn_y < my < menu_btn_y + btn_h:
                        return -3  # Giá trị đặc biệt: quay về menu
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    # Nếu thoát sớm, ấn Space mặc định là Menu
                    if early_exit:
                        return -3
                    else:
                        return -1

            pygame.display.flip()
            clock.tick(60)

    if use_hand_control and hand_controller:
        hand_controller.stop()

    return score

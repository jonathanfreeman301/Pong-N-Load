import pygame as p
import time
import random
def playerVsPlayer():
    p.init()
    score = p.mixer.Sound('assets/scored.wav')
    hitball = p.mixer.Sound('assets/hitball.wav')
    hit = p.mixer.Sound('assets/hitHurt.wav')
    p.mixer.music.load('assets/betalobbymenubwalk.wav')
    p.mixer.music.play(-1)
    width = 1280
    height = 720
    screen = p.display.set_mode((width, height))
    p.display.set_caption("Pong N Load: Player Vs Player")

    player1_score = 0
    player2_score = 0

    black = (0,0,0)
    white = (255,255,255)
    gray = (120, 120, 120)
    font = p.font.Font(None, 100)
    smallfont = p.font.Font(None, 30)
    gametext = font.render('Pong N Load', True, (255, 255, 255))
    gametext_rect = gametext.get_rect(center=(640, 50))

    janitor = p.image.load("assets/janitor.png")
    janitor2 = p.image.load("assets/flipped janitor.png")
    locklet = p.image.load("assets/locklet.png")
    locklet2 = p.image.load("assets/flipped locklet.png")
    shadow_ball = p.image.load("assets/shadow_ball.png")
    paperclip = p.image.load("assets/paperclip.png")

    play_area = p.Rect(50, 100, width-100, height -150)
    player2 = p.Rect(play_area.right - 20, play_area.centery - 70, 15, 100)
    player1 = p.Rect(play_area.left + 10, play_area.centery - 70, 15, 100)
    ball = p.Rect(play_area.centerx - 15, play_area.centery - 15, 30, 30)
    max_height = 100
    min_height = 50
    player1_last_hit = 0
    player2_last_hit = 0

    speeds = [-7, -6, -5, -4, 4, 5, 6, 7]
    ball_speed_x = random.choice(speeds)
    ball_speed_y  = random.choice(speeds)
    player1_speed = 0
    player2_speed = 0

    bullet_speed = 15
    bullet_weight = 1
    ball_weight = 10
    player1ammo = 5
    player2ammo = 5
    last_ammo_time = time.time()
    player1_bullets = []
    player2_bullets = []

    clock = p.time.Clock()

    playing = True
    while playing:
        current_time = time.time()
        if current_time - last_ammo_time >= 1:
                player1ammo += 1
                player2ammo += 1
                last_ammo_time = current_time
        if current_time - player1_last_hit >= 10 and player1.height < max_height:
                player1.height = max_height
        if current_time - player2_last_hit >= 10 and player2.height < max_height:
                player2.height = max_height

        for event in p.event.get():
                if event.type == p.QUIT or p.key.get_pressed()[p.K_ESCAPE]:
                    playing = False
                if event.type == p.KEYDOWN:
                    if event.key == p.K_w:
                        player1_speed = -5
                    if event.key == p.K_s:
                        player1_speed = 5
                    if event.key == p.K_SPACE and player1ammo != 0:
                        bullet_x = player1.left + 10
                        bullet_y = player1.centery
                        player1_bullets.append([bullet_x,bullet_y])
                        player1ammo -= 1

                if event.type == p.QUIT or p.key.get_pressed()[p.K_ESCAPE]:
                    playing = False
                if event.type == p.KEYDOWN:
                    if event.key == p.K_UP:
                        player2_speed = -5
                    if event.key == p.K_DOWN:
                        player2_speed = 5
                    if event.key == p.K_LEFT and player2ammo != 0:
                        bullet_x = player2.left - 10
                        bullet_y = player2.centery
                        player2_bullets.append([bullet_x,bullet_y])
                        player2ammo -= 1

                if event.type == p.KEYUP:
                    if event.key in (p.K_UP, p.K_DOWN):
                        player2_speed = 0
                    if event.key in (p.K_w, p.K_s):
                        player1_speed = 0

        player1.y += player1_speed
        player1.y = max(play_area.top, min(play_area.bottom - player1.height, player1.y))

        player2.y += player2_speed
        player2.y = max(play_area.top, min(play_area.bottom - player2.height, player2.y))
        
        #Move ball
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        #Wall collisions
        if ball.top <= play_area.top or ball.bottom >= play_area.bottom:
            ball_speed_y *= -1

        #Paddle collions
        if ball.colliderect(player1) or ball.colliderect(player2):
            ball_speed_x *= -1.05  # Increase speed slightly on hit
            ball_speed_y *= 1.02

        for b in player1_bullets:
            b[0] += bullet_speed
            player1_bullet_rect = p.Rect(int(b[0]), int(b[1]), 20, 20)
            if player1_bullet_rect.colliderect(ball):
                ball_speed_x += (bullet_speed * (bullet_weight/ball_weight))
                hitball.play()
                hitball.set_volume(0.5)
                player1_bullets.remove(b)
            if player1_bullet_rect.colliderect(player2):
                if player2.height != min_height:
                    player2.height -= 10
                    hit.play()
                    player2_last_hit = time.time()

        for b in player2_bullets:
            b[0] -= bullet_speed
            player2_bullet_rect = p.Rect(int(b[0]), int(b[1]), 20, 20)
            if player2_bullet_rect.colliderect(ball):
                ball_speed_x += (bullet_speed * (bullet_weight/ball_weight))
                hitball.play()
                hitball.set_volume(0.5)
                player2_bullets.remove(b)
            if player2_bullet_rect.colliderect(player1):
                if player1.height != min_height:
                    player1.height -= 10
                    hit.play()
                    player1_last_hit = time.time()

        player1_bullets = [b for b in player1_bullets if b[0] > play_area.left]
        player2_bullets = [b for b in player2_bullets if b[0] > play_area.left]

        #Scoring
        if ball.left <= play_area.left:
            player2_score = player2_score + 1
            ball.center = (width // 2, height // 2)
            ball_speed_x = random.choice(speeds)
            ball_speed_y = random.choice(speeds)
            score.play()
        if ball.right >= play_area.right:
            player1_score = player1_score + 1
            ball.center = (width // 2, height // 2)
            ball_speed_x = random.choice(speeds)
            ball_speed_y = random.choice(speeds)
            score.play()

        # Draw everything
        screen.fill(black)
        p.draw.rect(screen, (125, 125, 125), play_area, 1)

        if ball_speed_x < 0:
            ball_img = locklet
        else:
            ball_img = locklet2

        player2_offset_x = player2.centerx - 25
        player1_offset_x = player1.centerx - 25
        janitor_scaled = p.transform.scale(janitor, (50, player2.height))
        janitor2_scaled = p.transform.scale(janitor2, (50, player1.height))
        shadow_ball_scaled = p.transform.scale(shadow_ball, (20, 20))

        screen.blit(janitor2_scaled, (player1_offset_x, player1.y))
        screen.blit(janitor_scaled, (player2_offset_x, player2.y))
        screen.blit(ball_img, ball.topleft)

        score_font = p.font.Font(None, 80)
        playerfont = p.font.Font(None, 25)

        playerscore = playerfont.render('Player 2 Score', True, (255, 255, 255))
        playerscore_rect = playerscore.get_rect(center=(960, 40))  

        player2_score_text = score_font.render(str(player2_score), True, white)
        player2_score_text_rect = player2_score_text.get_rect(center=(960, 75))

        player2ammo_text = playerfont.render('Ammo', True, (255, 255, 0))
        player2ammo_text_rect = playerscore.get_rect(center=(1200, 40))  

        player2ammo_count = playerfont.render(str(player2ammo), True, (255, 255, 0))
        player2ammo_rect = playerscore.get_rect(center=(1200, 75))  

        player1ammo_text = playerfont.render('Ammo', True, (255, 255, 0))
        player1ammo_text_rect = playerscore.get_rect(center=(100, 40))  

        player1ammo_count = playerfont.render(str(player1ammo), True, (255, 255, 0))
        player1ammo_rect = playerscore.get_rect(center=(100, 75))  

        oppscore = playerfont.render('Player 1 Score', True, (255, 255, 255))
        oppscore_rect = oppscore.get_rect(center=(320, 40))

        player1_score_text = score_font.render(str(player1_score), True, white)
        player1_score_text_rect = player1_score_text.get_rect(center=(320, 75))

        for b in player1_bullets:
            p.draw.circle(screen, white, (int(b[0]), int(b[1])), 5)
            screen.blit(shadow_ball_scaled, (int(b[0] - 10), int(b[1] - 10)))

        for b in player2_bullets:
            p.draw.circle(screen, white, (int(b[0]), int(b[1])), 5)
            screen.blit(shadow_ball_scaled, (int(b[0] - 10), int(b[1] - 10)))


        screen.blit(playerscore, playerscore_rect)
        screen.blit(oppscore, oppscore_rect)
        screen.blit(player2_score_text, player2_score_text_rect)
        screen.blit(player1_score_text, player1_score_text_rect)
        screen.blit(player1ammo_text, player1ammo_text_rect)
        screen.blit(player1ammo_count, player1ammo_rect)
        screen.blit(player2ammo_text, player2ammo_text_rect)
        screen.blit(player2ammo_count, player2ammo_rect)
        screen.blit(gametext, gametext_rect)

        p.display.flip()
        clock.tick(60)
    p.quit()
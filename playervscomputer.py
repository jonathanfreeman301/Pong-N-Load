import pygame as p
import random
import time

def playerVsComp():
    p.init()
    score = p.mixer.Sound('assets/scored.wav')
    wompwomp = p.mixer.Sound('assets/wompwomp.wav')
    hitball = p.mixer.Sound('assets/hitball.wav')
    hit = p.mixer.Sound('assets/hitHurt.wav')
    p.mixer.music.load('assets/betalobbymenubwalk.wav')
    p.mixer.music.play(-1)
    width = 1280
    height = 720
    player_score = 0
    opponent_score = 0
    screen = p.display.set_mode((width, height))
    p.display.set_caption("Pong N Load: Player Vs Computer")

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
    player = p.Rect(play_area.right - 20, play_area.centery - 70, 15, 100)
    opponent = p.Rect(play_area.left + 10, play_area.centery - 70, 15, 100)
    ball = p.Rect(play_area.centerx - 15, play_area.centery - 15, 30, 30)
    max_height = 100
    min_height = 50
    player_last_hit = 0
    opponent_last_hit = 0

    speeds = [-7, -6, -5, -4, 4, 5, 6, 7]
    ball_speed_x = random.choice(speeds)
    ball_speed_y  = random.choice(speeds)
    player_speed = 0
    opponent_speed = 5

    bullet_speed = 15
    bullet_weight = 1
    ball_weight = 10
    ammo = 5
    opponent_ammo = 0
    last_ammo_time = time.time()
    bullets = []
    opponent_shoot = time.time()
    opponent_bullets = []

    clock = p.time.Clock()

    playing = True
    while playing:
        current_time = time.time()
        if current_time - last_ammo_time >= 1:
                ammo += 1
                opponent_ammo += 1
                last_ammo_time = current_time
        if current_time - opponent_shoot >= 1 and opponent_ammo != 0:
                opponent_bullet_x = opponent.left + 10
                opponent_bullet_y = opponent.centery
                opponent_bullets.append([opponent_bullet_x, opponent_bullet_y])
                opponent_ammo -= 1
        if current_time - player_last_hit >= 10 and player.height < max_height:
                player.height = max_height
        if current_time - opponent_last_hit >= 10 and opponent.height < max_height:
                opponent.height = max_height
        for event in p.event.get():
                if event.type == p.QUIT or p.key.get_pressed()[p.K_ESCAPE]:
                    playing = False
                if event.type == p.KEYDOWN:
                    if event.key == p.K_w:
                        player_speed = -5
                    if event.key == p.K_s:
                        player_speed = 5
                    if event.key == p.K_SPACE and ammo != 0:
                        bullet_x = player.left - 10
                        bullet_y = player.centery
                        bullets.append([bullet_x,bullet_y])
                        ammo -= 1
                if event.type == p.KEYUP:
                    if event.key in (p.K_w, p.K_s):
                        player_speed = 0

        player.y += player_speed
        player.y = max(play_area.top, min(play_area.bottom - player.height, player.y))
        
        if opponent.centery < ball.centery:
            opponent.y += opponent_speed
        elif opponent.centery > ball.centery:
            opponent.y -= opponent_speed
        opponent.y = max(play_area.top, min(play_area.bottom - opponent.height, opponent.y))

        #Move ball
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        #Wall collisions
        if ball.top <= play_area.top or ball.bottom >= play_area.bottom:
            ball_speed_y *= -1

        #Paddle collions
        if ball.colliderect(player) or ball.colliderect(opponent):
            ball_speed_x *= -1.05  # Increase speed slightly on hit
            ball_speed_y *= 1.02

        #Bullet time
        for b in bullets:
            b[0] -= bullet_speed
            bullet_rect = p.Rect(int(b[0]), int(b[1]), 20, 20)
            if bullet_rect.colliderect(ball):
                ball_speed_x += (-bullet_speed * (bullet_weight/ball_weight))
                hitball.play()
                hitball.set_volume(0.5)
                bullets.remove(b)
            if bullet_rect.colliderect(opponent):
                if opponent.height != min_height:
                    opponent.height -= 10
                    hit.play()
                    opponent_last_hit = time.time()
        for b in opponent_bullets:
            b[0] += bullet_speed
            opponent_bullet_rect = p.Rect(int(b[0]), int(b[1]), 20, 20)
            if opponent_bullet_rect.colliderect(ball):
                ball_speed_x += (bullet_speed * (bullet_weight/ball_weight))
                hitball.play()
                hitball.set_volume(0.5)
                opponent_bullets.remove(b)
            if opponent_bullet_rect.colliderect(player):
                if player.height != min_height:
                    player.height -= 10
                    hit.play()
                    player_last_hit = time.time()

        bullets = [b for b in bullets if b[0] > play_area.left]
        opponent_bullets = [b for b in opponent_bullets if b[0] > play_area.left]

        #Scoring
        if ball.left <= play_area.left:
            player_score = player_score + 1
            ball.center = (width // 2, height // 2)
            ball_speed_x = random.choice(speeds)
            ball_speed_y = random.choice(speeds)
            score.play()
        if ball.right >= play_area.right:
            opponent_score = opponent_score + 1
            ball.center = (width // 2, height // 2)
            ball_speed_x = random.choice(speeds)
            ball_speed_y = random.choice(speeds)
            wompwomp.play()

        # Draw everything
        screen.fill(black)
        p.draw.rect(screen, (125, 125, 125), play_area, 1)

        if ball_speed_x < 0:
            ball_img = locklet
        else:
            ball_img = locklet2

        player_offset_x = player.centerx - 25
        opponent_offset_x = opponent.centerx - 25
        janitor_scaled = p.transform.scale(janitor, (50, player.height))
        janitor2_scaled = p.transform.scale(janitor2, (50, opponent.height))
        shadow_ball_scaled = p.transform.scale(shadow_ball, (20, 20))

        screen.blit(janitor_scaled, (player_offset_x, player.y))
        screen.blit(janitor2_scaled, (opponent_offset_x, opponent.y))
        screen.blit(ball_img, ball.topleft)

        score_font = p.font.Font(None, 80)
        playerfont = p.font.Font(None, 25)

        playerscore = playerfont.render('Player Score', True, (255, 255, 255))
        playerscore_rect = playerscore.get_rect(center=(960, 40))  

        player_score_text = score_font.render(str(player_score), True, white)
        player_score_text_rect = player_score_text.get_rect(center=(960, 75))

        playerammo = playerfont.render(str(ammo), True, (255, 255, 0))
        playerammo_rect = playerscore.get_rect(center=(1150, 40))  

        oppscore = playerfont.render('Opponent Score', True, (255, 255, 255))
        oppscore_rect = oppscore.get_rect(center=(320, 40))

        opponent_score_text = score_font.render(str(opponent_score), True, white)
        opponent_score_text_rect = opponent_score_text.get_rect(center=(320, 75))

        for b in bullets:
            p.draw.circle(screen, white, (int(b[0]), int(b[1])), 5)
            screen.blit(shadow_ball_scaled, (int(b[0] - 10), int(b[1] - 10)))

        for b in opponent_bullets:
            p.draw.circle(screen, white, (int(b[0]), int(b[1])), 5)
            screen.blit(shadow_ball_scaled, (int(b[0] - 10), int(b[1] - 10)))


        screen.blit(playerscore, playerscore_rect)
        screen.blit(oppscore, oppscore_rect)
        screen.blit(player_score_text, player_score_text_rect)
        screen.blit(opponent_score_text, opponent_score_text_rect)
        screen.blit(playerammo, playerammo_rect)
        screen.blit(gametext, gametext_rect)

        p.display.flip()
        clock.tick(60)
    p.quit()

import pygame
import sys
import random

# 1. PyGame initialisieren[cite: 5]
pygame.init()

# Bildschirm-Einstellungen[cite: 7]
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sidescroller Spiel - Polizei Game Over")

# Geschwindigkeit und Uhr einrichten[cite: 8, 13]
clock = pygame.time.Clock()

# Schriftart für den Game-Over-Text initialisieren (Standard-Schriftart, Größe 48)
font = pygame.font.Font(None, 48)

# 2. Assets (Bilder) laden
try:
    player_img = pygame.image.load('police_car.png').convert_alpha()
    obstacle_img = pygame.image.load('rock.png').convert_alpha()
    explosion_img = pygame.image.load('explosion.png').convert_alpha()
except Exception as e:
    print(f"Fehler beim Laden der Bilder: {e}")
    player_img = None
    obstacle_img = None
    explosion_img = None

# Rechtecke (Rects) für Positionen und Kollisionen definieren[cite: 12]
player_rect = pygame.Rect(100, 400, 60, 40)
obstacle_rect = pygame.Rect(800, random.randint(100, 500), 50, 40)

obstacle_speed = 5
player_speed = 5
running = True
game_over = False  # Status, ob das Spiel vorbei ist

# Timer, um die Explosion kurz anzuzeigen
explosion_timer = 0

# 3. Game Loop (Hauptschleife des Spiels)[cite: 5, 8]
while running:
    # A. Ereignisse (Events) verarbeiten[cite: 8, 10]
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Wenn das Spiel vorbei ist, prüfen ob 'R' gedrückt wird, um neu zu starten
        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                # Spielstand und Positionen zurücksetzen
                player_rect.topleft = (100, 400)
                obstacle_rect.left = SCREEN_WIDTH
                obstacle_rect.y = random.randint(100, 500)
                game_over = False

    # B. Eingaben und Bewegung nur erlauben, wenn das Spiel nicht vorbei ist
    if not game_over:
        keys = pygame.key.get_pressed()

        # Bewegung nach oben (W oder Pfeil nach oben)
        if (keys[pygame.K_w] or keys[pygame.K_UP]) and player_rect.top > 0:
            player_rect.y -= player_speed

        # Bewegung nach unten (S oder Pfeil nach unten)
        if (keys[pygame.K_s] or keys[pygame.K_DOWN]) and player_rect.bottom < SCREEN_HEIGHT:
            player_rect.y += player_speed

        # Bewegung nach links (A) und rechts (D)
        if (keys[pygame.K_a]) and player_rect.left > 0:
            player_rect.x -= player_speed
        if (keys[pygame.K_d]) and player_rect.right < SCREEN_WIDTH:
            player_rect.x += player_speed

        # Hindernis nach links bewegen (Sidescroller-Effekt)
        obstacle_rect.x -= obstacle_speed

        # Wenn das Hindernis den linken Rand verlässt
        if obstacle_rect.right < 0:
            obstacle_rect.left = SCREEN_WIDTH
            obstacle_rect.y = random.randint(100, 500)

        # C. Kollision prüfen[cite: 12]
        if player_rect.colliderect(obstacle_rect):
            print("Kollision! Spiel beendet.")
            game_over = True  # Spiel anhalten
            explosion_timer = 30  # Explosion anzeigen

    # D. Zeichnen und Rendering[cite: 8]
    screen.fill((134, 184, 140))  # Dunkler Hintergrund[cite: 9]

    # Hindernis zeichnen
    if obstacle_img:
        scaled_obstacle = pygame.transform.scale(obstacle_img, (50, 40))
        screen.blit(scaled_obstacle, obstacle_rect.topleft)
    else:
        pygame.draw.rect(screen, (230, 70, 70), obstacle_rect)[cite: 11]

    # Explosion oder Polizeiauto zeichnen
    if game_over and explosion_timer > 0:
        if explosion_img:
            scaled_explosion = pygame.transform.scale(explosion_img, (60, 50))
            screen.blit(scaled_explosion, (player_rect.x, player_rect.y - 10))
        explosion_timer -= 1
    else:
        if player_img:
            scaled_player = pygame.transform.scale(player_img, (60, 40))
            screen.blit(scaled_player, player_rect.topleft)
        else:
            pygame.draw.rect(screen, (0, 180, 100), player_rect)[cite: 11]

    # E. Game-Over-Nachricht anzeigen, wenn das Spiel stoppt
    if game_over:
        # Text als Surface rendern (Weißer Text)
        text_surface = font.render("Game Over! Druecke R zum Neustarten", True, (255, 255, 255))
        # Text in der Mitte des Bildschirms positionieren
        text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(text_surface, text_rect)

    # Anzeige aktualisieren[cite: 9]
    pygame.display.flip()

    # Framerate auf 60 Bilder pro Sekunde begrenzen[cite: 9]
    clock.tick(60)

pygame.quit()[cite: 6]
sys.exit()
import pygame
import sys

# 1. تهيئة Pygame
pygame.init()

# 2. تحديد أبعاد النافذة (العرض والارتفاع بـ البكسل)
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Meine Erste Spiele mit -Pygame")

# 3. حلقة اللعبة الأساسية
running = True
while running:
    # أ. معالجة الأحداث
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ب. تعبئة الخلفية باللون الأسود
    screen.fill((0, 0, 0))

    # ج. تحديث الشاشة لعرض ما تم رسمه
    pygame.display.flip()

# 4. إنهاء البرنامج بأمان
pygame.quit()
sys.exit()
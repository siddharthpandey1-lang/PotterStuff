import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Harry Potter Stationery Showcase")

BLACK = (0, 0, 0)
GOLD = (245, 197, 24)

font_big = pygame.font.SysFont("segoeui", 48)
font_small = pygame.font.SysFont("segoeui", 36)

sections = [
    {"title": "Magical Bookmarks", },
    {"title": "Enchanted Notebooks",},
    {"title": "Mystical Pens", },
    {"title": "Wizarding Stickers",},
    {"title": "Enchanting Stationery",},
]

current_section = 0
next_section = None
slide_x = 0
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                next_section = (current_section + 1) % len(sections)
                slide_x = WIDTH  # start slide from right
            if event.key == pygame.K_LEFT:
                next_section = (current_section - 1) % len(sections)
                slide_x = -WIDTH  # start slide from left

    screen.fill(BLACK)

    # Draw header
    header_text = font_big.render("✨ Welcome to Harry Potter Stationery ✨", True, GOLD)
    screen.blit(header_text, (WIDTH//2 - header_text.get_width()//2, 50))

    # Handle sliding animation
    if next_section is not None:
        # Move current and next section images
        section = sections[current_section]
        next_sec = sections[next_section]

        # Draw current section sliding out
        title_text = font_small.render(section["title"], True, GOLD)
        screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2 + slide_x, 150))

        # Draw next section sliding in
        title_text2 = font_small.render(next_sec["title"], True, GOLD)
        screen.blit(title_text2, (WIDTH//2 - title_text2.get_width()//2 + slide_x - (WIDTH if slide_x > 0 else -WIDTH), 150))
        screen.blit(next_sec["image"], (WIDTH//2 - next_sec["image"].get_width()//2 + slide_x - (WIDTH if slide_x > 0 else -WIDTH), 250))

        # Update slide position
        if slide_x > 0:
            slide_x -= 40  # speed of slide
            if slide_x <= 0:
                current_section = next_section
                next_section = None
        elif slide_x < 0:
            slide_x += 40
            if slide_x >= 0:
                current_section = next_section
                next_section = None
    else:
        # Draw current section normally
        section = sections[current_section]
        title_text = font_small.render(section["title"], True, GOLD)
        screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, 150))

    pygame.display.flip()
    clock.tick(120)

pygame.quit()
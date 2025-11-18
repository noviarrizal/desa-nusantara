# main.py

import sys
import pygame

from settings import FPS
from camera import CameraGroup
from map import create_map
from player import Player
from npc import NPC


def choose_gender():
    # sementara pakai input terminal, nanti bisa diganti menu in-game
    while True:
        print("Pilih gender karakter:")
        print("1. Cowok")
        print("2. Cewek")
        choice = input("Masukkan pilihan (1/2): ").strip()
        if choice == "1":
            return "male"
        if choice == "2":
            return "female"
        print("Pilihan tidak valid, coba lagi.\n")


def main():
    # pilih gender dulu
    gender = choose_gender()

    pygame.init()

    # fullscreen sesuai device
    info = pygame.display.Info()
    WIDTH, HEIGHT = info.current_w, info.current_h
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
    pygame.display.set_caption("Desa Nusantara - Prototype")

    clock = pygame.time.Clock()

    # font buat dialog
    pygame.font.init()
    dialog_font = pygame.font.SysFont("Arial", 24, bold=False)
    name_font = pygame.font.SysFont("Arial", 22, bold=True)

    # groups
    all_sprites = CameraGroup()
    obstacle_sprites = pygame.sprite.Group()
    npc_sprites = pygame.sprite.Group()

    # buat map
    create_map(all_sprites, obstacle_sprites)

    # posisi awal player (kira-kira di tengah map)
    player_start_pos = (WIDTH // 2, HEIGHT // 2)
    player = Player(player_start_pos, all_sprites, obstacle_sprites, gender=gender)

    # spawn NPC
    # taruh di sekitar player dulu, nanti bisa kita atur per area desa
    ibu_warung = NPC(
        name="Ibu Warung",
        pos=(player_start_pos[0] + 150, player_start_pos[1] + 50),
        groups=[all_sprites, npc_sprites],
        dialogue_lines=[
            "Eh, kamu pendatang baru ya?",
            "Kalau lapar atau butuh logistik, mampir ke warung ibu ya.",
            "Tapi hati-hati, malam-malam sekarang suasananya agak beda...",
        ],
        color=(200, 120, 60),
    )

    remaja_desa = NPC(
        name="Remaja Desa",
        pos=(player_start_pos[0] - 200, player_start_pos[1] - 50),
        groups=[all_sprites, npc_sprites],
        dialogue_lines=[
            "Bro, desa sini kelihatannya tenang, tapi belakang bukit beda cerita.",
            "Kalau mau latihan, coba jalan ke utara. Katanya ada pos penjaga juga.",
        ],
        color=(60, 120, 200),
    )

    # state dialog
    dialog_active = False
    current_npc = None
    current_dialog_lines = []
    dialog_index = 0

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    # kalau lagi dialog → tutup dialog
                    if dialog_active:
                        dialog_active = False
                        current_npc = None
                        current_dialog_lines = []
                        dialog_index = 0
                    else:
                        # kalau nggak dialog → keluar game
                        running = False

                # kalau lagi dialog, Space/Enter buat lanjut
                if dialog_active and event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    dialog_index += 1
                    if dialog_index >= len(current_dialog_lines):
                        dialog_active = False
                        current_npc = None
                        current_dialog_lines = []
                        dialog_index = 0

        keys = pygame.key.get_pressed()

        if not dialog_active:
            # update semua sprite (player + npc + tile)
            all_sprites.update(dt)

            # cek interaksi dengan NPC pakai tombol E
            if keys[pygame.K_e]:
                # cari NPC yang dekat dengan player
                interacted = False
                for npc in npc_sprites:
                    # inflate nambah area interaksi
                    if npc.rect.colliderect(player.rect.inflate(60, 60)):
                        dialog_active = True
                        current_npc = npc
                        current_dialog_lines = npc.dialogue_lines
                        dialog_index = 0
                        interacted = True
                        break

        # drawing
        all_sprites.custom_draw(player)

        # kalau lagi dialog, gambar box di bawah layar
        if dialog_active and current_npc is not None:
            box_margin = 40
            box_height = 160
            box_rect = pygame.Rect(
                box_margin,
                HEIGHT - box_height - box_margin,
                WIDTH - 2 * box_margin,
                box_height,
            )

            # background dialog
            pygame.draw.rect(screen, (0, 0, 0), box_rect)
            pygame.draw.rect(screen, (255, 255, 255), box_rect, 2)

            # nama NPC
            name_surface = name_font.render(current_npc.name, True, (255, 255, 0))
            screen.blit(
                name_surface,
                (box_rect.x + 20, box_rect.y + 15),
            )

            # text dialog
            if 0 <= dialog_index < len(current_dialog_lines):
                text = current_dialog_lines[dialog_index]
            else:
                text = ""

            text_surface = dialog_font.render(text, True, (255, 255, 255))
            screen.blit(
                text_surface,
                (box_rect.x + 20, box_rect.y + 60),
            )

            # hint kecil
            hint_surface = dialog_font.render(
                "[Space/Enter] lanjut  |  [Esc] tutup", True, (200, 200, 200)
            )
            screen.blit(
                hint_surface,
                (box_rect.x + 20, box_rect.bottom - 35),
            )

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()

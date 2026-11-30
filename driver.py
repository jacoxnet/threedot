import sys
import pygame
from pygame.locals import (
    QUIT,
    KEYDOWN,
    MOUSEBUTTONDOWN,
    USEREVENT,
    K_ESCAPE,
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
    K_1,
    K_2,
    K_p,
    K_a,
    K_r,
)
from board import Board
from display import DisplayBoard
from game_maps import game_maps


PLAYGAME = 4
AUTO_SOLVE_DELAY_MS = 400
AUTO_STEP_EVENT = USEREVENT + 1

KEY_TO_MOVE = {
    K_UP: "↑",
    K_DOWN: "↓",
    K_LEFT: "←",
    K_RIGHT: "→",
}


def start_auto_solve(board, screen):
    """Compute solution and start the 400 ms step timer, returning (mode, moves)."""
    solution = board.find_path()
    screen.draw_board()
    if not solution:
        screen.draw_status_banner("No solution! Press R for menu")
        return "done", []
    pygame.time.set_timer(AUTO_STEP_EVENT, AUTO_SOLVE_DELAY_MS)
    return "auto", list(solution)


def reset_to_menu():
    """Stop any auto-solve timer and return a fresh board, screen, and menu rects."""
    pygame.time.set_timer(AUTO_STEP_EVENT, 0)
    board = Board(game_maps[PLAYGAME])
    screen = DisplayBoard(board)
    play_rect, auto_rect = screen.draw_mode_menu()
    return board, screen, play_rect, auto_rect, "menu", []


if __name__ == "__main__":
    pygame.init()
    pygame.display.set_caption("Three Dot Game")
    clock = pygame.time.Clock()

    board, screen, play_rect, auto_rect, mode, pending_moves = reset_to_menu()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False
                elif event.key == K_r:
                    board, screen, play_rect, auto_rect, mode, pending_moves = reset_to_menu()
                elif mode == "menu":
                    if event.key in (K_1, K_p):
                        mode = "play"
                        screen.draw_board()
                    elif event.key in (K_2, K_a):
                        mode, pending_moves = start_auto_solve(board, screen)
                elif mode == "play":
                    if event.key in KEY_TO_MOVE:
                        board.move(KEY_TO_MOVE[event.key])
                        screen.draw_board()
                        if board.get_node() == board.get_finish():
                            mode = "done"
                            screen.draw_status_banner("Solved! Press R for menu")
                    elif event.key == K_a:
                        mode, pending_moves = start_auto_solve(board, screen)
            elif event.type == MOUSEBUTTONDOWN and event.button == 1 and mode == "menu":
                if play_rect.collidepoint(event.pos):
                    mode = "play"
                    screen.draw_board()
                elif auto_rect.collidepoint(event.pos):
                    mode, pending_moves = start_auto_solve(board, screen)
            elif event.type == AUTO_STEP_EVENT and mode == "auto":
                if pending_moves:
                    board.move(pending_moves.pop(0))
                    screen.draw_board()
                if not pending_moves:
                    pygame.time.set_timer(AUTO_STEP_EVENT, 0)
                    mode = "done"
                    screen.draw_status_banner("Solved! Press R for menu")

        clock.tick(60)

    pygame.quit()
    sys.exit()

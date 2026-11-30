import pygame
from constants import RED, GREEN, YELLOW, GRAY, WHITE, BLACK, SQSIZE, SQPADDING
from board import Board

class DisplayBoard:

    def __init__(self, board: Board):
        self.board = board
        self.width = board.cols * SQSIZE
        self.height = board.rows * SQSIZE
        self.win = pygame.display.set_mode((self.width, self.height))
        self.win.fill(BLACK)
        self.draw_board()
        
        
    def draw_board(self):
        self.win.fill(BLACK)
        for row in range(self.board.rows):
            for col in range(self.board.cols):
                x = col * SQSIZE + SQPADDING // 2
                y = row * SQSIZE + SQPADDING // 2
                pygame.draw.rect(self.win, GRAY, (x, y, SQSIZE - SQPADDING, SQSIZE - SQPADDING))
                pygame.draw.rect(self.win, BLACK, (x, y, SQSIZE - SQPADDING, SQSIZE - SQPADDING), width=2)    
        # first draw targets
        for piece in "rgy":
            self.draw_piece(piece)
        for piece in "RGY":
            self.draw_piece(piece)
        # next draw obstacles
        self.draw_piece("*")
        pygame.display.update()
        
    def draw_piece(self, piece):
        if piece in "RGYrgy":
            radius = SQSIZE // 2 - SQPADDING 
            center_x = self.board.get_piece(piece)[1] * SQSIZE + SQSIZE // 2
            center_y = self.board.get_piece(piece)[0] * SQSIZE + SQSIZE // 2
            pygame.draw.circle(self.win, self.board.get_color(piece), (center_x, center_y), radius)
            if piece in "rgy":
                pygame.draw.circle(self.win, WHITE, (center_x, center_y), radius - SQPADDING)
        elif piece == "*":
        # cycle through tuples in map for obstacles
            for item in self.board.map[piece]:
                x = item[1] * SQSIZE + (2 * SQPADDING)
                y = item[0] * SQSIZE + (2 * SQPADDING)
                pygame.draw.rect(self.win, BLACK, (x, y, SQSIZE - (4 * SQPADDING), SQSIZE - (4 * SQPADDING)))

    def draw_mode_menu(self):
        """Draw mode selection overlay and return (you_play_rect, auto_solve_rect)."""
        self.draw_board()
        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 165))
        self.win.blit(overlay, (0, 0))

        title_font = pygame.font.Font(None, 32)
        btn_font = pygame.font.Font(None, 26)

        title = title_font.render("Choose Mode", True, WHITE)
        self.win.blit(title, title.get_rect(center=(self.width // 2, self.height // 2 - 52)))

        btn_w, btn_h = 170, 40
        play_rect = pygame.Rect(0, 0, btn_w, btn_h)
        play_rect.center = (self.width // 2, self.height // 2 - 8)
        auto_rect = pygame.Rect(0, 0, btn_w, btn_h)
        auto_rect.center = (self.width // 2, self.height // 2 + 44)

        for rect, label, bg in (
            (play_rect, "1. You Play", (46, 125, 50)),
            (auto_rect, "2. Auto Solve", (25, 118, 210)),
        ):
            pygame.draw.rect(self.win, bg, rect, border_radius=6)
            pygame.draw.rect(self.win, WHITE, rect, width=2, border_radius=6)
            txt = btn_font.render(label, True, WHITE)
            self.win.blit(txt, txt.get_rect(center=rect.center))

        pygame.display.update()
        return play_rect, auto_rect

    def draw_status_banner(self, message):
        """Draw a centered status banner over the current board."""
        font = pygame.font.Font(None, 28)
        txt = font.render(message, True, WHITE)
        pad_x, pad_y = 20, 10
        box = pygame.Rect(0, 0, txt.get_width() + pad_x * 2, txt.get_height() + pad_y * 2)
        box.center = (self.width // 2, self.height // 2)
        pygame.draw.rect(self.win, (30, 30, 30), box, border_radius=6)
        pygame.draw.rect(self.win, WHITE, box, width=2, border_radius=6)
        self.win.blit(txt, txt.get_rect(center=box.center))
        pygame.display.update()

        
    def __repr__(self):
        return str(self.board.map)
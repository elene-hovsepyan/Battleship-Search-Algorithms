import pygame

import Model_ENGINE


# =============================================================================
# LAYOUT CONSTANTS
# =============================================================================

SQ_SIZE = 40
LR_MARGIN = SQ_SIZE * 4
UD_MARGIN = SQ_SIZE
EDGE_MARGIN = SQ_SIZE // 4

WIDTH = SQ_SIZE * 20 + LR_MARGIN
HEIGHT = SQ_SIZE * 20 + UD_MARGIN


# =============================================================================
# COLORS
# =============================================================================

BACKGROUND = (40, 60, 60)
GRID_COLOR = (255, 255, 255)
SHIP_COLOR = (255, 165, 0)
BLUE = (50, 150, 200)
RED = (250, 100, 50)

SEARCH_COLORS = {
    "U": BACKGROUND,
    "M": BLUE,
    "H": SHIP_COLOR,
    "S": RED,
}


# =============================================================================
# PYGAME RESOURCES
#
# Do not initialize Pygame display or font resources while this module is
# imported. App_GUI imports this module from a Tkinter application, and
# import-time initialization can cause macOS GUI conflicts.
# =============================================================================

SCREEN = None
font_game = None
font_game_over = None


# =============================================================================
# DRAWING HELPERS
# =============================================================================

def draw_grid(player, left=0, top=0, search=False):
    """Draw a 10x10 board, optionally including search-state markers."""
    if SCREEN is None:
        return

    for row in range(10):
        for column in range(10):
            x = int(left + column * SQ_SIZE)
            y = int(top + row * SQ_SIZE)

            square = pygame.Rect(x, y, SQ_SIZE, SQ_SIZE)
            pygame.draw.rect(SCREEN, GRID_COLOR, square, width=2)

            if search:
                state = player.search[row][column]
                marker_color = SEARCH_COLORS.get(state, BACKGROUND)
                center = (x + SQ_SIZE // 2, y + SQ_SIZE // 2)
                pygame.draw.circle(
                    SCREEN,
                    marker_color,
                    center,
                    SQ_SIZE // 3,
                )


def draw_ships(player, left=0, top=0):
    """Draw all ships belonging to a player."""
    if SCREEN is None:
        return

    for ship in player.ships:
        x = int(left + ship.column * SQ_SIZE + EDGE_MARGIN)
        y = int(top + ship.row * SQ_SIZE + EDGE_MARGIN)

        if ship.orientation == "h":
            ship_width = int(ship.size * SQ_SIZE - 2 * EDGE_MARGIN)
            ship_height = int(SQ_SIZE - 2 * EDGE_MARGIN)
        else:
            ship_width = int(SQ_SIZE - 2 * EDGE_MARGIN)
            ship_height = int(ship.size * SQ_SIZE - 2 * EDGE_MARGIN)

        ship_rect = pygame.Rect(x, y, ship_width, ship_height)
        pygame.draw.rect(
            SCREEN,
            SHIP_COLOR,
            ship_rect,
            border_radius=20,
        )


def mouse_to_cell(mx, my, left, top):
    """Convert mouse coordinates into a board cell."""
    if mx < left or my < top:
        return None

    if mx >= left + 10 * SQ_SIZE or my >= top + 10 * SQ_SIZE:
        return None

    column = int((mx - left) // SQ_SIZE)
    row = int((my - top) // SQ_SIZE)
    return row, column


def draw_cover(left, top, text="HIDDEN"):
    """Cover a ship board so the opposing player cannot see it."""
    if SCREEN is None or font_game is None:
        return

    cover_width = 10 * SQ_SIZE - 4
    cover_height = 10 * SQ_SIZE - 4

    cover = pygame.Surface((cover_width, cover_height), pygame.SRCALPHA)
    cover.fill((36, 54, 54, 255))
    SCREEN.blit(cover, (int(left), int(top)))

    label = font_game.render(text, True, GRID_COLOR)
    label_rect = label.get_rect(
        center=(
            int(left + cover_width / 2),
            int(top + cover_height / 2),
        )
    )
    SCREEN.blit(label, label_rect)


def draw_divider_and_labels():
    """Draw the center divider and player labels."""
    if SCREEN is None or font_game is None:
        return

    separator_x = int(EDGE_MARGIN + 10 * SQ_SIZE + LR_MARGIN / 2)
    top_board_end = int(EDGE_MARGIN + 10 * SQ_SIZE)
    bottom_board_start = int(10 * SQ_SIZE + UD_MARGIN - EDGE_MARGIN)

    pygame.draw.line(
        SCREEN,
        GRID_COLOR,
        (separator_x - 8, EDGE_MARGIN),
        (separator_x - 8, top_board_end - 2),
        width=6,
    )
    pygame.draw.line(
        SCREEN,
        GRID_COLOR,
        (separator_x - 8, bottom_board_start + 2),
        (separator_x - 8, HEIGHT - EDGE_MARGIN),
        width=6,
    )

    gap_center_y = int((top_board_end + bottom_board_start) / 2)

    def draw_label(text, center_x):
        surface = font_game.render(text, True, GRID_COLOR)
        rect = surface.get_rect(center=(center_x, gap_center_y))
        SCREEN.blit(surface, rect)

    player_1_center_x = int(EDGE_MARGIN + 5 * SQ_SIZE)
    player_2_center_x = int(
        10 * SQ_SIZE + LR_MARGIN - EDGE_MARGIN + 5 * SQ_SIZE
    )

    draw_label("P1", player_1_center_x)
    draw_label("P2", player_2_center_x)


def _make_game(seed, start_turn):
    """Create a fresh game with a validated starting player."""
    game = Model_ENGINE.Game(seed)
    game.turn = start_turn
    return game


# =============================================================================
# CALLABLE ENTRY POINT
# =============================================================================

def start_human_game(
    AI_enabled=True,
    AI_type=5.1,
    AI_delay_ms=300,
    show_ship_covers=True,
    start_turn=2,
    SEED=None,
):
    """Start an interactive Battleship game."""
    global SCREEN, font_game, font_game_over

    if start_turn not in (1, 2):
        raise ValueError("start_turn must be either 1 or 2.")

    try:
        AI_delay_ms = max(0, int(AI_delay_ms))
    except (TypeError, ValueError) as exc:
        raise ValueError("AI_delay_ms must be a non-negative integer.") from exc

    if not pygame.get_init():
        pygame.init()

    if not pygame.font.get_init():
        pygame.font.init()

    pygame.display.set_caption("Battleship")
    SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))

    font_game = pygame.font.SysFont("Arial", 22)
    font_game.set_bold(True)

    font_game_over = pygame.font.SysFont("Arial", 85)
    font_game_over.set_bold(True)

    clock = pygame.time.Clock()
    game = _make_game(SEED, start_turn)

    running = True
    paused = False
    ai_next_move_at = pygame.time.get_ticks() + AI_delay_ms

    p1_search_left = EDGE_MARGIN
    p1_search_top = EDGE_MARGIN

    p2_ships_left = 10 * SQ_SIZE + LR_MARGIN - EDGE_MARGIN
    p2_ships_top = EDGE_MARGIN

    p1_ships_left = EDGE_MARGIN
    p1_ships_top = 10 * SQ_SIZE + UD_MARGIN - EDGE_MARGIN

    p2_search_left = 10 * SQ_SIZE + LR_MARGIN - EDGE_MARGIN
    p2_search_top = 10 * SQ_SIZE + UD_MARGIN - EDGE_MARGIN

    try:
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    break

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                        break

                    if event.key == pygame.K_SPACE:
                        paused = not paused
                        continue

                    if event.key == pygame.K_RETURN:
                        game = _make_game(SEED, start_turn)
                        paused = False
                        ai_next_move_at = pygame.time.get_ticks() + AI_delay_ms
                        continue

                if (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                    and not paused
                    and not game.over
                ):
                    mouse_x, mouse_y = event.pos

                    if game.turn == 1:
                        cell = mouse_to_cell(
                            mouse_x,
                            mouse_y,
                            p1_search_left,
                            p1_search_top,
                        )
                        shooter = game.player1
                    elif not AI_enabled:
                        cell = mouse_to_cell(
                            mouse_x,
                            mouse_y,
                            p2_search_left,
                            p2_search_top,
                        )
                        shooter = game.player2
                    else:
                        cell = None
                        shooter = None

                    if (
                        cell is not None
                        and shooter is not None
                        and shooter.search[cell[0]][cell[1]] == "U"
                    ):
                        game.make_move(cell)

                        if not game.over and not game.last_shot_was_hit:
                            game.turn = 2 if game.turn == 1 else 1

                        if game.turn == 2 and AI_enabled:
                            ai_next_move_at = pygame.time.get_ticks() + AI_delay_ms

            if not running:
                break

            if (
                AI_enabled
                and not paused
                and not game.over
                and game.turn == 2
            ):
                current_time = pygame.time.get_ticks()

                if current_time >= ai_next_move_at:
                    game.basic_constrainted_AI(
                        game.player2,
                        AI_type=AI_type,
                    )

                    if not game.over and not game.last_shot_was_hit:
                        game.turn = 1
                    else:
                        game.turn = 2

                    ai_next_move_at = pygame.time.get_ticks() + AI_delay_ms

            SCREEN.fill(BACKGROUND)

            draw_grid(game.player2, left=p2_ships_left, top=p2_ships_top)
            draw_grid(game.player1, left=p1_ships_left, top=p1_ships_top)

            draw_grid(
                game.player1,
                left=p1_search_left,
                top=p1_search_top,
                search=True,
            )
            draw_grid(
                game.player2,
                left=p2_search_left,
                top=p2_search_top,
                search=True,
            )

            draw_ships(game.player2, left=p2_ships_left, top=p2_ships_top)
            draw_ships(game.player1, left=p1_ships_left, top=p1_ships_top)

            draw_divider_and_labels()

            if show_ship_covers and not game.over:
                draw_cover(
                    left=p2_ships_left + 2,
                    top=p2_ships_top + 2,
                    text="Enemy Fleet",
                )

                if not AI_enabled and game.turn == 2:
                    draw_cover(
                        left=p1_ships_left + 2,
                        top=p1_ships_top + 2,
                        text="Enemy Fleet",
                    )

            if paused:
                turn_text = "PAUSED"
            elif game.turn == 1:
                turn_text = "PLAYER 1 TURN"
            else:
                turn_text = "PLAYER 2 TURN"

            turn_surface = font_game.render(turn_text, True, GRID_COLOR)
            turn_rect = turn_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            SCREEN.blit(turn_surface, turn_rect)

            if game.over:
                winner_text = (
                    "PLAYER 1 WON"
                    if game.winner == 1
                    else "PLAYER 2 WON"
                )
                game_over_surface = font_game_over.render(
                    winner_text,
                    True,
                    GRID_COLOR,
                    SHIP_COLOR,
                )
                game_over_rect = game_over_surface.get_rect(
                    center=(WIDTH // 2, HEIGHT // 2)
                )
                SCREEN.blit(game_over_surface, game_over_rect)

            pygame.display.flip()
            clock.tick(60)

    finally:
        pygame.quit()
        SCREEN = None
        font_game = None
        font_game_over = None
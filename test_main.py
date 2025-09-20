import pytest
import pygame
from Main import Game, STATE_PLAY, STATE_GAME_OVER

# Basic setup for Pygame if needed by the tests
@pytest.fixture
def game():
    g = Game()
    # Manually set the state to PLAY to bypass the start screen
    g.state = STATE_PLAY
    g.last_tick = pygame.time.get_ticks()
    return g

def test_click_miss_is_game_over(game: Game):
    """Test that clicking outside the rabbit when it's visible ends the game."""
    game.rabbit_visible = True
    # Choose a click position far from the rabbit's actual location
    # The rabbit is at (game.current_row, game.current_col)
    # We can click at a position that is guaranteed to be a miss.
    # The grid is 5x5, so let's click at a pixel that can't be in any hole.
    click_pos = (0, 0) # Top-left corner of the screen
    game.register_click(click_pos)
    assert game.state == STATE_GAME_OVER

def test_click_when_not_visible_is_not_game_over(game: Game):
    """Test that clicking when the rabbit is NOT visible does NOT end the game."""
    game.rabbit_visible = False
    click_pos = (450, 350)  # Center of the screen
    game.register_click(click_pos)
    assert game.state == STATE_PLAY

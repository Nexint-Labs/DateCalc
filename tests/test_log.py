
import pytest
from functions.log import centered
from functions.log import strip_ANSI_colors

def test_centered_blank() -> None:
    """
    Test blank input
    """
    
    actual = centered()
    expected = ""
    assert actual == expected
    
def test_centered_dash() -> None:
    """
    Test dash input
    """
    
    actual = centered(None, "-")
    expected = "----------------------------------------------------"
    assert actual == expected
    
def test_centered_dash_custom_even() -> None:
    """
    Test dash input (custom length)
    """
    
    actual = centered(None, "-", 4)
    expected = "----"
    assert actual == expected
    
def test_centered_dash_custom_odd() -> None:
    """
    Test dash input (custom length)
    """
    
    actual = centered(None, "-", 3)
    expected = "---"
    assert actual == expected
    
def test_centered_text_even() -> None:
    """
    Test centered text input (Even)
    """
    
    actual = centered("Test", None, 6)
    expected = " Test "
    assert actual == expected
    
def test_centered_text_odd() -> None:
    """
    Test odd centered text
    """
    
    actual = centered("Tes", None, 6)
    expected = "  Tes "
    assert actual == expected
    
def test_centered_size_lower() -> None:
    """
    Test wack length (hope it doesnt crash)
    """
    
    actual = centered("Tes", None, 1)
    expected = "Tes"
    assert actual == expected
    
def test_centered_size_exact() -> None:
    """
    Test exact size
    """
    
    actual = centered("Tes", None, 3)
    expected = "Tes"
    assert actual == expected
    
def test_centered_size_plus_one() -> None:
    """
    Test exact size plus one
    """
    
    actual = centered("Tes", None, 4)
    expected = "Tes "
    assert actual == expected
    
def test_centered_text_size_even() -> None:
    """
    Test centered text input (Even)
    """
    
    actual = centered("Test", "-", 8)
    expected = "- Test -"
    assert actual == expected
    
def test_centered_text_size_odd() -> None:
    """
    Test centered text input (Odd)
    """
    
    actual = centered("Tests", "-", 8)
    expected = "- Tests "
    assert actual == expected
    
def test_centered_text_total_size_odd() -> None:
    """
    Test total size odd
    """
    
    actual = centered("Tests", "-", 9)
    expected = "- Tests -"
    assert actual == expected
    
def test_centered_text_ansi() -> None:
    """
    Test ANSI
    """
    
    actual = centered("Test  \x1b[38;2;255;255;255mT\x1b[38;2;255;255;255me\x1b[38;2;255;255;255ms\x1b[38;2;255;255;255mt\x1b[0m", "-", 14)
    expected = "- Test  \x1b[38;2;255;255;255mT\x1b[38;2;255;255;255me\x1b[38;2;255;255;255ms\x1b[38;2;255;255;255mt\x1b[0m -"
    assert actual == expected

def test_strip_ANSI_colors() -> None:
    """
    Test Stripped ANSI function
    """
    
    actual = strip_ANSI_colors("\x1b[38;2;255;255;255mT\x1b[38;2;255;255;255me\x1b[38;2;255;255;255ms\x1b[38;2;255;255;255mt\x1b[0m")
    expected = "Test"
    assert actual == expected

def test_strip_ANSI_colors_none() -> None:
    """
    Test Stripped ANSI function (no ansi)
    """
    
    actual = strip_ANSI_colors("Test")
    expected = "Test"
    assert actual == expected

def test_strip_ANSI_colors_some() -> None:
    """
    Test Stripped ANSI function (some ansi)
    """
    
    actual = strip_ANSI_colors("\x1b[38;2;255;255;255mT\x1b[38;2;255;255;255mest")
    expected = "Test"
    assert actual == expected
    

if __name__ == '__main__':
    pytest.main(['test_log.py'])
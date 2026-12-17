import math
import re

BLANK = " "
DEFAULT_SIZE = 52

def strip_ANSI_colors(txt: str) -> str:
    """
    Remove ANSI color escapes from string.
    https://www.reddit.com/r/learnpython/comments/1onbjfp/why_length_of_colored_string_is_longer_than_same/
    we love searching random reddit for this btw LOL
    """
    return re.sub(r"\x1b\[[0-9;]*m", "", txt)

def centered(output: str | None = None, symbol: str | None = None, size: int | None = None) -> str:
    """
    Return centered text! (FINALLY)
    
    >>> centered(None, "-")
    ----------------------------------------------------
    >>> centered("Test", "-")
    ----------------------- Test -----------------------
    """
    
    # forced type conversion lol (no errors)
    # these go first for some reason
    if type(size) is not int:
        size = DEFAULT_SIZE
    if type(symbol) is not str:
        symbol = " "
    
    # basically centering
    if type(output) is not str:
        if symbol == " ":
            return ""
        returned_output = ""
        for _ in range(size):
            returned_output += symbol
        return returned_output
    
    # what
    output_size = math.floor(len(strip_ANSI_colors(output)) / 2) + 1
    left = ""
    right = ""
        
    for _ in range(math.floor(size / 2) - output_size):
        left += symbol
    
    # Correct for odd integers
    if(len(strip_ANSI_colors(output)) % 2 == 1):
        output_size += 1
    
    # Right Side
    for _ in range(math.ceil(size / 2) - output_size):
        right += symbol
    
    blank_left = BLANK
    blank_right = BLANK
    if size <= len(strip_ANSI_colors(output)) + 1:
        blank_left = ""
    if size <= len(strip_ANSI_colors(output)):
        blank_right = ""
    returned_output = left + blank_left + output + blank_right + right
        
    return returned_output

def gradient(output: str, start: str, end: str | None = None) -> str:
    """
    Return a little gradient! :)
    
    >>> gradient("Test", "FFFFFF", "FFFFFF")
    Test
    """
    if end == None:
        end = start
        
    # real idk why this exists
    start_r = int(start[0:2], 16)
    start_g = int(start[2:4], 16)
    start_b = int(start[4:6], 16)
    end_r = int(end[0:2], 16)
    end_g = int(end[2:4], 16)
    end_b = int(end[4:6], 16)
    
    printed = ""
    
    for i, char in enumerate(output):
        # what is this bro
        # this is just bull
        # idk why this works but it does
        # wack bypass trust
        diff_r = round(((end_r - start_r) / (len(output) - 1)) * i)
        diff_g = round(((end_g - start_g) / (len(output) - 1)) * i)
        diff_b = round(((end_b - start_b) / (len(output) - 1)) * i)
        printed += f"\033[38;2;{start_r + diff_r};{start_g + diff_g};{start_b + diff_b}m{char}"
    printed += "\033[0m"
    
    return printed
        

def info(output: str) -> None:
    """
    Print an info statement lol
    
    >>> info("Test")
    [INFO] Test
    """
    
    print(gradient("[INFO]", "FFFFFF", None), output)
    return None
    
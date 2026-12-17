import math

BLANK = " "
DEFAULT_SIZE = 52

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
    
    # these come next ok
    if type(output) is not str:
        returned_output = ""
        for _ in range(size):
            returned_output += symbol
        return returned_output
    
    # what
    output_size = math.floor(len(output) / 2) + 1
    left = ""
    right = ""
    
    # Left side
    for _ in range(math.floor(size / 2) - output_size):
        left += symbol
    
    # Correct the right side for odd integers
    if(len(output) % 2 == 1):
        output_size += 1
    
    # Right Side
    for _ in range(math.ceil(size / 2) - output_size):
        right += symbol
    returned_output = left + BLANK + output + BLANK + right
        
    return returned_output
        


if __name__ == "__main__":
    print(centered("Welcome", "-"))
    print(centered("Welcome to DateCalc!"))
    print(centered("Calculate your chances of"))
    print(centered("finding a girlfriend!~"))
    print(centered("Nex 2026", "-"))
    name = input("Enter your name: ")
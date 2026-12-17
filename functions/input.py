import sys
from functions.log import gradient

PROMPT_TEXT = "DateCalc > "
PROMPT_COLOR = "FFcccc"

def prompt(output: str | None = None) -> str:
    """
    Receive a users input with type safety
    """
    if output == None:
        output = PROMPT_TEXT
    
    valid = False
    result = ""
    while(not valid):
        try:
            result = input(gradient(output, PROMPT_COLOR))
        except KeyboardInterrupt:
            print()
            print(f"{gradient("Ctrl-C Pressed.", "CCFFFF", "FFCCFF")}")
            print("Exiting safely...")
            sys.exit(1)
        if not result == "":
            valid = True
    return result
        
    
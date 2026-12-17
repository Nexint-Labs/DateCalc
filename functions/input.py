import sys
from functions.log import gradient

def prompt(output: str) -> str:
    """
    Receive a users input with type safety
    """
    
    valid = False
    result = ""
    while(not valid):
        try:
            result = input(output)
        except KeyboardInterrupt:
            print()
            print(f"{gradient("Ctrl-C Pressed.", "CCFFFF", "FFCCFF")}")
            print("Exiting safely...")
            sys.exit(1)
        if not result == "":
            valid = True
    return result
        
    
def prompt(output: str) -> str:
    """
    Receive a users input with type safety
    """
    
    valid = False
    result = ""
    while(not valid):
        result = input(output)
        if not result == "":
            valid = True
    return result
        
    
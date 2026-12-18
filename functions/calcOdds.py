
from random import random
import math

def calcOdds(name_1: str, name_2: str, odds: str | None = None) -> float:
    """
    Calculate odds with randomness!
    
    >>> calcOdds("asdf", "asd")
    10.2
    """
    
    # Define letters
    total_letters = 0 # Total Letter Combos
    same_letters = 0 # Same Letters
    
    if odds == None:
        odds = "1"
    
    diff = 1/float(odds)
    total_letters += len(name_1)
    total_letters += len(name_2)
    
    # First Name (same letters)
    for i in range(len(name_1)):
        
        # why a boolean help
        same = False
        for j in range(len(name_2)):
            if name_1[i].lower() == name_2[j].lower() and same == False:
                same_letters += 1
                same = True
                
    # Second Name (same letters)
    for i in range(len(name_2)):
        same = False
        for j in range(len(name_1)):
            if name_2[i].lower() == name_1[j].lower() and same == False:
                same_letters += 1
                same = True
                
    # randomization code
    rand = random()
    rand /= (total_letters + 1)
    rand += ((same_letters) / (total_letters + 1))
    rand = math.pow(rand, diff) # manipulation to do whatever
    rand = rand * 100
    rand = round(rand, 2)
    return rand
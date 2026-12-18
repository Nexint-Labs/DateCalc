from functions.log import centered
from functions.log import gradient
from functions.input import prompt
from random import random
import math
import functions.log as log
import sys

if __name__ == "__main__":
    
    # introduction
    log.info(centered(f"{gradient("Welcome", "ccFFFF", "FFccFF")}", "-"))
    log.info(centered(f"Welcome to {gradient("DateCalc!", "FFcccc")} <3"))
    log.info(centered("Calculate your chances of"))
    log.info(centered(f"finding a {gradient("girlfriend", "ccFFFF", "FFccFF")}!~"))
    log.info(centered(f"{gradient("Nex 2026", "FFcccc")}", "-"))
    
    # Prompt
    log.info(gradient("Please enter your name:", "ccFFFF", "FFccFF"))
    name_1 = prompt()
    log.info(f"Your name is: {gradient(name_1, "ccFFFF", "FFccFF")}")
    log.info(gradient("Please enter your potential partner's name:", "ccFFFF", "FFccFF"))
    name_2 = prompt()
    log.info(f"Your potential partner's name is: {gradient(name_2, "ccFFFF", "FFccFF")}")
    
    # same name not allowed
    if name_1.lower() == name_2.lower():
        log.warn(f"You cannot date yourself. Safely exiting.")
        sys.exit(1)
    
    # Define letters
    total_letters = 0 # Total Letter Combos
    same_letters = 0 # Same Letters
    param_1 = sys.argv[1]
    
    if param_1 == "":
        param_1 = 1
    
    diff = 1/float(param_1)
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
    
    # output
    log.info(f"{gradient(name_1, "ccFFFF", "FFccFF")}'s odds of dating {gradient(name_2, "FFcccc")} are approx. {rand}%!")
    if rand < 5:
        log.info(f"{gradient(name_1, "ccFFFF", "FFccFF")} does NOT have a chance...")
    elif rand < 50:
        log.info(f"{gradient(name_1, "ccFFFF", "FFccFF")} has a good chance...")
    elif rand < 75:
        log.info(f"{gradient(name_1, "FFcccc")} should totally go for it!")
    else:
        log.info(f"{gradient(name_1, "FFcccc")}, PLEASE go for it!")
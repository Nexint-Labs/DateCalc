from functions.log import centered
from functions.log import gradient
from functions.input import prompt
from random import random
import functions.log as log
import sys

if __name__ == "__main__":
    log.info(centered(f"{gradient("Welcome", "ccFFFF", "FFccFF")}", "-"))
    log.info(centered(f"Welcome to {gradient("DateCalc!", "FFcccc")} <3"))
    log.info(centered("Calculate your chances of"))
    log.info(centered(f"finding a {gradient("girlfriend", "ccFFFF", "FFccFF")}!~"))
    log.info(centered(f"{gradient("Nex 2026", "FFcccc")}", "-"))
    log.info(gradient("Please enter your name:", "ccFFFF", "FFccFF"))
    name_1 = prompt()
    log.info(f"Your name is: {gradient(name_1, "ccFFFF", "FFccFF")}")
    log.info(gradient("Please enter her/his/their name:", "ccFFFF", "FFccFF"))
    name_2 = prompt()
    log.info(f"Your potential partner's name is: {gradient(name_2, "ccFFFF", "FFccFF")}")
    if name_1 == name_2:
        log.warn(f"You cannot date yourself. Safely exiting.")
        sys.exit(1)
    total_letters = 0 # Total Letter Combos
    same_letters = 0 # Same Letters
    
    total_letters += len(name_1)
    total_letters += len(name_2)
    
    # First Name
    for i in range(len(name_1)):
        
        # why a boolean help
        same = False
        for j in range(len(name_2)):
            if name_1[i] == name_2[j] and same == False:
                same_letters += 1
                same = True
                
    # Second Name
    for i in range(len(name_2)):
        same = False
        for j in range(len(name_1)):
            if name_2[i] == name_1[j] and same == False:
                same_letters += 1
                same = True
    
    # random outdated code
    # for i in range(len(name_1)):
        # total_letters += 1
        # if name_1[i] not in diff_letters:
            # diff_letters.append(name_1[i])
        # for j in range(len(name_2)):
            # if name_2[j] not in diff_letters:
                # diff_letters.append(name_2[j])
            # if(name_1[i] == name_2[j]):
                # same_letters += 1
    rand = random() * 100
    rand /= (total_letters + 1)
    rand += ((same_letters) / (total_letters + 1)) * 100
    log.info(f"{name_1}'s odds of dating {name_2} are approx. ${rand} percent!")
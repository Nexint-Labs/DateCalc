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
    total_letters = 0
    same_letters = 0
    
    for i in range(len(name_1)):
        total_letters += 1
        for j in range(len(name_2)):
            if(name_1[i] == name_2[j]):
                same_letters += 1
    rand = random() * 100
    rand /= total_letters
    rand += ((same_letters - 1) / total_letters) * 100
    log.info(f"{name_1}'s odds of dating {name_2} are approx. ${rand} percent!")
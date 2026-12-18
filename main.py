from functions.log import centered
from functions.log import gradient
from functions.input import prompt
from functions.calcOdds import calcOdds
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
    
    # log.info(gradient("Please enter your religion:", "ccFFFF", "FFccFF"))
    # name_1 = prompt()
    # log.info(f"Your religion is: {gradient(name_1, "ccFFFF", "FFccFF")}")
    # log.info(gradient("Please enter your potential partner's religion:", "ccFFFF", "FFccFF"))
    # name_2 = prompt()
    # log.info(f"Your potential partner's religion is: {gradient(name_2, "ccFFFF", "FFccFF")}")
    
    # same name not allowed
    if name_1.lower() == name_2.lower():
        log.warn(f"You cannot date yourself. Safely exiting.")
        sys.exit(1)
    
    param_1 = None
    if len(sys.argv) > 1:
        param_1 = sys.argv[1]
    
    if type(param_1) is not str:
        param_1 = "1"
    
    rand = calcOdds(name_1, name_2, param_1)
    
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
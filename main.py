from functions.log import centered
from functions.log import gradient
from functions.input import prompt
import functions.log as log

if __name__ == "__main__":
    log.info(centered("Welcome", "-"))
    log.info(centered(f"Welcome to {gradient("DateCalc!", "FFcccc")} <3"))
    log.info(centered("Calculate your chances of"))
    log.info(centered(f"finding a {gradient("girlfriend", "ccFFFF", "FFccFF")}!~"))
    log.info(centered("Nex 2026", "-"))
    log.info(gradient("Please enter your name:", "ccFFFF", "FFccFF"))
    name = prompt()
    log.info(f"Your name is: {gradient(name, "ccFFFF", "FFccFF")}")
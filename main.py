from functions.log import centered
import functions.log as log

if __name__ == "__main__":
    log.info(centered("Welcome", "-"))
    log.info(centered("Welcome to DateCalc!"))
    log.info(centered("Calculate your chances of"))
    log.info(centered("finding a girlfriend!~"))
    log.info(centered("Nex 2026", "-"))
    name = input("Enter your name: ")
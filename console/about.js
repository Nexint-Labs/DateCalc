const { gradient } = require("@nexint/lumina/core/gradient");
const { log } = require("@nexint/lumina/core/log.mjs");

module.exports = {
    // Example of a help menu given by Lumina
    // Input: none
    // Expected Return: An array of strings.
    help() {
        return [
            'DateCalc:',
            `/calc <name 1> <name 2>: Calculate your odds`,
            `of dating <name2>!`
        ];
    },
    // Example of a command in the CLI (command line) of Lumina
    // Input: command given by Lumina
    // Expected Return: true or false depending on if the command was valid or not. Otherwise, this breaks the code used to determine if a command is valid or not.
    async command(command) {
        switch (command.split(" ")[0].toLowerCase()) {
            case "/calc": // Prints various things. This mostly serves as a developer command.
                
                let name1;
                if (command.split(" ")[1] != undefined) {
                    name1 = command.split(" ")[1].toLowerCase();
                } else {
                    log.warn("You cannot calculate the odds of someone who does not exist.")
                    return true;
                }
                
                let name2
                if (command.split(" ")[2] != undefined) {
                    name2 = command.split(" ")[2].toLowerCase();
                } else {
                    log.warn("You cannot calculate the odds of dating yourself.")
                    return true;
                }

                if (name1 == name2) {
                    log.warn("You cannot calculate the odds of dating yourself.")
                    return true;
                }

                let totalLetters = 0;
                let sameLetters = 0;

                totalLetters += name1.length
                totalLetters += name2.length

                for (let i = 0; i < name1.length; i++) {
                    same = false
                    for (let j = 0; j < name2.length; j++) {
                        if (name1.charAt(i) == name2.charAt(j) && same == false) {
                            sameLetters += 1;
                            same = true
                        }
                    }
                }
                
                for (let i = 0; i < name2.length; i++) {
                    same = false
                    for (let j = 0; j < name1.length; j++) {
                        if (name2.charAt(i) == name1.charAt(j) && same == false) {
                            sameLetters += 1;
                            same = true
                        }
                    }
                }

                let rand = Math.random() * 100
                rand /= (totalLetters + 1)
                rand += (sameLetters / (totalLetters + 1)) * 100
                log.info(`${name1}'s odds of dating ${name2} are approx. ${(rand).toFixed(2)} percent!`)
                if(rand < 5){
                    log.info(`${gradient(name1, "#ccFFFF", "#FFccFF")} does NOT have a chance...`)
                } else if(rand < 50){
                    log.info(`${gradient(name1, "#ccFFFF", "#FFccFF")} has a good chance...`)
                } else if(rand < 75){
                    log.info(`${gradient(name1, "#FFcccc", "#FFcccc")} should totally go for it!`)
                } else {
                    log.info(`${gradient(name1, "#FFcccc", "#FFcccc")}, PLEASE go for it!`)
                }

                return true;
            default:
                return false;
        }
    }
}
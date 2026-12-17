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
                for (let i = 0; i < name1.length; i++) {
                    for (let j = 0; j < name2.length; j++) {
                        totalLetters += 1;
                        if (name1.charAt(i) == name2.charAt(j)) {
                            sameLetters += 1;
                        }
                    }
                }

                let rand = Math.random() * 100
                rand /= totalLetters
                rand += ((sameLetters - 1) / totalLetters) * 100
                log.info(`${name1}'s odds of dating ${name2} are approx. ${(rand).toFixed(2)} percent!`)
                log.info(`Stats gathered from:`)
                log.info(`- ${totalLetters} total letters`)
                log.info(`- ${sameLetters} same letters`)

                return true;
            default:
                return false;
        }
    }
}
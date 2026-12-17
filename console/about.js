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
                let name_1;
                if (command.split(" ")[1] != undefined) {
                    name_1 = command.split(" ")[1].toLowerCase();
                } else {
                    log.warn("You cannot calculate the odds of someone who does not exist.")
                    return true;
                }
                let name_2
                if (command.split(" ")[2] != undefined) {
                    name_2 = command.split(" ")[2].toLowerCase();
                } else {
                    log.warn("You cannot calculate the odds of dating yourself.")
                    return true;
                }

                log.info(`Your odds of dating ${name_2} are approx. ${(Math.random() * 100).toFixed(2)} percent!`)
                
                return true;
            default:
                return false;
        }
    }
}
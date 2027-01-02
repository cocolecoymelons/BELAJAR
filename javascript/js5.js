let age = 19;
let canDrive = (age > 18) ? "Yes":"No";
console.log(canDrive);

// this is a ternary operator, which is we can write a statement and its code in a single line

//it works with first it checks the statement, is it true or false, then return the output of expressions we set after "?"

//first expression which is left is for the true statement, and the right one is for the false statement

let player_status = "IjQ023RTuVCx*j@koll90OPqyu21l";

switch(player_status) {
    case "GOD":
        console.log("A very loyal and valuable player, give the player a free skin.");
        break;
    case "BEST":
        console.log("A very good player, never cheating nor afk, and always top up. Give the player a free resources to upgrade items or heroes.");
        break;
    case "GOOD":
        console.log("A good player, frequently login and playing the game, but rarely do top ups. Keep watching on this player.");
        break;
    case "NORMAL":
        console.log("A normal player, it seems the player plays at weekend, never do top ups, and average gameplay. Don't mind this one too much.");
        break;
    case "NEW":
        console.log("A new player! Give our best event available now!");
        break;
    case "NAUGHTY":
        console.log("This player is frequently talking-trash to other players. Disable the player's chat for 12 hours and 6 matches.");
        break;
    case "BAD":
        console.log("This player is not just talking-trash, but also do afk and troll on its teammates. Deduct the player's credit scores, disable the chat for 3 days and ban the player's access on ranked games.");
        break;
    case "WARNING":
        console.log("We catches that this player cheat once in the game.Ban this player for 6 months, deduct the player three-quarters of the player's credit score, and watch the player's IP's and any suspicious login-new account date time.");
        break;
    case "ANNIHILATE":
        console.log("Ban this player right now. This player has violate every game's rules and terms, no excuses!");
        break;
    default:
        console.log("Unknown status, search for this player ID in database.")
}

//this is switch, a control flow, usefull for matching a variable for different cases.
//rather writing it with if else statement, we can use switch control flow for matching cases for one variable.

//using if else for a lot of cases is low for the computer to process, because the computer matching those cases one by one.
//also writing with switch control flow, it's easier to read the codes.

//break keyword is used for stopping the execution after the computer found the matching case. It's also preventing the 'fall-through'
//'fall through' means that the code will be executed until the last line of the block code.
//the default block in the end of the code is used for if there is no matching cases available, so the computer chooses the default to be executed.

//If multiple cases matches, the first case will be picked.

//if there is no default label, it pass the codes and continue
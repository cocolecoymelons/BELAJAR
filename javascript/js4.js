let age = 1; //declare a variable name age and assign it with number 1.
let warning = "You can drive." //declare a second variable name warning and assign it with text "You can drive."

if (age < 18) { //In here we make a if statement where if age variable is less than 18,
    warning = "You can't drive!"; // the warning variable is re-assign with value "You can't drive!"
    console.log(warning); //And then the warning variable value will be printed in the console log.
}

//but , if the if statement is not satisfied, the code below it would not be executed.

//You also can write a nested if statement
//write an if statement inside an if statement

let subscription = "ON";
let level = "LOW";

if (subscription == "ON") { //Here the statement is True
    if (level == "LOW") { //This statement also True
        console.log("Go level up noob."); //So this line will be executed
    }
}

//Now let try the different statement

if (subscription == "ON") {
    if (level == "HIGH") {
        console.log("Wow a high level player! Please get in!");
    }
    console.log("You can see that the code above is not executed!"); //It's because the second if statement is False
}

// we also can write it like this

if (subscription == "ON" && level == "LOW") {
    console.log("Go level up noob.");
} 
// && is a logical AND operator

//now let's write the else statement from our previous code

if (subscription == "OFF") {
    console.log("Hi, VIP player!") // here if the if statement condition is True, the else block of code will not be executed
} else {
    console.log("Hi, Standard player.") // But, if the if statement condition is False, the else block of code will be executed
}

// Let's write the full statement.
if (subscription == "ON") {
    if (level == "LOW") {
        console.log("I'm a low level VIP player.");
    } else if (level == "HIGH") {
        console.log("I'm a high level VIP player.");
    }
} else if (subscription == "OFF") {
    if (level == "LOW") {
        console.log("I'm a low level Standard player.");
    } else if (level == "HIGH") {
        console.log("I'm a high level Standard player.");
    }
}

// since the subscription and level variable value is ON and LOW, the output will be "I'm a low level VIP player."
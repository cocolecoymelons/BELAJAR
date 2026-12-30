//Javascript has 2 scope before Let keyword is present
//Global scope, and Function scope
let globalMeYo = 'This is a global scope variable'; // this variable is in global scope, which can be access inside functions, blocks.

function myFunction() {

    let functionMeYo = "This is a function scope variable"; // this variable is in function scope, which only can be access inside the fucntion
    console.log(globalMeYo + " " + "but i can access globalMeYo variable inside myFunction function!");
}

myFunction();
//we can't access functionMeYo variable here

{
    let blockMeYo = "This is a block scope variable";
}

//we can't access blockMeYo variable here
//we also can't access it fom the function scope, even the block scope is inside the function scope itself

{
    let outsideBlockMeYo = "Outside block yo";
    {
        let insideBlockYo = "Inside block yo";
        console.log(outsideBlockMeYo + " " + "but why am I inside this scope yo?");
        //inside the first layer block scope we can access outBlockMeYo variable
    }
    //We can't access inBlockYo variable here
}

//We also can declare variables with var, but it's not recommended to use in this day
//var always have Global Scope which is mean it can't have block scope.
//but it can be have function scope if its declared inside a function
//var can be re-declare. We can't re-declare let and const in the same scope

//we can declare a same variable name in the different block
 let sameVarDude = "YUP";
console.log(sameVarDude);
 {
    let sameVarDude = "NOPE";
    console.log(sameVarDude);
 }
 console.log(sameVarDude);



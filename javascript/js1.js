//declare variables with write let and follow with the variable's name after that
let x = "hi im cocolecoynut";
let y = "888";
//javascript keywords are case-sensitive, LET or Let is different with keyword let

const double_x = 1776;

//let z is defining the variable and z = 6 is assign the value 6 into variable named z
let z;

z = 6;

//identifier name must start from a letter, _, or $.
//identifier name is case-sensitive, cannot reserved as keyword
//identifier name can be a digit after a first character is a letter, _ or $
let _$myvariable233 = 'OKKKK'

//adding 2 variables with string data type will be concatenated

let weirdName = x + _$myvariable233

//This also happens with numbers
let newZWaitItsNotANumberAgain = z + "223"  // change the position result the same
//This happens because JavaScript have Implicit Type Coercion (Weakly typed)
//Code below also resulting the variable data type as string type
let thisToo = z + 'HahahaStrings'
let letSeeNaN = z - "letsee"
//but if we use / * or -, the z - "223" will be -221, but if z - 'HahahaStrings" will be Number, but NaN data type.

console.log(letSeeNaN) //writeen as NaN
console.log(typeof(letSeeNaN)) //written as number

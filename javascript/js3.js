//const declaration, can't be declared again, can't be re-assign, and must be initialized when declared
//const have a block scope, and can't be re-declared in the same scope

const constMeYo = "I'm const variable";

console.log(constMeYo)

// you can't re-assign it again. Once it declared, it exists and it's value can't be changed
//When declaring a const variable, you also must assign it too
//You can't write const constMeYo; and then assign a value after it

//but you can change the elements of const array and the properties of const object

const constArrayYo = ["it's", "a", "array object", "now!"]; //a const array type variable

console.log(constArrayYo);

constArrayYo[1] = "an"; //we can change the specific element by write its index (starts from 0)

constArrayYo.push("YUPPP"); //we can add elements 

console.log(constArrayYo);

const constObjectYo = {"it's": "a", "array object": "now!"}; //a const object type variable

console.log(constObjectYo);

constObjectYo["it's"] = "an"; //we the property

constObjectYo["isItTrue"] = "YUPPP"; // we also can add another propertu

console.log(constObjectYo);
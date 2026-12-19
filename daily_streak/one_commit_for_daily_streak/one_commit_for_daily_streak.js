// day: 01
function porichoy() {
  let name = "uownist";
  let age = 18;
  let city = "Dhaka";

  console.log(`Ma name is ${name}, im ${age} y/o and im live in ${city}`);
}

porichoy();

console.log("\n");

// day: 02
function calculator() {
  let a = 15;
  let b = 4;

  // addition
  console.log(a + b);

  // substraction
  console.log(a - b);

  // multiplication
  console.log(a * b);

  // division
  console.log(a / b);

  // modulas (vagsesh)
  console.log(a % b);
}

calculator();

console.log("\n");

// day: 03
function checkEvenOrOdd() {
  let num = 527;

  if (num % 2 === 0) {
    console.log("even");
  } else {
    console.log("odd");
  }
}

checkEvenOrOdd();

console.log("\n");

// day: 04
function getGrade(marks) {
  if (marks >= 80) {
    return "A";
  } else if (marks >= 60) {
    return "B";
  } else if (marks >= 40) {
    return "C";
  } else {
    return "Fail";
  }
}

console.log("নম্বর ৮৫ এর গ্রেড:", getGrade(85));
console.log("নম্বর ৬৫ এর গ্রেড:", getGrade(65));
console.log("নম্বর ৪৫ এর গ্রেড:", getGrade(45));
console.log("নম্বর ৩০ এর গ্রেড:", getGrade(30));

console.log("\n");

// day: 05
function getEvenNumberOneToTwenny() {
  for (let i = 1; i <= 20; i++) {
    if (i % 2 === 0) {
      console.log(i);
    }
  }
}

getEvenNumberOneToTwenny();

console.log("\n");

// day: 06
function summationOneTwoHundred() {
  let sum = 0;

  for (let i = 1; i <= 100; i++) {
    sum += i;
  }

  console.log(sum);
}

summationOneTwoHundred();

console.log("\n");

// day: 06
function getSquare(n) {
  return n * n;
}

console.log(getSquare(5));
console.log(getSquare(9));
console.log(getSquare(12));

console.log("\n");

// day: 08
function isAdult(age) {
  return age >= 18;
}

console.log(isAdult(19));

console.log("\n");

// day: 09
function findMaxNumberInAnArray() {
  let arr = [12, 5, 8, 20, 3];
  let maxNum = arr[0];

  for (const num of arr) {
    if (num > maxNum) {
      maxNum = num;
    }
  }

  console.log(maxNum);
}

findMaxNumberInAnArray();

console.log("\n");

// day: 10
function fol() {
  let arr = ["am", "jam", "lichu", "kola", "kathal"];

  for (const f of arr) {
    console.log(f);
  }

  console.log(`Total ${arr.length} ti fol ache`);
}

fol();

console.log("\n");

// day: 11
function studentObj() {
  let student = {
    name: "uownist",
    age: "18",
    marks: 100,
  };

  student.city = "Dhaka";

  console.log(student);
}

studentObj();

console.log("\n");

function findBestStudent() {
  const students = [
    { name: "Rafi", marks: 85 },
    { name: "Nadia", marks: 92 },
    { name: "Tanvir", marks: 35 },
  ];

  for (const s of students) {
    if (s.marks >= 40) {
      console.log(s);
    }
  }
}

findBestStudent();

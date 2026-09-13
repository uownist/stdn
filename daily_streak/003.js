function findEvenNums(array) {
  evenNums = [];

  for (const n of array) {
    if (n % 2 === 0) {
      evenNums.push(n);
    }
  }

  return evenNums;
}

console.log(findEvenNums([23, 56, 89, 42, 546]));

console.log("\n");

function findOddNums(array) {
  oddNums = [];

  for (const n of array) {
    if (n % 2 === 1) {
      oddNums.push(n);
    }
  }

  return oddNums;
}

console.log(findOddNums([23, 56, 89, 42, 546]));

function arraySum(array) {
  const arraynum = [];

  for (const num of array) {
    if (num % 5 === 0) {
      arraynum.push(num);
    }
  }

  return arraynum;
}

console.log(arraySum([52, 1, 9, 56, 89, 8, 6, 465, 847894, 651, 32]));

function namePrint(names) {
  for (const n of names) {
    console.log(`user: ${n}`);
  }
}

console.log(namePrint(["uownist", "comrade", "robot"]));

function getAdultNames(users) {
  for (const adult of users) {
    if (adult.age >= 18) {
      console.log(adult);
    }
  }
}

console.log(
  getAdultNames([
    { name: "Rahim", age: 20 },
    { name: "Ayesha", age: 15 },
    { name: "Karim", age: 18 },
  ]),
);

function capitalize(word) {
  if (!word) return "";
  return word[0].toUpperCase() + word.slice(1).toLowerCase();
}

function capitalizeAll(words) {
  return words.map((word) => capitalize(word));
}

const input = ["hello", "WORLD", "javaScript", ""];
const result = capitalizeAll(input);
console.log(result);

function findMaxBtweenThree(o, t, th) {
  if (o > t && o > th) {
    return o;
  } else if (t > o && t > th) {
    return t;
  } else {
    return th;
  }
}

console.log(findMaxBtweenThree(5, 8, 6));

function checkEvenNumberOrNot(num) {
  return num % 2 === 0;
}

console.log(checkEvenNumberOrNot(23));

function countVowels(word) {
  const vowels = ["a", "e", "i", "o", "u"];
  let vowelsCount = 0;

  for (let char of word.toLowerCase()) {
    if (vowels.includes(char)) vowelsCount++;
  }

  return vowelsCount;
}

console.log(countVowels("JavaScript"));

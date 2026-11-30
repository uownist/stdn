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

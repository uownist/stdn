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

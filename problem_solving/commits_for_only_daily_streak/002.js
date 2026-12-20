// count words
function countWords(sentence) {
  if (sentence.trim().length === 0) return 0;

  return sentence.split(" ").length;
}

console.log(countWords("I love JS"));
console.log(countWords("hello"));
console.log(countWords("  "));

function translatePigLatin(str) {
  const vowelsRegexp = /[aeiou]/ig;
  const consonantsRegexp = /^[^aeiou]+/i;
  if (vowelsRegexp.test(str)) {
    const match = str.match(consonantsRegexp);
    if (match) {
      return str.replace(match[0], "") + match + "ay";
    }
    return str+"way";
  }
  return str+"ay";
}
console.log("glove", translatePigLatin("glove"))

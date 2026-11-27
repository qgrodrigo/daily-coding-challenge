function isValidMessage(message, validator) {

    let messageWords = message.toLowerCase().split(' ');
    validator = validator.toLowerCase();
    let wordKey = '';
    let isValid = true;

    for (const word of messageWords) {
        wordKey += word[0];
    }

    console.log(messageWords)
    console.log(wordKey);

    if (validator != wordKey){
        isValid = false;
    }

    return isValid;
}

//Tests:
isValidMessage("hello world", "hw") //should return true.
isValidMessage("ALL CAPITAL LETTERS", "acl") //should return true.
isValidMessage("Coding challenge are boring.", "cca") //should return false.
isValidMessage("The quick brown fox jumps over the lazy dog.", "TQBFJOTLD") //should return true.
isValidMessage("The quick brown fox jumps over the lazy dog.", "TQBFJOTLDT") //should return false.
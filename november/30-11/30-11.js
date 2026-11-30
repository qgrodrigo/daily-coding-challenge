function detectAI(text) {

    const hypphenCount = (text.match(/-/g) || []).length;
    const bracketsCount = (text.match(/\(/g) || []).length;

    let writer = '';

    let longestWord = 0;
    const words = text.trim().split(/\s+/).filter(Boolean);

    for (const word of words) {
        if (word.length >= 7) {
            longestWord += 1;
        }
    }

    if (hypphenCount >= 2 || bracketsCount >= 2 || longestWord >= 3) {
        writer = 'AI';
    } else {
        writer = 'Human';
    }

    console.log(writer);
    return writer;
}

//Tests:
detectAI("The quick brown fox jumped over the lazy dog.") //should return "Human".
detectAI("The hypersonic brown fox - jumped (over) the lazy dog.") //should return "Human".
detectAI("Yes - you're right! I made a mistake there - let me try again.") //should return "AI".
detectAI("The extraordinary students were studying vivaciously.") //should return "AI".
detectAI("The (excited) student was (coding) in the library.") //should return "AI".
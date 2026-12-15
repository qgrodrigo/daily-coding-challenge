function titleCase(title) {
    
    title = title.toLowerCase();
    const words = title.split(" ");

    let capitalizeWords = "";

    for (const word of words) {
        capitalizeWords += word.charAt(0).toUpperCase() + word.slice(1) + " ";
    }

    capitalizeWords = capitalizeWords.trim();

    console.log(capitalizeWords);

    return capitalizeWords;
}

//Tests:
titleCase("hello world") //should return "Hello World".
titleCase("the quick brown fox") //should return "The Quick Brown Fox".
titleCase("JAVASCRIPT AND PYTHON") //should return "Javascript And Python".
titleCase("AvOcAdO tOAst fOr brEAkfAst") //should return "Avocado Toast For Breakfast".
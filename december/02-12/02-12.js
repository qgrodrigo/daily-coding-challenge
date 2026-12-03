function toSnake(camel) {

    const hasUpperCase = str => /[A-Z]/.test(str);
    let snakeCase = '';

    for (let i = 0; i < camel.length; i++){
        if (hasUpperCase(camel[i])){
            snakeCase += '_' + camel[i].toLowerCase();
        }else{
            snakeCase += camel[i].toLowerCase();
        }
    }

    console.log(snakeCase);

    return snakeCase;
}

//Tests:
toSnake("helloWorld") //should return "hello_world".
toSnake("myVariableName") //should return "my_variable_name".
toSnake("freecodecampDailyChallenges") //should return "freecodecamp_daily_challenges".
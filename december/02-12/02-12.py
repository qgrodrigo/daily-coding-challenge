def to_snake(camel):

    snake_case = ''

    for i in range(len(camel)):
        if camel[i].isupper():
            snake_case += "_" + camel[i].lower()
        else:
            snake_case += camel[i].lower()

    print(snake_case)

    return snake_case

## Tests:
to_snake("helloWorld") #should return "hello_world".
to_snake("myVariableName") #should return "my_variable_name".
to_snake("freecodecampDailyChallenges") #should return "freecodecamp_daily_challenges".
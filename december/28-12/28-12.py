def to_screaming_snake_case(variable_name):

    snake_case = ''

    if '_' in variable_name:
        snake_case = variable_name.upper()

    elif '-' in variable_name:
        snake_case = variable_name.upper().replace('-', '_')

    else:
        word = variable_name[0]
        for char in variable_name[1:]:
            if char.isupper(): 
                word += '_' + char
            else:
                word += char
        snake_case = word.upper()

    print(snake_case)
    return snake_case

## Tests:
to_screaming_snake_case("userEmail") #should return "USER_EMAIL".
to_screaming_snake_case("UserPassword") #should return "USER_PASSWORD".
to_screaming_snake_case("user_id") #should return "USER_ID".
to_screaming_snake_case("user-address") #should return "USER_ADDRESS".
to_screaming_snake_case("username") #should return "USERNAME".
to_screaming_snake_case("my_variable_name") #should return "MY_VARIABLE_NAME".
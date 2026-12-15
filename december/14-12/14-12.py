def title_case(title):

    print(title.title())

    title = title.lower()
    words = title.split()

    capitalize_words = ''

    for word in words:
        capitalize_words += word.capitalize() +  " "

    capitalize_words = capitalize_words.strip()

    print(capitalize_words)

    return capitalize_words

## Tests:
title_case("hello world") #should return "Hello World".
title_case("the quick brown fox") #should return "The Quick Brown Fox".
title_case("JAVASCRIPT AND PYTHON") #should return "Javascript And Python".
title_case("AvOcAdO tOAst fOr brEAkfAst") #should return "Avocado Toast For Breakfast".
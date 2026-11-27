def is_valid_message(message, validation):

    message_words = message.lower().split()
    validation = validation.lower()
    word_key = ''
    is_valid = True

    for word in message_words:
        word_key += word[0]

    if validation != word_key:
        is_valid = False

    print(is_valid)
    
    return is_valid

## Tests:
is_valid_message("hello world", "hw") #should return True.
is_valid_message("ALL CAPITAL LETTERS", "acl") #should return True.
is_valid_message("Coding challenge are boring.", "cca") #should return False.
is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLD") #should return True.
is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLDT") #should return False.
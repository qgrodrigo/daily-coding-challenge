# Message Validator
Given a message string and a validation string, determine if the message is valid.

A message is valid if each word in the message starts with the corresponding letter in the validation string, in order.
Letters are case-insensitive.
Words in the message are separated by single spaces.

## Tests:
is_valid_message("hello world", "hw") should return True.
is_valid_message("ALL CAPITAL LETTERS", "acl") should return True.
is_valid_message("Coding challenge are boring.", "cca") should return False.
is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLD") should return True.
is_valid_message("The quick brown fox jumps over the lazy dog.", "TQBFJOTLDT") should return False.
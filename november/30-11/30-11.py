def detect_ai(text):

    hyphen_count = text.count('-')
    brackets_count = text.count('(')
    only_letters = True
    writer = ''

    longest_words = 0
    words = text.split()

    for word in words:
        if len(word) >= 7:
            longest_words += 1

    if hyphen_count >= 2 or brackets_count >= 2 or longest_words >= 3:
        writer = 'AI'
    else:
        writer = 'Human'

    return writer

## Tests:
detect_ai("The quick brown fox jumped over the lazy dog.") #should return "Human".
detect_ai("The hypersonic brown fox - jumped (over) the lazy dog.") #should return "Human".
detect_ai("Yes - you're right! I made a mistake there - let me try again.") #should return "AI".
detect_ai("The extraordinary students were studying vivaciously.") #should return "AI".
detect_ai("The (excited) student was (coding) in the library.") #should return "AI".
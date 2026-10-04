test_word = "example"

# Function to check if a word is long (6 or more letters)
def word_length(word):
    num_letters = len(word)
    return num_letters, num_letters >= 6

# Function for checking if a word contains difficult orthography (visually similar letters)
def difficult_orthography(word):
    visually_similar_letters = ["d", "b", "p", "q"]
    visually_similar_letters_and_positions = []
    is_orthographically_difficult = False
    position = 0
    for letter in word:
        if letter in visually_similar_letters:
            is_orthographically_difficult = True
            visually_similar_letters_and_positions.append((letter, position))
        position += 1
    return is_orthographically_difficult, visually_similar_letters_and_positions

# Function for checking if a word contains vowel digraphs
def vowel_digraph(word):
    vowel_digraphs = [
        "ai", "ay", "au",
        "ea", "ee", "ei", "ey", "eo", "eu",
        "ie",
        "oa", "oe", "oi", "oy", "oo", "ou",
        "ue", "ui",
    ]
    found_digraphs = []
    for position in range(len(word) - 1):
        pair = word[position:position + 2].lower()
        if pair in vowel_digraphs:
            found_digraphs.append(pair)
    return len(found_digraphs) > 0, found_digraphs

# Function for checking if a word contains consonant digraphs
def consonant_digraph(word):
    consonant_digraphs = {"ch", "sh", "th", "wh", "ph", "gh", "ck", "ng"}
    lowered = word.lower()
    found_digraphs = []
    for position in range(len(lowered) - 1):
        pair = lowered[position:position + 2]
        if pair in consonant_digraphs:
            found_digraphs.append(pair)
    return len(found_digraphs) > 0, found_digraphs

print(word_length(test_word))
print(difficult_orthography(test_word))
print(vowel_digraph("Eager"))
print(vowel_digraph("Beautiful"))
print(consonant_digraph("Photo"))
print(consonant_digraph("Which"))
print(consonant_digraph("Shacking"))

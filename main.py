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

print(word_length(test_word))
print(difficult_orthography(test_word))
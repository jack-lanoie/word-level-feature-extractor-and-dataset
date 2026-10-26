import pronouncing
from pronunciation import get_pronunciation_breakdown
from wordfreq import zipf_frequency  # gen-english freq score

# Function to check if a word is long (6 or more letters)
def word_length(word):
    num_letters = len(word)
    return num_letters >= 6, num_letters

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
# def vowel_digraph(word):
#     vowel_digraphs = [
#         "ai", "ay", "au",
#         "ea", "ee", "ei", "ey", "eo", "eu",
#         "ie",
#         "oa", "oe", "oi", "oy", "oo", "ou",
#         "ue", "ui",
#     ]
#     found_digraphs = []
#     for position in range(len(word) - 1):
#         pair = word[position:position + 2].lower()
#         if pair in vowel_digraphs:
#             found_digraphs.append(pair)
#     return len(found_digraphs) > 0, found_digraphs

# Function for checking if a word contains a vowel digraph
def vowel_digraphs(word):
    pronounced_letters_mapping = get_pronunciation_breakdown(word)
    vowel_digraphs = [
        "ai", "ay", "au",
        "ea", "ee", "ei", "ey", "eo", "eu",
        "ie",
        "oa", "oe", "oi", "oy", "oo", "ou",
        "ue", "ui",
    ]
    found_digraphs = []
    for (letters, starting_index, _) in pronounced_letters_mapping:
        if letters in vowel_digraphs:
            found_digraphs.append((letters, starting_index))
    return len(found_digraphs) > 0, found_digraphs

# Function for checking if a word contains consonant digraphs
# def consonant_digraph(word):
#     consonant_digraphs = {"ch", "sh", "th", "wh", "ph", "gh", "ck", "ng"}
#     lowered = word.lower()
#     found_digraphs = []
#     for position in range(len(lowered) - 1):
#         pair = lowered[position:position + 2]
#         if pair in consonant_digraphs:
#             found_digraphs.append(pair)
#     return len(found_digraphs) > 0, found_digraphs

def consonant_digraphs(word):
    pronounced_letters_mapping = get_pronunciation_breakdown(word)
    consonant_digraphs = {"ch", "sh", "th", "wh", "ph", "gh", "ck", "ng"}
    found_digraphs = []
    for (letters, starting_index, _) in pronounced_letters_mapping:
        if letters in consonant_digraphs:
            found_digraphs.append((letters, starting_index))
    return len(found_digraphs) > 0, found_digraphs

def silent_letters(word):
    pronounced_letters_mapping = get_pronunciation_breakdown(word)
    pronounced_letter_positions = []
    for (letter, starting_index, _) in pronounced_letters_mapping:
        for i in range(starting_index, starting_index + len(letter)):
            pronounced_letter_positions.append(i)
    silent_letters = []
    for i in range(len(word)):
        if i not in pronounced_letter_positions:
            silent_letters.append((word[i], i))
    return len(silent_letters) > 0, silent_letters

def get_homophones(word):
    pronunciations = pronouncing.phones_for_word(word)
    for pronunciation in pronunciations:
        homophones = pronouncing.search(f"^{pronunciation}$")
        # Remove the original word from the list of homophones
        if word in homophones:
            homophones.remove(word)
    return len(homophones) > 0, homophones

UNCOMMON_CUTOFF = 3  # Zipf = word frequency score (higher = more common); at or below this = uncommon

# Function for checking if a word is uncommon in everyday english
def uncommon_word(word):
    #get gen-engl freq score for the word
    zipf = zipf_frequency(word, "en")
    #only keep the words that arent as common in everyday english
    return zipf < UNCOMMON_CUTOFF, round(zipf, 2)

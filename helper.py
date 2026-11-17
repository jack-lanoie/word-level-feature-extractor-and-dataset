from feature_extraction_functions import long_word, difficult_orthography, vowel_digraphs, consonant_digraphs, silent_letters, get_homophones, uncommon_word
from pronunciation import get_phone_letter_mapping, get_pronunciations, get_letter_phone_mapping


# class Word:
#     def __init__(self, spelling, pronunciation):
#         self.spelling = spelling
#         self.pronunciation = pronunciation

class Word:
    def __init__(self, spelling, pronunciation, stressed_pronunciations):
        self.spelling = spelling
        self.pronunciation = pronunciation
        self.stressed_pronunciations = stressed_pronunciations
        self.letter_phone_mapping = get_letter_phone_mapping(spelling, pronunciation)
        self.is_word_long, self.word_length = long_word(spelling)
        self.has_difficult_orthography, self.orthographically_difficult_letters = difficult_orthography(spelling)
        self.has_vowel_digraph, self.vowel_digraphs = vowel_digraphs(self.letter_phone_mapping)
        self.has_consontant_digraph, self.consonant_digraphs = consonant_digraphs(self.letter_phone_mapping)
        self.has_silent_letters, self.silent_letters = silent_letters(spelling, self.letter_phone_mapping)
        self.has_homophones, self.homophones = get_homophones(spelling, stressed_pronunciations)
        self.is_uncommon, self.zipf_score = uncommon_word(spelling)

# Get all the features of the word
def get_words(spelling):
    spelling = spelling.lower()
    pronunciations = get_pronunciations(spelling)
    print(pronunciations)
    words = []
    for unstressed_pronunciation in pronunciations:
        words.append(Word(spelling, unstressed_pronunciation, pronunciations[unstressed_pronunciation]))
    for word in words:
        print(vars(word))
    

def print_features(spelling):
    
    print(f"Spelling: {spelling}")
    print("--------------------------------------")
    print()


get_words("pizza")
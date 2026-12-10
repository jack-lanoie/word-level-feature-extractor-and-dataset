import pronouncing, json
from feature_extraction_functions import long_word, difficult_orthography, vowel_digraphs, consonant_digraphs, silent_letters, get_homophones, uncommon_word
from pronunciation import get_pronunciations, get_letter_phone_mapping, improved_mapping

class Word:
    def __init__(self, spelling, spelling_alpha_only, pronunciation, stressed_pronunciations):
        self.spelling = spelling
        self.spelling_alpha_only = spelling_alpha_only
        self.pronunciation = pronunciation
        self.stressed_pronunciations = stressed_pronunciations
        self.letter_phone_mapping = improved_mapping(spelling_alpha_only, pronunciation)
        self.is_word_long, self.word_length = long_word(spelling_alpha_only)
        self.has_difficult_orthography, self.orthographically_difficult_letters = difficult_orthography(spelling_alpha_only)
        self.has_vowel_digraph, self.vowel_digraphs = vowel_digraphs(self.letter_phone_mapping)
        self.has_consontant_digraph, self.consonant_digraphs = consonant_digraphs(self.letter_phone_mapping)
        self.has_silent_letters, self.silent_letters = silent_letters(spelling_alpha_only, self.letter_phone_mapping)
        self.has_homophones, self.homophones = get_homophones(spelling_alpha_only, stressed_pronunciations)
        self.is_uncommon, self.zipf_score = uncommon_word(spelling)

        if self.has_difficult_orthography:
            orthographically_difficult_letters_as_dicts = []
            for data in self.orthographically_difficult_letters:
                data_dict = {
                    "letter": data[0],
                    "position": data[1]
                }
                orthographically_difficult_letters_as_dicts.append(data_dict)
            self.orthographically_difficult_letters = orthographically_difficult_letters_as_dicts

        if self.has_vowel_digraph:
            vowel_digraphs_as_dicts = []
            for data in self.vowel_digraphs:
                data_dict = {
                    "letters": data[0],
                    "position": data[1]
                }
                vowel_digraphs_as_dicts.append(data_dict)
            self.vowel_digraphs = vowel_digraphs_as_dicts

        if self.has_consontant_digraph:
            consonant_digraphs_as_dicts = []
            for data in self.consonant_digraphs:
                data_dict = {
                    "letters": data[0],
                    "position": data[1]
                }
                consonant_digraphs_as_dicts.append(data_dict)
            self.consonant_digraphs = consonant_digraphs_as_dicts

        if self.has_silent_letters:
            silent_letters_as_dicts = []
            for data in self.silent_letters:
                data_dict = {
                    "letter": data[0],
                    "position": data[1]
                }
                silent_letters_as_dicts.append(data_dict)
            self.silent_letters = silent_letters_as_dicts

        # Dict version of the word data we want to present, for printing to JSON
        self.dict = {
            "spelling": self.spelling,
            "pronunciation": self.pronunciation,
            "long_word": self.is_word_long,
            "length": self.word_length,
            "has_difficult_orthography": self.has_difficult_orthography,
            "orthographically_difficult_letter(s)": self.orthographically_difficult_letters,
            "has_vowel_digraph(s)": self.has_vowel_digraph,
            "vowel_digraphs": self.vowel_digraphs,
            "has_consonant_digraph(s)": self.has_consontant_digraph,
            "consonant_digraph(s)": self.consonant_digraphs,
            "has_silent_letter(s)": self.has_silent_letters,
            "silent_letter(s)": self.silent_letters,
            "has_homophone(s)": self.has_homophones,
            "homophone(s)": self.homophones,
            "uncommon_word": self.is_uncommon,
            "Zipf_score": self.zipf_score
        }

# Get all the features of the word
def get_word_features(spelling):
    spelling = spelling.lower()
    # print(spelling)
    spelling_alpha_only = "".join(c for c in spelling if c.isalpha())
    # print(spelling_alpha_only)
    pronunciations = get_pronunciations(spelling)
    # print(pronunciations)
    words = []
    for unstressed_pronunciation in pronunciations:
        words.append(Word(spelling, spelling_alpha_only, unstressed_pronunciation, pronunciations[unstressed_pronunciation]))
    # for word in words:
    #     print(vars(word))
    return words

# Get the corpus of English words from CMU pronunciation dictionary
def get_cmu_corpus():
    pronouncing.init_cmu()
    corpus = [] # List of every word in the corpus
    n = 1
    i = 0
    for word in pronouncing.pronunciations:
        i += 1
        # Print progress % updates
        if i / len(pronouncing.pronunciations) >= n * .1:
            print(f"{n*10}% complete")
            n += 1
        spelling = word[0]

        # Only add spellings that have not already been added
        if spelling not in corpus:
            corpus.append(spelling)

    return corpus

word = "knight"
print(get_word_features(word)[0].dict)
print(get_word_features(word)[0].letter_phone_mapping)
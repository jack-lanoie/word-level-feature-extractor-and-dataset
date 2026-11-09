from feature_extraction_functions import long_word, difficult_orthography, vowel_digraphs, consonant_digraphs, silent_letters, get_homophones, uncommon_word
from pronunciation import get_pronunciation_breakdown, get_pronunciations
from helper import Word

test_word = "lead"

def main():
    
    print(f"Pronunciation: {get_pronunciations(test_word)}")
    print(get_pronunciation_breakdown(test_word, get_pronunciations(test_word)[0]))
    print(f"Long word: {long_word(test_word)}")
    print(f"Difficult orthography: {difficult_orthography(test_word)}")
    print(f"Vowel digraph: {vowel_digraphs(test_word, get_pronunciations(test_word)[0])}")
    print(f"Consonant digraph: {consonant_digraphs(test_word, get_pronunciations(test_word)[0])}")
    print(f"Silent letters: {silent_letters(test_word, get_pronunciations(test_word)[0])}")
    print(f"Homophones: {get_homophones(test_word)}")
    print(f"Uncommon word: {uncommon_word(test_word)}")

if __name__ == "__main__":
    main()

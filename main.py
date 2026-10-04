from feature_extraction_functions import word_length, difficult_orthography, vowel_digraph, consonant_digraph, silent_letters, get_homophones, uncommon_word

test_word = "cheque"

def main():
    print(f"Long word: {word_length(test_word)}")
    print(f"Difficult orthography: {difficult_orthography(test_word)}")
    print(f"Vowel digraph: {vowel_digraph(test_word)}")
    print(f"Consonant digraph: {consonant_digraph(test_word)}")
    print(f"Silent letters: {silent_letters(test_word)}")
    print(f"Homophones: {get_homophones(test_word)}")
    print(f"Uncommon word: {uncommon_word(test_word)}")

if __name__ == "__main__":
    main()

import pronouncing
from feature_extraction_functions import word_length, difficult_orthography, vowel_digraph, consonant_digraph, get_pronunciation, get_pronunciation_breakdown

test_word = "example"

def main():
    print(word_length(test_word))
    print(difficult_orthography(test_word))
    print(vowel_digraph("Eager"))
    print(vowel_digraph("Beautiful"))
    print(consonant_digraph("Photo"))
    print(consonant_digraph("Which"))
    print(consonant_digraph("Shacking"))
    print(get_pronunciation(test_word))
    print(get_pronunciation_breakdown(test_word))

if __name__ == "__main__":
    main()

import json
# from feature_extraction_functions import long_word, difficult_orthography, vowel_digraphs, consonant_digraphs, silent_letters, get_homophones, uncommon_word
# from pronunciation import get_phone_letter_mapping, get_pronunciations
from helper import Word, get_word_features, get_cmu_corpus

test_word = "lead"

def main():
    # Get the corpus of English words from CMU pronunciation dictionary
    corpus = get_cmu_corpus()
    # Get features from every word in the CMU corpus
    word_feature_data = []

    step = 1 # Initial step of progress indicator
    num_steps = 20 # Number of steps for progress indicator
    step_size = 100 / num_steps # Step size %
    # For each spelling in the corpus
    for index, spelling in enumerate(corpus):

        if index / len(corpus) >= step * step_size * .01:
            print(f"{step*step_size}% complete")
            step += 1

        # Get the features of each word with this spelling
        words_with_features = get_word_features(spelling)

        # Store the dict representation of every word
        for word in words_with_features:
            word_feature_data.append(word.dict)

    with open("output.json", "w") as output_file:
        json.dump(word_feature_data, output_file, indent=2)
    
    # print(json.dumps())

    # Instantiate the word objects for every word in the corpus (SIMPLIFY)
    # word_data = []
    # for word in corpus:
    #     word_data.append(get_words(word))

    # Put all of the word object data into a JSON file
    
    # print(f"Pronunciation: {get_pronunciations(test_word)}")
    # print(get_phone_letter_mapping(test_word, get_pronunciations(test_word)[0]))
    # print(f"Long word: {long_word(test_word)}")
    # print(f"Difficult orthography: {difficult_orthography(test_word)}")
    # print(f"Vowel digraph: {vowel_digraphs(test_word, get_pronunciations(test_word)[0])}")
    # print(f"Consonant digraph: {consonant_digraphs(test_word, get_pronunciations(test_word)[0])}")
    # print(f"Silent letters: {silent_letters(test_word, get_pronunciations(test_word)[0])}")
    # print(f"Homophones: {get_homophones(test_word)}")
    # print(f"Uncommon word: {uncommon_word(test_word)}")

if __name__ == "__main__":
    main()

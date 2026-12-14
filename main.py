import json
from helper import get_word_features, get_cmu_corpus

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

    # Put all of the word data into a JSON file
    with open("output.json", "w") as output_file:
        json.dump(word_feature_data, output_file, indent=2)

if __name__ == "__main__":
    main()

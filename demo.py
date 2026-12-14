import json
from helper import get_word_features

test_words = get_word_features("linerboard")

test_list = [word.dict for word in test_words]

if len(test_words) == 0:
    print("Word not found!")
for word in test_words:
    print("-------------------------------------------------------")
    print(f"Spelling: {word.spelling}")
    print(f"Pronunciation: {word.pronunciation}")
    print(f"Mapping: {word.letter_phone_mapping}")
with open("demo.json", "w") as output_file:
    json.dump(test_list, output_file, indent=2)
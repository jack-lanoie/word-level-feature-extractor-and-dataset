import pronouncing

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

# Function for checking if a word contains vowel digraphs
def vowel_digraph(word):
    vowel_digraphs = [
        "ai", "ay", "au",
        "ea", "ee", "ei", "ey", "eo", "eu",
        "ie",
        "oa", "oe", "oi", "oy", "oo", "ou",
        "ue", "ui",
    ]
    found_digraphs = []
    for position in range(len(word) - 1):
        pair = word[position:position + 2].lower()
        if pair in vowel_digraphs:
            found_digraphs.append(pair)
    return len(found_digraphs) > 0, found_digraphs

# Function for checking if a word contains consonant digraphs
def consonant_digraph(word):
    consonant_digraphs = {"ch", "sh", "th", "wh", "ph", "gh", "ck", "ng"}
    lowered = word.lower()
    found_digraphs = []
    for position in range(len(lowered) - 1):
        pair = lowered[position:position + 2]
        if pair in consonant_digraphs:
            found_digraphs.append(pair)
    return len(found_digraphs) > 0, found_digraphs

# Get the pronunciation of a word
def get_pronunciation(word):
    pronunciations = pronouncing.phones_for_word(word)
    pronunciations_without_stress = []
    # Remove stress markers from pronunciations
    for pronunciation in pronunciations:
        # print(pronunciation)
        for char in pronunciation:
            if char.isdigit():
                # print(char)
                pronunciation = pronunciation.replace(char, "")
        pronunciations_without_stress.append(pronunciation)
        #print(pronunciation)
    return pronunciations_without_stress

# Phone to letter dictionary
# TODO: Remove silent letters from the mapping (e.g., "ough" from OW, "kn" from N, and "st" from S)
PHONE_TO_LETTER = {
    "AA": ["o","a","ho"],
    "AE": ["a","ai"], # Also a_e (e.g., have)
    "AH": ["u","o","oo","ou","a","i","e","ui","y"],
    "AO": ["o","a","au","aw","ough","augh"],
    "AW": ["ou","ow","ough"],
    "AY": ["i","y","igh","uy","ie","ai","eigh","ye","is","ay"],
    "B": ["b","bb","pb"],
    "CH": ["ch","tu","tch","it","te"],
    "D": ["d","dd","ed","de"],
    "DH": ["th"],
    "EH": ["e","ea","u","ei","ie","ae","ai","eo","a"],
    "ER": ["er","or","ar","ear","ir","our","ur"],
    "EY": ["a","ai","ay","eigh","ei","ey","aigh","au","et","ea"],
    "F": ["f","ph","ff","gh","ft"],
    "G": ["g","gg","x","gh"],
    "HH": ["h","wh"],
    "IH": ["i","y","e","u","o","ui","ie"], # Also i_e (e.g., kite)
    "IY": ["y","e","ea","ee","ey","ie","eo","i","oe","ei"],
    "JH": ["g","j","dge","di","gg"],
    "K": ["c","k","ck","ch","x","cc","qu","q"],
    "L": ["l","ll"],
    "M": ["m","mm","mb","mn"],
    "N": ["n","kn","gn","pn","nn"],
    "NG": ["ng","n","ngue"],
    "OW": ["o","oa","ow","oe","ew","ough","oo","eau"],
    "OY": ["oi","oy"],
    "P": ["p","pp","pe"],
    "R": ["r","rr","wr","rh"],
    "S": ["s","c","ss","sc","se","ps","ce","st"],
    "SH": ["ti","sh","ci","ssi","ce","s","ch","sci"],
    "T": ["t","th","ed","bt","pt"],
    "TH": ["th"],
    "UH": ["u","oo","o","ou"],
    "UW": ["u","ou","eau","iew","eu","yu","ew","eue","oo","oe","ue","ough","ui","ou"],
    "V": ["v","f","ph","ve"],
    "W": ["w","u","o","wh"],
    "Y": ["i","y","j"],
    "Z": ["s","z","x","es","zz","se","ze","ss"],
    "ZH": ["si","s","g","xi","z"]
}

def get_pronunciation_breakdown(word):
    pronunciation = get_pronunciation(word)[0].split()
    print(word)
    print(pronunciation)
    letter_phone_mapping = []
    letter_index = 0

    # See if the letters in the word match any of the possible letters for this phone
    for phone in pronunciation:
        starting_letter_index = letter_index

        # Check the possible letters for this phone, starting with the longest ones first
        possible_letters = sorted(PHONE_TO_LETTER[phone], key=len, reverse=True)

        # Search the word for a segment that matches the current phone
        matched = False
        while not matched and letter_index < len(word):
            for letters in possible_letters:
                # Check in the next segment of the word is these letters
                if word.startswith(letters, letter_index):
                    mapping = (letters, phone)
                    letter_phone_mapping.append(mapping)
                    letter_index += len(letters)
                    matched = True
                    break

                # If a match is not found, check if trailing letter of previous mapping can be moved to the start of the current mapping
                # TODO: Consider cases where multiple trailing letters might need to be moved to the start of the current mapping
                if letter_phone_mapping and not matched:
                    prev_letters, prev_phone = letter_phone_mapping[-1]
                    remaining_prev_letters = prev_letters[:-1]
                    prev_is_still_match = remaining_prev_letters in PHONE_TO_LETTER[prev_phone]
                    if word.startswith(letters, letter_index - 1) and prev_is_still_match:
                        mapping = (letters, phone)
                        letter_phone_mapping[-1] = (remaining_prev_letters, prev_phone)
                        letter_phone_mapping.append(mapping)
                        letter_index += len(letters) - 1
                        matched = True
                        break

            # If the next letters don't match the phone, there are either silent letters or a phone that doesn't have a direct letter representation
            if not matched:
                # If there is another phone after in the word, check if it can match the current segment
                if pronunciation.index(phone) + 1 < len(pronunciation):
                    next_phone = pronunciation[pronunciation.index(phone) + 1]
                    next_possible_letters = sorted(PHONE_TO_LETTER[next_phone], key=len, reverse=True)
                    for letters in next_possible_letters:
                        # If a match is found, let the next phone handle this segment of the word
                        if word.startswith(letters, letter_index):
                            matched = True
                            break

            # If no match for the current or next phone is found, move to the next letter
            if not matched:
                letter_index += 1

        if not matched:
            letter_index = starting_letter_index

    return letter_phone_mapping



print(get_pronunciation_breakdown("cabbage"))
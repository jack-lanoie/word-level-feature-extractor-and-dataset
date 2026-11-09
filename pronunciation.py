import pronouncing

# Phone to letter dictionary
PHONE_TO_LETTER = {
    "AA": ["o","a","ho"],
    "AE": ["a","ai"], # Also a_e (e.g., have)
    "AH": ["u","o","oo","ou","a","i","e","ui","y"],
    "AO": ["o","a","au","aw","ou","au"], # Removed: "gh" from "ough" and "gh" from "augh"
    "AW": ["ou","ow"], # Removed: "ough"
    "AY": ["i","y","uy","ie","ai","ei","ye","is","ay"], # Removed: "igh" and the "gh" from "eigh"
    "B": ["b","bb","pb"],
    "CH": ["ch","tu","it","te","cc", "c"],  # Removed: "tch"
    "D": ["d","dd","ed","de"],
    "DH": ["th"],
    "EH": ["e","ea","u","ei","ie","ae","ai","eo","a"],
    "ER": ["er","or","ar","ear","ir","our","ur"],
    "EY": ["a","ai","ay","ei","ey","au","et","ea"], # Removed: "eigh" and "aigh"
    "F": ["f","ph","ff","gh","ft"],
    "G": ["g","gg","x","gh"],
    "HH": ["h","wh"],
    "IH": ["i","y","e","u","o","ui","ie"], # Also i_e (e.g., kite)
    "IY": ["y","e","ea","ee","ey","ie","eo","i","oe","ei"],
    "JH": ["g","j","ge","di","gg"], # Removed: "d" from "dge"
    "K": ["c","k","ck","ch","x","cc","qu","q"],
    "L": ["l","ll"],
    "M": ["m","mm","mb","mn"],
    "N": ["n","nn"], # Removed: "kn", "gn", and "pn"
    "NG": ["ng","n","ngue"],
    "OW": ["o","oa","ow","oe","ew","ough","oo","eau"],
    "OY": ["oi","oy"],
    "P": ["p","pp","pe"],
    "R": ["r","rr","rh"], # Removed: "wr"
    "S": ["s","c","ss","sc","se","ce","st","z"], # Removed: "ps"
    "SH": ["ti","sh","ci","ssi","ce","s","ch","sci"],
    "T": ["t","th","ed", "tt", "z"], # Removed: "bt" and "pt"
    "TH": ["th"],
    "UH": ["u","oo","o","ou"],
    "UW": ["u","ou","eau","iew","eu","yu","ew","eue","oo","oe","ue","ui","ou"], # Removed: "ought"
    "V": ["v","f","ph","ve"],
    "W": ["w","u","o","wh"],
    "Y": ["i","y","j"],
    "Z": ["s","z","x","es","zz","se","ze","ss"],
    "ZH": ["si","s","g","xi","z"]
}

# Get the pronunciations of a spelling
def get_pronunciations(spelling):
    # Pronunciations with stress markers
    pronunciations = pronouncing.phones_for_word(spelling)
    pronunciations_without_stress = []
    # Pronunciation table
    pronunciation_dict = {}
    # Remove stress markers from pronunciations
    for pronunciation in pronunciations:
        pronunciation_with_stress = pronunciation
        for char in pronunciation:
            if char.isdigit():
                # print(char)
                pronunciation = pronunciation.replace(char, "")
        # pronunciations_without_stress.append(pronunciation)
        if pronunciation not in pronunciation_dict:
            pronunciation_dict[pronunciation] = []
        pronunciation_dict[pronunciation].append(pronunciation_with_stress)
        #print(pronunciation)
    return pronunciation_dict

def get_pronunciation_breakdown(spelling, pronunciation):
    # print(f"spelling in breakdown: {spelling}")
    # print(f"pronunciation in breakdown: {pronunciation}")
    letter_phone_mapping = []
    letter_index = 0

    # See if the letters in the word match any of the possible letters for this phone
    # print(f"pronunciation split: {pronunciation.split()}")
    phone_list = pronunciation.split()
    for phone in phone_list:
        starting_letter_index = letter_index

        # Check the possible letters for this phone, starting with the longest ones first
        possible_letters = sorted(PHONE_TO_LETTER[phone], key=len, reverse=True)

        # Search the word for a segment that matches the current phone
        matched = False
        while not matched and letter_index < len(spelling):
            for letters in possible_letters:
                # Check in the next segment of the word is these letters
                if spelling.startswith(letters, letter_index):
                    mapping = (phone, letters, letter_index)
                    letter_phone_mapping.append(mapping)
                    letter_index += len(letters)
                    matched = True
                    break

                # If a match is not found, check if trailing letter of previous mapping can be moved to the start of the current mapping
                # E.g., pe -> P but r -/-> ER whereas p -> P and er -> ER
                # TODO: Consider cases where multiple trailing letters might need to be moved to the start of the current mapping
                if letter_phone_mapping and not matched:
                    prev_phone, prev_letters, prev_letter_index = letter_phone_mapping[-1]
                    # print(f"letter phone mapping: {letter_phone_mapping}")
                    # print(f"prev phone: {prev_phone}")
                    # print(f"prev letters: {prev_letters}")
                    # print(f"prev letter index: {prev_letter_index}")
                    remaining_prev_letters = prev_letters[:-1]
                    prev_is_still_match = remaining_prev_letters in PHONE_TO_LETTER[prev_phone]
                    if spelling.startswith(letters, letter_index - 1) and prev_is_still_match:
                        mapping = (phone, letters, letter_index - 1)
                        letter_phone_mapping[-1] = (prev_phone, remaining_prev_letters, prev_letter_index)
                        letter_phone_mapping.append(mapping)
                        letter_index += len(letters) - 1
                        matched = True
                        break

            # If the next letters don't match the phone, there are either silent letters or a phone that doesn't have a direct letter representation
            if not matched:
                # If there is another phone after in the word, check if it can match the current segment
                if phone_list.index(phone) + 1 < len(phone_list):
                    next_phone = phone_list[phone_list.index(phone) + 1]
                    # print(f"next phone: {next_phone}")
                    next_possible_letters = sorted(PHONE_TO_LETTER[next_phone], key=len, reverse=True)
                    for letters in next_possible_letters:
                        # If a match is found, let the next phone handle this segment of the word
                        if spelling.startswith(letters, letter_index):
                            matched = True
                            break

            # If no match for the current or next phone is found, move to the next letter
            if not matched:
                letter_index += 1

        if not matched:
            letter_index = starting_letter_index

    return letter_phone_mapping


# print(get_homophones("knight"))
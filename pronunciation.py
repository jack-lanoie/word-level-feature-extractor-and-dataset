import pronouncing
from feature_extraction_functions import silent_letters

# Phone to letter dictionary
PHONE_TO_LETTER = {
    "AA": ["o","a","ho","a"],
    "AE": ["a","ai"], # Also a_e (e.g., have)
    "AH": ["u","o","oo","ou","a","i","e","ui","y"],
    "AO": ["o","a","au","aw","ou","au","oa"], # Removed: "gh" from "ough" and "gh" from "augh" Added: "oa"
    "AW": ["ou","ow"], # Removed: "ough"
    "AY": ["i","y","uy","ie","ai","ei","ye","is","ay"], # Removed: "igh" and the "gh" from "eigh"
    "B": ["b","bb","pb"],
    "CH": ["ch","tu","it","te","cc", "c"],  # Removed: "tch"
    "D": ["d","dd","ed","de"],
    "DH": ["th"],
    "EH": ["e","ea","u","ei","ie","ae","ai","eo","a","aa"],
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
    "S": ["s","c","ss","sc","se","ce","st"], # Removed: "ps"
    "SH": ["ti","sh","ci","ssi","ce","s","ch","sci"],
    "T": ["t","th","ed", "tt"], # Removed: "bt" and "pt"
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
    # Remove stress markers & original comments from pronunciations
    for pronunciation in pronunciations:
        pronunciation = pronunciation.partition("#")[0].rstrip()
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

def map_next_letters_to_phone(spelling, index, phone):
    # Get the letters known to make this sound, longest to shortest
    # print(phone)
    possible_letters_list = sorted(PHONE_TO_LETTER[phone], key=len, reverse=True)

    # Search the word at the index for the longest string of letters that make the phone's sound
    mapping = None
    #while mapping is None and index < len(spelling):
    for possible_letters in possible_letters_list:
        #print(f"{phone}:{possible_letters}")
        # Letters in the word match the letters known to make the sound
        if spelling.startswith(possible_letters, index):
            mapping = (phone, possible_letters, index)
            #print(mapping)
            break # Stop searching, longest string of matching letters found
    return mapping

def map_prev_letters_to_phone(spelling, letter_index, phone, phone_index, letter_phone_mapping):
    # Check the possible letters for this phone, starting with the longest ones first
    possible_letters = sorted(PHONE_TO_LETTER[phone], key=len, reverse=True)

    # Get default no mapping
    mapping = None

    # Get previous mapping
    prev_mapping = letter_phone_mapping[phone_index - 1]
    prev_phone, prev_letters, prev_letter_index = prev_mapping
    # print(f"prev: {prev_mapping}:{prev_letters}")

    # Get number of steps taken backwards to correct mapping
    steps_back = 0

    # If there are multiple letters
    if len(prev_letters) > 1:
        for i in range(1, len(prev_letters)):
            # Trim i letters off of the end
            remaining_prev_letters = prev_letters[:-i]
            # Make sure the remaining letters still map to the prev phone
            prev_is_still_match = remaining_prev_letters in PHONE_TO_LETTER[prev_phone]
            # Check if both phones are now satisfied
            for letters in possible_letters:
                if spelling.startswith(letters, letter_index - i) and prev_is_still_match:
                    mapping = (phone, letters, letter_index - i)
                    prev_mapping = (prev_phone, remaining_prev_letters, prev_letter_index)
                    steps_back = i
                    break # Stop searching, matches found

    return mapping, prev_mapping, steps_back

def get_unusual_mappings(spelling, letter_phone_mapping):
    temp_letter_phone_mapping = []
    for mapping in letter_phone_mapping:
        if mapping[1] != None:
            temp_letter_phone_mapping.append(mapping)

    _, silent = silent_letters(spelling, temp_letter_phone_mapping)

    for i, phone in enumerate(letter_phone_mapping):
        if phone[1] == None:
            if i > 0 and letter_phone_mapping[i-1][1] != None:
                prev_mapping = letter_phone_mapping[i-1]
                # Add prev mapping index + num letters for expected index of this phone's letters
                expected_index = prev_mapping[2] + len(prev_mapping[1])
            else:
                expected_index = 0

            first_index = expected_index

            letters = ""
            for letter in silent:
                if expected_index in letter:
                    letters += letter[0]
                    expected_index += 1

            if letters != "":
                letter_phone_mapping[i] = (phone[0], letters, first_index)

    return letter_phone_mapping

def get_letter_phone_mapping(spelling, pronunciation):
    #letter_phone_mapping = []
    letter_index = 0

    # Get the list of phones
    phone_list = pronunciation.split()
    letter_phone_mapping = list(map(lambda x: (x, None), phone_list))

    # See if the letters in the word match any of the possible letters for this phone
    for i, phone in enumerate(phone_list):
        # print(phone)
        starting_letter_index = letter_index
        found = False # The letters that map to this phone were found
        while not found and letter_index < len(spelling):

            # Try mapping the next letters in the word to possible letters that make the phone's sound
            mapping = map_next_letters_to_phone(spelling, letter_index, phone)

            # If a mapping was found add it to the list + increment the index past the letters mapped
            if mapping != None:
                letter_phone_mapping[i] = mapping
                letter_index += len(mapping[1])
                found = True

            # If no match was found
            else:
                # print(f"No match found: {phone}")
                #print(f"{letter_phone_mapping[i-1][1]}")
                # If mappings for prior phones have been found, check if trailing letters of prev mapping could map to this phone
                if i > 0 and letter_phone_mapping[i-1][1] != None: # Defaults to (x, None)
                    mapping, prev_mapping, steps_back = map_prev_letters_to_phone(spelling, letter_index, phone, i, letter_phone_mapping)
                    letter_phone_mapping[i-1] = prev_mapping
                    if mapping != None:
                        letter_phone_mapping[i] = mapping
                        letter_index += len(mapping[1]) - steps_back
                        found = True

                # # Check if next phone maps to current index - i.e. current phone has no letters
                # if not found and i < len(phone_list) - 1:
                #     next_phone_mapping = map_next_letters_to_phone(spelling, letter_index, phone_list[i+1])
                #     # Current letter index matches next phone - don't increment the letter_index
                #     if next_phone_mapping != None:
                #         found = True

                # Either current letters are silent or it's an unusual mapping - assume silent & increment
                # Check for unusual mapping after all other mappings found
                if not found:
                    letter_index += 1

        if not found:
            letter_index = starting_letter_index

    letter_phone_mapping = get_unusual_mappings(spelling, letter_phone_mapping)
    
    final_letter_phone_mapping = []
    for mapping in letter_phone_mapping:
        if mapping[1] != None:
            final_letter_phone_mapping.append(mapping)
            
    letter_phone_mapping = final_letter_phone_mapping
    
    return letter_phone_mapping

# Get all possible letters that could map to a phone at the given index
def get_candidate_mappings(spelling, phone):
    possible_letters = []

    # Get the letters known to make this sound, longest to shortest
    all_known_mappings = sorted(PHONE_TO_LETTER[phone], key=len, reverse=True)

    # For every letter in the word, check if the letters at & after the index map to the phone
    for index in range(len(spelling)):
        # For every set of letters that are known to make the sound of this phone
        for letters in all_known_mappings:
            # If the letters in the word match the letters known to make the sound
            if spelling.startswith(letters, index):
                possible_letters += [(letters, index)]

    return possible_letters

# Next min index of next phone
def min_next_mapping_position(spelling, candidate_letter_phone_mappings, phone_index, word_index):
    # print(candidate_letter_phone_mappings)
    if phone_index != len(candidate_letter_phone_mappings) - 1: # Check that this isn't the last phone
        # Loop through the remaining phones
        for i in range(phone_index + 1, len(candidate_letter_phone_mappings)):
            candidate_letters = candidate_letter_phone_mappings[i][1]
            # print(f"Next mapping candidates: {candidate_letters}")
            # If there are candidate letters for this phone
            if len(candidate_letters) > 0:
                # Get the min position in the word of the letters for the next phone
                for _, position_in_word in candidate_letters:
                    if position_in_word > word_index:
                        # print(f"Position of next mapping: {position_in_word}")
                        return position_in_word

    return len(spelling) - 1
        


# Get phone-letter mapping
# Improved by looking at every set of letters in the word that could map to the phone
def improved_mapping(spelling, pronunciation):

    letter_phone_mapping = []

    # Get every set of letters in the word that are known to make the sound of each phone
    phone_list = pronunciation.split()
    candidate_letter_phone_mappings = list(map(lambda x: (x, get_candidate_mappings(spelling, x)), phone_list))
    # print(candidate_letter_phone_mappings)

    current_position_in_word = 0
    prev_position_in_word = 0
    checkpoint_position_in_word = 0
    phone_index = 0
    while phone_index < len(candidate_letter_phone_mappings):
        tried_ignoring_next_min = False
        tried_new_letters = False
        match_found = False
        phone, candidate_letters = candidate_letter_phone_mappings[phone_index]

        # print(spelling)
        print("----------------------------------")
        print(f"Current position: {current_position_in_word}")
        print(f"Phone: {phone}")
        print(f"Candidates: {candidate_letters}")
        print(letter_phone_mapping)
        # print([x for x in candidate_letters if x not in {(y[1],y[2]) for y in letter_phone_mapping if len(y) == 3}])
        # If any letters were found in the word that are known to map to this phone
        if len([x for x in candidate_letters if x not in {(y[1],y[2]) for y in letter_phone_mapping if len(y) == 3}]) > 0:
            # print("Enough letters") 
            # Look through the candidate letters (by index from longest to shortest at each index)
            for letters, letter_position_in_word in candidate_letters:
                # print(letters)
                print(f"Current pos: {current_position_in_word}")
                print(f"Letter pos: {letter_position_in_word}")
                # If the candidate letters are at or past the current position in the word
                if letter_position_in_word >= current_position_in_word:
                    # print("At or past current position")
                    print(f"Pos of last char: {letter_position_in_word + len(letters) - 1}")
                    print(f"Min next: {min_next_mapping_position(spelling, candidate_letter_phone_mappings, phone_index, current_position_in_word)}")
                    print(f"Position of last char in word: {len(spelling) - 1}")
                    # If there is a phone after this one, make sure this mapping comes before it's mapping
                    if (letter_position_in_word + len(letters) - 1 < min_next_mapping_position(
                        spelling, 
                        candidate_letter_phone_mappings,
                        phone_index,
                        current_position_in_word) 
                        or
                        letter_position_in_word + len(letters) - 1 == len(spelling) - 1):
                        print(f"Selected letters: {letters}")
                        # print(letter_position_in_word)
                        # Save this mapping to the letter/phone mapping list
                        letter_phone_mapping += [(phone, letters, letter_position_in_word)]
                        # print(letters)
                        # print(letter_position_in_word)
                        checkpoint_position_in_word = prev_position_in_word
                        prev_position_in_word = current_position_in_word
                        current_position_in_word = letter_position_in_word + len(letters)
                        # print(current_position_in_word)
                        phone_index += 1
                        match_found = True
                        break

            # First assume the attempted mapping is correct and being blocked by next mapping position min
            if match_found == False:
                print("tried ignoring next min position")
                for letters, letter_position_in_word in candidate_letters:
                    if letter_position_in_word >= current_position_in_word:
                        if tried_ignoring_next_min == False:
                            letter_phone_mapping += [(phone, letters, letter_position_in_word)]
                            checkpoint_position_in_word = prev_position_in_word
                            prev_position_in_word = current_position_in_word
                            current_position_in_word = letter_position_in_word + len(letters)
                            phone_index += 1
                            match_found = True
                            break
            
            # ! This should be more iterative in case the solution isn't the next one selected
            # If there is no match but there were candidates, assume previous mapping is incorrect
            if tried_new_letters == False and match_found == False and phone_index != 0:
                print("Tried resetting")
                # print(phone)
                tried_new_letters = True
                prev_candidates = candidate_letter_phone_mappings[phone_index - 1]
                prev_selected = letter_phone_mapping[-1]
                # If there were other options
                if len(prev_candidates[1]) > 1:
                    # The valid options are those that came before the one that was previously selected 
                    remaining_candidates = [x for x in prev_candidates[1] if x[1] != prev_selected[1] and x[1] < prev_selected[2]]
                    # print(remaining_candidates)
                    if len(remaining_candidates) == 0:
                        continue
                    # Revert current position
                    current_position_in_word = checkpoint_position_in_word
                    prev_position_in_word = checkpoint_position_in_word
                    # Retry finding mapping, ignoring next mapping min position
                    for letters, letter_position_in_word in remaining_candidates:
                        if letter_position_in_word >= current_position_in_word:
                            # print(f"Re-selected letters: {letters}")
                            letter_phone_mapping[-1] = (phone, letters, letter_position_in_word)
                            current_position_in_word = letter_position_in_word + len(letters)
                            break
        else:
            if len(letter_phone_mapping) == 0:
                pos = 0
            else:
                pos = letter_phone_mapping[-1][2]
            letter_phone_mapping += [(phone, None, pos)]
            phone_index += 1

    letter_phone_mapping = get_unusual_mappings(spelling, letter_phone_mapping)
        
    final_letter_phone_mapping = []
    for mapping in letter_phone_mapping:
        if mapping[1] != None:
            final_letter_phone_mapping.append(mapping)
            
    letter_phone_mapping = final_letter_phone_mapping

    # print(letter_phone_mapping)

    return letter_phone_mapping

# def get_phone_letter_mapping(spelling, pronunciation):
#     # print(f"spelling in breakdown: {spelling}")
#     # print(f"pronunciation in breakdown: {pronunciation}")
#     letter_phone_mapping = []
#     letter_index = 0

#     # See if the letters in the word match any of the possible letters for this phone
#     # print(f"pronunciation split: {pronunciation.split()}")
#     phone_list = pronunciation.split()
#     for phone in phone_list:
#         starting_letter_index = letter_index

#         # Check the possible letters for this phone, starting with the longest ones first
#         possible_letters = sorted(PHONE_TO_LETTER[phone], key=len, reverse=True)
#         print(possible_letters)
#         # Search the word for a segment that matches the current phone
#         matched = False
#         while not matched and letter_index < len(spelling):
#             for letters in possible_letters:
#                 # Check in the next segment of the word is these letters
#                 if spelling.startswith(letters, letter_index):
#                     mapping = (phone, letters, letter_index)
#                     letter_phone_mapping.append(mapping)
#                     letter_index += len(letters)
#                     matched = True
#                     break

#                 # If a match is not found, check if trailing letter of previous mapping can be moved to the start of the current mapping
#                 # E.g., pe -> P but r -/-> ER whereas p -> P and er -> ER
#                 # TODO: Consider cases where multiple trailing letters might need to be moved to the start of the current mapping
#                 if letter_phone_mapping and not matched:
#                     prev_phone, prev_letters, prev_letter_index = letter_phone_mapping[-1]
#                     # print(f"letter phone mapping: {letter_phone_mapping}")
#                     # print(f"prev phone: {prev_phone}")
#                     # print(f"prev letters: {prev_letters}")
#                     # print(f"prev letter index: {prev_letter_index}")
#                     remaining_prev_letters = prev_letters[:-1]
#                     prev_is_still_match = remaining_prev_letters in PHONE_TO_LETTER[prev_phone]
#                     if spelling.startswith(letters, letter_index - 1) and prev_is_still_match:
#                         mapping = (phone, letters, letter_index - 1)
#                         letter_phone_mapping[-1] = (prev_phone, remaining_prev_letters, prev_letter_index)
#                         letter_phone_mapping.append(mapping)
#                         letter_index += len(letters) - 1
#                         matched = True
#                         break

#             # If the next letters don't match the phone, there are either silent letters or a phone that doesn't have a direct letter representation
#             if not matched:
#                 # If there is another phone after in the word, check if it can match the current segment
#                 if phone_list.index(phone) + 1 < len(phone_list):
#                     next_phone = phone_list[phone_list.index(phone) + 1]
#                     # print(f"next phone: {next_phone}")
#                     next_possible_letters = sorted(PHONE_TO_LETTER[next_phone], key=len, reverse=True)
#                     for letters in next_possible_letters:
#                         # If a match is found, let the next phone handle this segment of the word
#                         if spelling.startswith(letters, letter_index):
#                             matched = True
#                             break

#             # If no match for the current or next phone is found, move to the next letter
#             if not matched:
#                 letter_index += 1

#         if not matched:
#             letter_index = starting_letter_index

#     return letter_phone_mapping


# improved_mapping("abbruzzese",'AA B R UW T S EY Z IY')
import pronouncing

test_word = "example"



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

print(word_length(test_word))
print(difficult_orthography(test_word))
print(vowel_digraph("Eager"))
print(vowel_digraph("Beautiful"))
print(consonant_digraph("Photo"))
print(consonant_digraph("Which"))
print(consonant_digraph("Shacking"))

# Word-Level Feature Extractor
**Jack Lanoie, Osman Barrie, Keely Fowler**

---
We built a Python program that checks words for features that make them harder to read. The code looks for seven specific issues: word length, difficult orthography, vowel digraphs, consonant digraphs, silent letters, homophones and uncommon words.

## What We Created ~ Artifact: Python Extraction Tool 

### Word Length (word_length)

- **How it works:** It counts how many letters are in the word using len(). If the word has 6 or more letters, it marks it as long (True) and returns the total count.
- **How we know it works:** Tested it at the cutoff point. A 5-letter word like "apple" returned False, while a 6-letter word like "banana" returned True.

### Difficult Orthography (difficult_orthograph)

- **How it works:** It loops through each letter of the word to check for "b", "d", "p", and "q". When it finds one, it records both the letter and its position in the word.
- **How we know it works:** When tested on the word "bed", it successfully flagged 'b' at position 0 and 'd' at position 2. A regular word like "cat" returned an empty list.

### Digraphs (vowel_digraph & consonant_digraph)

- **How they work:** Both functions slide a 2-letter window across the word to look for multi-letter sound combinations:
    
    - vowel_digraph checks for pairs like "oa", "ea", and "ai".
    - consonant_digraph checks for pairs like "sh", "ch", and "th".
    
    If any match, they return True along with the pairs they found.
    
- **How we know they work:** Testing "boat" caught "oa", and testing "thick" caught both "th" at the start and "ck" at the end.
    

### Silent Letters (silent_letters)

- **How it works:** Compares the word's letters against an alignment algorithm (get_pronunciation_breakdown) that maps spoken sounds to letters. Any letter left without a sound is flagged as silent.
- **How we know it works:** Tested with "knight"—it correctly caught the silent 'k' at index 0 and 'gh' at indices 3–4, while a fully phonetic word like "cat" returned none.

### Homophones (get_homophones)

- **How it works:** Using the pronouncing library, it checks the word's pronunciation against a dictionary database. It searches for any other words with the exact same sound, removes the original word from the list, and returns the matches.
- **How we know it works:** Passing "knight" correctly found "night". Passing a word with no sounding twins, like "orange", returned an empty list.

### Uncommon Words (uncommon_word)

- **How it works:** Uses wordfreq to get a Zipf score, which rates how common a word is on a scale of ~ 0 (rare) to 7 (common), and flags any word that scores below 3.
- **How we know it works:** Common words like "the" scored ~7.5 (False), while rare words like "obfuscate" scored ~2.1 (True).

> **Note: JEV**
> 
> We decided not to incorporate JEV into the workflow. JEV takes an input along with questions we define ahead of time, and depending on how we define the question, returns one of three structured response types: “Noul” (yes/no probability), choice, or score. While JEV could be used to make decisions about individual word features, our artifact relied on existing linguistic resources to extract the features identified in the Breaking Word Barriers paper. Language is complex and irregular; the English language especially has a number of exceptions and nuances that would be compounded by an additional model-based processing step. We concluded that JEV could add too much overhead (and potentially be slower/more expensive), so we chose instead to handle all processing through Python and existing libraries.

## What Went Well

In terms of building the artifact, we were able to leverage existing libraries (CMU Pronouncing Dictionary: ~126,000 words, wordfreq for Zipf frequency: metric for how common a word is) which allowed us to focus on writing and testing the logic for all seven word features. We tested each of the seven features with words that ranged from having none of the features to many of them (e.g., “knight” flagged a silent k, a silent gh, and found “night” as a homophone, whereas “cat” returned nothing). By the end of the week, we had a working tool that extracts all seven word-level features identified in the Breaking Word Barriers paper, giving us a solid foundation for the dataset and applications described in Next Steps.

As a group, we all remained in constant communication throughout the week. Once the line of communication was established through email, we messaged through an iMessage group chat for general plan overview and finding meeting times for Zoom. We had multiple Zoom meetings about the project discussing individual progress, what we planned to do, and how we planned to do it. Collaboration, brainstorming, and documenting our process was done largely through a shared Google Doc. A shared GitHub repository allowed us to flag issues for features to be implemented, and work in parallel.

## What Went Poorly

A difficult part of building the artifact was working around the inconsistencies of the English language. Since letters don’t map cleanly to the pronunciation of words, we built a dictionary that maps each sound in the CMU Pronouncing Dictionary to every spelling that can produce it (e.g., “f” sound mapped to “f”, “ph”, “ff”, “gh”), although some words fall outside of what any fixed set of rules can capture (see: Next Steps).

Regarding our group efforts, our main constraint was scheduling conflicts throughout the week. Communication was put forth by everyone in the group, but everyone had a very busy week so it was difficult to coordinate at times, and much of the collaboration had to happen asynchronously, which slowed down early momentum. This limited how much time we had to test more broadly and resolve edge cases. We had mentioned potentially implementing a chrome extension that applied these functions in a usable format, but due to limited time and scheduling conflicts that will be saved for future work.

## What We Would Do Differently

Next time, we would try to start on the project a bit sooner. It was unfortunate that this project was assigned while all the people in the group were quite busy, so it took much longer for us to find time to meet. Everything went according to plan, but that was one of the things that was a bit unfortunate.

## Next Steps

There is room for improvement with this tool and there are also applications for this tool that could make a meaningful, positive impact on the lives of readers, especially those with reading disabilities (e.g., dyslexia). We organize the next steps for this work into three categories: (1) bug fixes; (2) additional features; and (3) applications of the tool.

In testing we identified edge cases for which silent letters were misidentified. This misidentification is primarily caused by the inconsistencies in the way letters are pronounced in the English language. We found this to be especially true of loanwords from other languages (e.g., the letter “c” being pronounced “ch” is not typical in English but is the case with Italian loanwords like “cello”). Currently the tool is unable to map this relationship because it relies solely on a dictionary of letters that map to sounds and some of these uncommon mappings are missing. By identifying and adding more of these uncommon mappings to the dictionary the accuracy of the silent letter identification will improve.

We also do not currently identify vowel or consonant digraphs based on the sounds they produce. We only identify them as substrings of the word. This means that there are some cases where two letters may be marked as digraphs when they do not actually represent a single sound. In testing we found these false positives to be particularly common with compound words (e.g., “homeowner” contains “eo” but the two vowels are not combining to make a sound). Going forward, by identifying digraphs based on how the letters in the word map to its pronunciation we can improve the accuracy of the identification.

The next step in terms of features will be to set up a database to collect this word data being extracted into a single dataset. The tool could then be run against all English words, which would create a comprehensive dataset of these seven word-level features across the English language. This data could then be used to facilitate research and the creation of tools, particularly those designed to help people with reading difficulties.

One possible such tool that could be created using the data extracted from words using this program is a thesaurus that allows the user to specify word level features that they struggle with and search exclusively for synonyms that do not have those features. This could further be utilized in browser extensions that automatically identify words with features that the user has identified as challenging. It could then replace them with synonyms that are easier for the user to read, thus making reading websites more accessible for the users.
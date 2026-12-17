# word-level-feature-extractor
This tool extracts information about the following features from English words, which have been found to make reading more difficult for English readers with dyslexia:

  | Feature | Simple definition | Example |
  |---------|-------------------|---------|
  | Silent letters | Letters that are not pronounced | <u>k</u>nee |
  | Difficult orthograhpy | Letters that are visually similar to other letters | <u>b</u>e<u>d</u> |
  | Homophones | Words with the same pronunciation | <u>their</u>, <u>there</u>, <u>they're</u> |
  | Consonant digraphs | Consonants that make a sound together | <u>ph</u>one |
  | Vowel digraphs | Vowels that make a sound together | ab<u>ou</u>t |
  | Long words | Words with six or more characters | <u>cinematography</u> |
  | Uncommon words | Words that appear less frequently in a representative corpus | <u>linerboard</u>

This tool currently extracts information about the above features from every word in [The Carnegie Mellon University Pronouncing Dicitonary](http://www.speech.cs.cmu.edu/cgi-bin/cmudict?in=abatement) (via the [`pronouncing`](https://pypi.org/project/pronouncing/) library) and stores it in a JSON file called `output.json`.

The following is a breakdown of the JSON output:
| Key | Description | Example value |
|-----|-------------|---------|
| `"spelling"` | The word's spelling | `"should"` |
| `"pronunciation"` | The word's pronunciation | `"SH UH D"` |
| `"long_word"` | Whether the length of the word is greater than 5 | `true` |
| `"length"` | The length of the word | `6` |
| `"has_difficult_orthography"` | Whether the word contains orthographically difficult letters | `true` |
| `"orthographically_difficult_letter(s)"` | A list of the orthographically difficult letters & their positions in the word | `[{"letter": "d","position": 5}]` |
| `"has_vowel_digraph(s)"` | Whether the word contains vowel digraphs | `true` |
| `"vowel_digraphs"` | A list of the vowel digraphs & their positions in the word | `[{"letters": "ou","position": 2}]` |
| `"has_consonant_digraph(s)"` | Whether the word contains consonant digraphs | `true` |
| `"consonant_digraph(s)"` | A list of the consonant digraphs & their positions in the word | `[{"letters": "sh","position": 0}]` |
|`"has_silent_letter(s)"` | Whether the word contains silent letters | `true` |
|`"silent_letter(s)"` | A list of silent letters & their positions in the word | `[{"letter": "l","position": 4}]` |
| `"has_homophone(s)"` | Whether the word has homophones | `true` |
| `"homophones(s)"` | A list of the word's homophones | `["schuld"]` |
| `"uncommon_word"` | Whether the word has a Zipf score below 3 | `false` |
| `"Zipf_score"` | The word's Zipf score | `5.99` |

NOTE: The Zipf score is calculated using the [`wordfreq`](https://pypi.org/project/wordfreq/) library, which bases it's Zipf scoring on the frequency of words within a project called [Equisite Corpus](https://github.com/LuminosoInsight/exquisite-corpus). For it's English language data, to be representative of the entire English language, Equisite Corpus compiles text from several different domains including: Wikipedia, subtitles, news, books, web, Twitter, and Reddit.

## Dependencies
```
pip install pronouncing wordfreq
```
## Run locally
### Generate dataset
```
python3 main.py
```
Output:
- In `output.json` you can see the extracted information about the word-level features for every word in the CMU Pronouncing Dictionary.
### Use demo
Input:
- Change the word being passed to `get_word_features` on line 4 of `demo.py`. 

Run:

```
python3 demo.py
```
Output:
- On the command line you can see how this tool is mapping the spelling of the word you've entered with it's pronunciation.
- In `demo.json` you can see the output of the feature extraction.

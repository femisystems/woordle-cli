# Score System

The game score system is used to determine the degree of correctness of a guess word.
Each letter of the original / target word is alloted a weight of 1, so that the total score is 5.
For each guess attempt, the letters of the guess word are equally weighted from 0 to 1 based on the following factors:

**Score 1: Match**
A letter at _*index n*_ in guess is said to have a weight of 1 if and only if:

1. It occurs in target at the same index
2. The index has not already been scored 1

**Score 0.5: Partial Match**
A letter at _*index n*_ in guess is said to have a weight of 0.5 if and only if:

3. It occurs in target but not at the same index
4. The index has not already been scored 1

**Score 0: No Match**
A letter at _*index n*_ in guess is said to have a weight of 0 if and only if:

1. It does not occur in target

Note:
In the original wordle game, a word is valid if it exists in the pool of 5-letter words predefined by the system. Because this system will be tested with a smaller pool of words, this is a rule we are going to gracefully ignore. The criteria for a guess to be accepted are:

1. The word must be alphabets only. Alphanumeric words or words with special characters or symbols will be rejected.
2. The word must a 5 letter word. No more; no less.

**Example**
Consider the following target and guess words CLASP and PLANT respectively:
+---+---+---+---+---+
| C | L | A | S | P | score: 5
+---+---+---+---+---+
| P | L | A | N | T | score: 2.5
+---+---+---+---+---+

1. The first letter "P" has a weight of 0.5 because it occurs in the target, but at a different position
2. The second letter "L" has a weight of 1 because it occurs in target at the same position.
3. The third letter "A" has a weight of 1 because it also occurs in target at the same position.
4. The fourth letter "N" has a weight of 0 because it does not occur in target
5. The fifth letter "T" has a weight of 0 because it does not occur in target

### 0 score

+---+---+---+---+---+
| C | L | A | S | P |
+---+---+---+---+---+
| A | P | P | L | E | score: 1.5
+---+---+---+---+---+
| P | L | A | N | T | score: 2.5
+---+---+---+---+---+
| C | L | A | P | S | score: 4
+---+---+---+---+---+
| C | L | A | S | P | score: 5
+---+---+---+---+---+

```json
// weights
[0.5, 0.5, 0, 0.5, 0]

// matches
[2,4,1,]
```

⬜🟩⬜⬜🟨
⬜🟩🟩⬜⬜
⬜🟩🟩⬜⬜
🟨🟩🟩⬜⬜
🟩🟩🟩🟩🟩

# ================================
# CANTEEN FEEDBACK REPORT
# ================================

# ---------- SETUP (given to you) ----------
from textblob import TextBlob

POSITIVE, NEGATIVE = 0.25, -0.25
feedback = [
    "The pasta was delicious and the staff were friendly.",
    "The queue was too long and the soup was cold.",
    "Lunch was okay.",
    "I love the new fruit salad!",
    "The chairs are broken and the room is dirty.",
    "Great, they forgot my order again.",
    "The pizza on Friday is amazing.",
    "Food is served at noon.",
]
print(f"{len(feedback)} feedback cards")

# ---------- PART 1: score every card ----------
print("\nPART 1: Scores")
# YOUR CODE HERE
# Make a list called scores: the polarity of every card, in the same order as feedback.
# Then print every card with its score, the score first with a sign and 2 decimals.
def analyse(text, include_clues = False):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    clues = []
    if include_clues == True:
        assessment = analysis.sentiment_assessments.assessments
        for clue, score, _, _ in assessment:
            clues.append((clue, score))
        return polarity, clues
    return polarity


    

scores = [analyse(sentence) for sentence in feedback]
for i in range(len(feedback)):
    print(f"{scores[i]:+.2f}: {feedback[i]}")

# ---------- PART 2: moods and counts ----------
print("\nPART 2: Moods")
# YOUR CODE HERE
# Make a list called moods: "Positive" above POSITIVE, "Negative" below NEGATIVE, otherwise "Neutral".
# Then print how many cards have each mood, in the order Positive, Neutral, Negative.
positive, neutral, negative = 0, 0, 0
for i in range(len(feedback)):
    if scores[i] > POSITIVE:
        positive += 1
    elif scores[i] < NEGATIVE:
        negative += 1
    else:
        neutral += 1

print("Positive: " + str(positive))
print("Negative: " + str(negative))
print("Neutral: " + str(neutral))

# ---------- PART 3: best and worst ----------
print("\nPART 3: Best and worst")
# YOUR CODE HERE
# Find the POSITION of the highest score (best) and of the lowest score (worst).
# Print each one's score and its card.
max_polarity, min_polarity = max(scores), min(scores)
max_index, min_index = scores.index(max_polarity), scores.index(min_polarity)
print(f"Best ({max_polarity}): {feedback[max_index]}")
print(f"Worst ({min_polarity}): {feedback[min_index]}")

# ---------- PART 4: why the worst card scored low ----------
print("\nPART 4: Clues for the worst card")
# YOUR CODE HERE
# Print every clue word of the worst card with its score, like in Sentiment Spy.
_, min_clues = analyse(feedback[min_index], include_clues=True)
for clue, score in min_clues:
    print(f"'{clue[0]}': {score:+.2f}")

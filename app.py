import re

positive_words = {
    "good", "great", "awesome", "amazing", "fantastic", "love", "loved",
    "enjoyed", "best", "nice", "super", "excellent", "wonderful", "fun"
}

negative_words = {
    "bad", "worst", "terrible", "awful", "hate", "hated", "boring",
    "waste", "poor", "slow", "disappointed", "annoying", "dull", "horrible"
}

print("--- AI Sentiment Analyzer ---")
review = input("Oru movie review type pannunga (in English): ").lower()

words = re.findall(r"[a-z']+", review)

pos_count = sum(1 for w in words if w in positive_words)
neg_count = sum(1 for w in words if w in negative_words)
score = pos_count - neg_count

print(f"\nPositive words: {pos_count} | Negative words: {neg_count} | Score: {score}")

if score > 0:
    print("Result: Positive Review! 😊")
elif score < 0:
    print("Result: Negative Review! 😠")
else:
    print("Result: Neutral Review! 😐")
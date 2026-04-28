from textblob import TextBlob
print(" Customer Review Sentiment Analyzer\n")
while True:
    review = input("Enter a review (or type 'exit' to quit): ")

    if review.lower() == 'exit':
        print("Exiting program...")
        break

    analysis = TextBlob(review)
    polarity = analysis.sentiment.polarity
    percentage = polarity * 100
    print(f"Polarity Score: {percentage:.0f}%")

    if polarity > 0:
        print("Sentiment: Positive 😊\n")
    elif polarity < 0:
        print("Sentiment: Negative 😠\n")
    else:
        print("Sentiment: Neutral 😐\n")


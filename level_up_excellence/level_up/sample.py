import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Download Vader lexicon
nltk.download('vader_lexicon')

# Initialize Sentiment Intensity Analyzer
sid = SentimentIntensityAnalyzer()

# Sample text
text = "NLTK is a fantastic library for natural language processing."

# Perform sentiment analysis
scores = sid.polarity_scores(text)

# Output the sentiment scores
print("Sentiment scores:", scores)

# Determine overall sentiment
if scores['compound'] >= 0.05:
    print("Overall sentiment: Positive")
elif scores['compound'] <= -0.05:
    print("Overall sentiment: Negative")
else:
    print("Overall sentiment: Neutral")

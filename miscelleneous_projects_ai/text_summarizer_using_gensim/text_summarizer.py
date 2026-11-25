import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# Download stopwords (only needed once)
nltk.download("stopwords")
nltk.download("punkt")

# Example text for summarization
text = """
Artificial intelligence (AI) refers to computer systems designed to perform tasks that 
normally require human intelligence, such as learning, reasoning, and decision‑making. 
It uses techniques like machine learning, natural language processing, and computer vision 
to analyze data, recognize patterns, and make predictions. AI is widely used in everyday 
tools such as voice assistants, recommendation systems, and navigation apps, 
helping automate tasks and improve efficiency in fields like healthcare, finance, 
and transportation.

AI continues to evolve rapidly, offering significant benefits but also raising important 
concerns. It enhances productivity, supports early disease detection, and powers 
innovations like autonomous vehicles and smart devices. However, issues such as data privacy,
 job displacement, and ethical decision‑making remain major challenges. As AI becomes more 
 integrated into society, responsible development and clear regulations are essential to 
 ensure it is used safely and fairly for the benefit of all.
"""

# Fuction to generate a frequency-based summary
def summarize_text(text, num_scentences=2):
    # Tokenize text into scentences and words
    sentences = sent_tokenize(text)
    words = word_tokenize(text.lower())

    # Filter out stopwords and non-alphabetic words
    stop_words = set(stopwords.words("english"))
    word_frequencies = {}

    for word in words:
        if word.isalpha() and word not in stop_words:
            word_frequencies[word] = word_frequencies.get(word, 0) + 1

    # Score each scentence based on word frequency
    sentence_scores = {}
    for sentence in sentences:
        for word in word_tokenize(sentence.lower()):
            if word in word_frequencies:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_frequencies[word]

    # Sort sentences by score and select the top `num_sentences`
    summary_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:num_scentences]
    summary = " ".join(summary_sentences)
    return summary

# Generate and print the summary
summary = summarize_text(text, num_scentences=2)
print(f"Original Text:\n", text)
print(f"\nSummary:\n", summary)

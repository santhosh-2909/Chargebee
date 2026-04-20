# Day-3_NLP.py — Natural Language Processing
# Chargebee Python Training
#
# Install required libraries:
#   pip install nltk scikit-learn

import nltk

# Download required NLTK data
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("averaged_perceptron_tagger", quiet=True)

from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk import pos_tag

# ============================================================
# Sample Texts
# ============================================================
text1 = """Natural Language Processing (NLP) is a subfield of linguistics and 
artificial intelligence. It helps computers understand, interpret, and generate 
human language. NLP is used in chatbots, translation, and sentiment analysis."""

text2 = "The cats are running quickly. Dogs barked loudly. Birds are flying high."

# ============================================================
# 1. Sentence Tokenization
# ============================================================
print("=== Sentence Tokenization ===")
sentences = sent_tokenize(text1)
for i, s in enumerate(sentences):
    print(f"  Sentence {i+1}: {s.strip()}")

# ============================================================
# 2. Word Tokenization
# ============================================================
print("\n=== Word Tokenization ===")
words = word_tokenize(text1)
print(f"  Total tokens: {len(words)}")
print(f"  First 10 tokens: {words[:10]}")

# Tokenize just letters/words (no punctuation)
alpha_words = [w for w in words if w.isalpha()]
print(f"  Alpha words only: {alpha_words[:10]}")

# ============================================================
# 3. Stop Word Removal
# ============================================================
print("\n=== Stop Word Removal ===")
stop_words = set(stopwords.words("english"))
print(f"  Total English stop words: {len(stop_words)}")
print(f"  Sample stop words: {list(stop_words)[:8]}")

filtered_words = [w for w in alpha_words if w.lower() not in stop_words]
print(f"\n  Original words ({len(alpha_words)}): {alpha_words[:8]}")
print(f"  After removal ({len(filtered_words)}):  {filtered_words[:8]}")

# ============================================================
# 4. Stemming
# ============================================================
print("\n=== Stemming (Porter Stemmer) ===")
stemmer = PorterStemmer()

sample_words = ["running", "runs", "runner", "easily", "fairly",
                "studies", "studying", "happiness", "processing"]

print(f"  {'Word':<15} {'Stem':<15}")
print(f"  {'-'*30}")
for word in sample_words:
    print(f"  {word:<15} {stemmer.stem(word):<15}")

stemmed_text = [stemmer.stem(w) for w in filtered_words]
print(f"\n  Stemmed text: {stemmed_text[:8]}")

# ============================================================
# 5. Lemmatization
# ============================================================
print("\n=== Lemmatization (WordNet) ===")
lemmatizer = WordNetLemmatizer()

examples = [
    ("cats", "n"),
    ("running", "v"),
    ("better", "a"),
    ("quickly", "r"),
    ("studies", "v"),
    ("feet", "n"),
]

print(f"  {'Word':<12} {'POS':<8} {'Lemma':<12}")
print(f"  {'-'*32}")
for word, pos in examples:
    lemma = lemmatizer.lemmatize(word, pos)
    print(f"  {word:<12} {pos:<8} {lemma:<12}")

lemmatized = [lemmatizer.lemmatize(w) for w in filtered_words]
print(f"\n  Lemmatized: {lemmatized[:8]}")

# Stem vs Lemmatize comparison
print("\n=== Stem vs Lemmatize Comparison ===")
test_words = ["running", "happiness", "studies", "better", "geese"]
print(f"  {'Word':<12} {'Stemmed':<15} {'Lemmatized':<12}")
print(f"  {'-'*39}")
for w in test_words:
    print(f"  {w:<12} {stemmer.stem(w):<15} {lemmatizer.lemmatize(w):<12}")

# ============================================================
# 6. Part-of-Speech (POS) Tagging
# ============================================================
print("\n=== POS Tagging ===")
tokens = word_tokenize(text2)
pos_tags = pos_tag(tokens)
print(f"  Sentence: {text2}")
print(f"  POS Tags: {pos_tags}")

pos_labels = {
    "NN": "Noun", "NNS": "Noun(plural)", "VBZ": "Verb",
    "VBG": "Verb(gerund)", "VBP": "Verb(present)", "RB": "Adverb",
    "JJ": "Adjective", "DT": "Determiner", "IN": "Preposition"
}
print("\n  Readable tags:")
for word, tag in pos_tags:
    label = pos_labels.get(tag, tag)
    print(f"    {word:<15} → {label}")

# ============================================================
# 7. Frequency Distribution
# ============================================================
print("\n=== Word Frequency ===")
from collections import Counter

all_words = word_tokenize(text1.lower())
clean_words = [w for w in all_words if w.isalpha() and w not in stop_words]
freq = Counter(clean_words)
print("  Top 10 most common words:")
for word, count in freq.most_common(10):
    bar = "#" * count
    print(f"    {word:<20} {count:>3}  {bar}")

# ============================================================
# 8. Bag of Words (BoW)
# ============================================================
print("\n=== Bag of Words Model ===")
from sklearn.feature_extraction.text import CountVectorizer

corpus = [
    "I love Python programming",
    "Python is great for NLP and machine learning",
    "NLP uses natural language processing techniques",
    "Machine learning helps in text classification"
]

vectorizer = CountVectorizer()
bow_matrix = vectorizer.fit_transform(corpus)

print(f"  Vocabulary size: {len(vectorizer.vocabulary_)}")
print(f"  Vocabulary: {list(vectorizer.get_feature_names_out())}")
print(f"\n  BoW Matrix (shape: {bow_matrix.shape}):")
print(f"  {bow_matrix.toarray()}")

# ============================================================
# 9. TF-IDF
# ============================================================
print("\n=== TF-IDF ===")
from sklearn.feature_extraction.text import TfidfVectorizer

tfidf_vectorizer = TfidfVectorizer()
tfidf_matrix = tfidf_vectorizer.fit_transform(corpus)

print(f"  TF-IDF Matrix shape: {tfidf_matrix.shape}")
feature_names = tfidf_vectorizer.get_feature_names_out()

print("\n  TF-IDF Scores for each document:")
for i, doc in enumerate(corpus):
    print(f"\n  Doc {i+1}: \"{doc}\"")
    scores = tfidf_matrix[i].toarray()[0]
    top_indices = scores.argsort()[-3:][::-1]
    for idx in top_indices:
        if scores[idx] > 0:
            print(f"    '{feature_names[idx]}': {scores[idx]:.4f}")

# ============================================================
# 10. Simple Sentiment (Rule-Based)
# ============================================================
print("\n=== Simple Sentiment Analysis ===")

positive_words = {"good", "great", "excellent", "amazing", "love",
                  "best", "happy", "wonderful", "fantastic", "nice"}
negative_words = {"bad", "terrible", "hate", "worst", "awful",
                  "horrible", "poor", "sad", "ugly", "wrong"}

def simple_sentiment(text):
    tokens = word_tokenize(text.lower())
    pos = sum(1 for w in tokens if w in positive_words)
    neg = sum(1 for w in tokens if w in negative_words)
    if pos > neg:
        return f"Positive (pos={pos}, neg={neg})"
    elif neg > pos:
        return f"Negative (pos={pos}, neg={neg})"
    else:
        return f"Neutral (pos={pos}, neg={neg})"

test_sentences = [
    "Python is amazing and I love using it!",
    "This is a terrible and awful experience.",
    "The weather is okay today.",
    "Great work! The best solution I've seen.",
]

for sentence in test_sentences:
    result = simple_sentiment(sentence)
    print(f"  \"{sentence}\"")
    print(f"   → {result}\n")

print("✅ Day 3 Complete!")
print("\nLibraries used: nltk, scikit-learn")
print("pip install nltk scikit-learn")

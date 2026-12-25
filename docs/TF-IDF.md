# TF-IDF (Term Frequency–Inverse Document Frequency)

## 1. What is TF-IDF?

TF-IDF is a **text feature extraction technique** used in Natural Language Processing (NLP).

Machine learning algorithms generally require numerical input. However, our dataset contains text sentences.

TF-IDF converts text into numerical representations by assigning weights to words based on their importance.

In Inkhue, we use TF-IDF to convert sentences into numerical features that can be passed to a Logistic Regression classifier for emotion detection.

**Important:** TF-IDF does not understand the meaning or emotion of a sentence. It captures statistical patterns in words.

---

## 2. Why do we need TF-IDF?

Consider these sentences:

1. "I love learning Python."
2. "I feel sad today."
3. "I love machine learning."

A machine learning model cannot directly use these raw sentences as numerical input.

We need to represent each sentence using numbers.

One simple approach is counting how often each word appears. This is called Bag of Words.

However, common words such as "the", "is" and "and" may appear frequently without being useful for distinguishing documents.

TF-IDF improves on simple word counting by considering both:

- How frequently a word appears in a particular document.
- How common or rare that word is across all documents.

---

## 3. Understanding TF-IDF

TF-IDF has two components:

### A. Term Frequency (TF)

Term Frequency measures how frequently a word appears in a particular document.

A simple formula is:

\[
TF(t,d)=\frac{\text{Count of term }t\text{ in document }d}{\text{Total terms in document }d}
\]

Example:

Sentence:

"I love learning Python because I love coding."

There are 8 words, and "love" appears twice.

\[
TF(\text{love})=\frac{2}{8}=0.25
\]

A higher term frequency means the word appears more often in that document.

### B. Inverse Document Frequency (IDF)

Inverse Document Frequency measures how rare or common a word is across a collection of documents.

Suppose we have 1,000 sentences:

- The word "the" appears in 900 sentences.
- The word "heartbroken" appears in 10 sentences.

"The" is very common, whereas "heartbroken" is relatively rare.

IDF reduces the weight of words that appear in many documents and gives relatively more weight to words that appear in fewer documents.

A commonly used smoothed formula is:

\[
IDF(t)=\log\left(\frac{N+1}{DF(t)+1}\right)+1
\]

Where:

- \(N\) = total number of documents.
- \(DF(t)\) = number of documents containing term \(t\).
- \(\log\) = logarithm.

The smoothing terms (+1) help avoid division by zero.

### C. Combining TF and IDF

The final TF-IDF score is:

\[
TFIDF(t,d)=TF(t,d)\times IDF(t)
\]

In simple terms:

- A word appearing frequently in one document can receive a higher TF score.
- A word appearing in fewer documents receives a higher IDF score.
- Combining both gives us a measure of the word's importance in that document relative to the collection.

**Remember:** A high TF-IDF score does not necessarily mean a word is emotionally important. It means the word is statistically distinctive.

---

## 4. How does TF-IDF work in Python?

We use Scikit-learn's `TfidfVectorizer`.

```python
from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer()

X_train = vectorizer.fit_transform(data["train"]["text"])

X_val = vectorizer.transform(data["validation"]["text"])
```

### Understanding the code

**1. Importing TfidfVectorizer**

```python
from sklearn.feature_extraction.text import TfidfVectorizer
```

- `sklearn` is Scikit-learn, a Python machine learning library.
- `feature_extraction` contains tools for converting raw data into numerical features.
- `TfidfVectorizer` converts text documents into TF-IDF feature vectors.

**2. Creating the vectorizer**

```python
vectorizer = TfidfVectorizer()
```

Creates an instance of the TF-IDF vectorizer.

At this point, it has not learned the vocabulary from our dataset.

**3. Fitting and transforming training data**

```python
X_train = vectorizer.fit_transform(data["train"]["text"])
```

This performs two operations:

- `fit()`: Learns the vocabulary and IDF statistics from the training text.
- `transform()`: Converts each training sentence into a numerical TF-IDF vector.

`fit_transform()` combines both operations.

**4. Transforming validation data**

```python
X_val = vectorizer.transform(data["validation"]["text"])
```

Converts validation sentences into numerical vectors using the vocabulary and IDF statistics already learned from the training data.

We do not call `fit()` again on validation data.

---

## 5. Understanding fit(), transform() and fit_transform()

| Method | Purpose |
|---|---|
| `fit()` | Learns information from the input data. |
| `transform()` | Converts data using previously learned information. |
| `fit_transform()` | Learns information and converts the same data. |

### Why do we fit only on training data?

To prevent **data leakage**.

Data leakage happens when information from validation or test data influences the model-training process.

If we fit the vectorizer on validation data, it learns vocabulary and IDF statistics from data that should be kept separate from training.

Correct approach:

- Training data: `fit_transform()`
- Validation data: `transform()`
- Test data: `transform()`

---

## 6. Understanding the output

Our Inkhue baseline produced:

```text
Training shape: (43410, 26379)
Validation shape: (5426, 26379)
```

A matrix's shape is represented as:

\[
(\text{Number of documents},\text{Number of features})
\]

Therefore:

**Training data:**
- 43,410 documents (sentences).
- 26,379 features (vocabulary columns).

**Validation data:**
- 5,426 documents.
- 26,379 features.

Why do both matrices have the same number of columns?

Because both datasets use the vocabulary learned from the training data.

### What is a feature?

A feature is a numerical input used by a machine learning model to make predictions.

In our case, each vocabulary term represents a feature.

For example, a simplified feature matrix might look like this:

| Sentence | love | sad | happy | anxious |
|---|---:|---:|---:|---:|
| Sentence 1 | 0.8 | 0 | 0.4 | 0 |
| Sentence 2 | 0 | 0.7 | 0 | 0.5 |
| Sentence 3 | 0.6 | 0 | 0 | 0 |

These values are illustrative, not actual Inkhue model output.

Each row represents a sentence, and each column represents a word feature.

The values represent TF-IDF weights.

---

## 7. How does TF-IDF connect to Logistic Regression?

TF-IDF does not predict emotions.

It only converts text into numerical features.

Our model then learns relationships between these features and emotion labels.

The process is:

1. Input: Raw sentences.
2. TF-IDF: Convert sentences into numerical vectors.
3. Logistic Regression: Learn patterns associated with emotion labels.
4. Prediction: Predict which emotion labels apply to a sentence.

For Inkhue:

```python
X_train = vectorizer.fit_transform(data["train"]["text"])
```

`X_train` contains the numerical input features.

```python
model.fit(X_train, y_train)
```

Logistic Regression learns from these features and their corresponding emotion labels.

---

## 8. Limitations of TF-IDF

TF-IDF is useful as a baseline, but it has important limitations.

### 1. No understanding of context

It does not understand how words relate to each other in a sentence.

For example:

- "I am happy."
- "I am not happy."

These sentences share most of their words, even though their meanings differ.

### 2. No inherent understanding of word order

TF-IDF generally treats a document as a collection of word features rather than understanding the sequence of words.

### 3. No understanding of synonyms

Words such as "happy", "joyful" and "cheerful" are treated as separate vocabulary terms.

TF-IDF does not automatically know that they have similar meanings.

### 4. Difficulty with sarcasm

For example:

"Wonderful, another exam. Just what I needed."

TF-IDF cannot reliably understand the sarcasm behind this sentence.

### 5. Large vocabulary

A large vocabulary can produce high-dimensional feature matrices, which can increase memory and computation requirements.

---

## 9. TF-IDF vs Transformers

| TF-IDF | Transformer models |
|---|---|
| Statistical text representation | Contextual text representation |
| Primarily word-based features | Learns contextual representations |
| Does not inherently understand word order | Can model word order and context |
| Relatively lightweight | Generally more computationally expensive |
| Useful as a baseline | Useful for more complex language tasks |

In Inkhue, we use TF-IDF with Logistic Regression as a traditional machine learning baseline.

We also use a pretrained RoBERTa model fine-tuned for GoEmotions as a more advanced emotion-classification approach.

Comparing these approaches helps us understand the trade-offs between traditional machine learning and transformer-based models.

---

## 10. Interview Questions and Answers

**Q1. What is TF-IDF?**

TF-IDF stands for Term Frequency–Inverse Document Frequency. It is a statistical technique used to convert text into numerical features by assigning weights to words based on their frequency in a document and their rarity across a collection of documents.

**Q2. Why did you use TF-IDF in your project?**

I used TF-IDF to convert text sentences into numerical features that Logistic Regression could process. It provides a lightweight and interpretable baseline for emotion classification.

**Q3. What is the difference between TF and IDF?**

TF measures how frequently a term appears in a particular document. IDF measures how common or rare that term is across the entire document collection.

**Q4. Why is IDF useful?**

It reduces the relative importance of words that appear in many documents and gives more weight to relatively rare, distinctive terms.

**Q5. What is a vocabulary in TF-IDF?**

It is the collection of unique terms learned from the training corpus. Each vocabulary term corresponds to a feature in the resulting numerical matrix.

**Q6. What is a feature vector?**

A feature vector is a numerical representation of a data sample. In our project, each sentence is represented by a vector of TF-IDF weights.

**Q7. Why do we use fit_transform() on training data and transform() on validation data?**

The vectorizer should learn its vocabulary and IDF statistics only from training data. Validation data must be transformed using those learned statistics to prevent data leakage.

**Q8. Does TF-IDF understand the meaning of words?**

No. It captures statistical information about word frequency, not semantic meaning or context.

**Q9. What are the limitations of TF-IDF for emotion detection?**

It struggles with negation, sarcasm, context, word order and synonyms. These limitations matter because emotion often depends on the meaning of an entire sentence rather than individual words.

**Q10. Why not directly use a Transformer model?**

A traditional TF-IDF and Logistic Regression pipeline provides a simpler, computationally lighter and more interpretable baseline. We can compare its performance with a transformer model to evaluate the benefits of contextual language representations.

---

## 11. Key Takeaways

- TF-IDF is a text feature extraction technique.
- It converts text into numerical representations.
- TF measures term frequency within a document.
- IDF measures how rare a term is across documents.
- TF-IDF combines both to calculate word weights.
- `TfidfVectorizer` implements this technique in Scikit-learn.
- `fit_transform()` learns and transforms training data.
- `transform()` applies learned statistics to validation and test data.
- TF-IDF does not understand context or semantic meaning.
- In Inkhue, TF-IDF supplies numerical features to Logistic Regression.

---

## 12. Where TF-IDF fits in the Inkhue ML workflow

```text
GoEmotions Dataset
        |
        v
   Raw Sentences
        |
        v
   TF-IDF Vectorizer
        |
        v
 Numerical Feature Matrix
        |
        v
 Logistic Regression
        |
        v
 Predicted Emotion Labels
        |
        v
      Evaluation
```

**Current project application:** TF-IDF is used in `src/baseline.py` as the feature extraction step for our Logistic Regression baseline.

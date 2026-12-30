from datasets import load_dataset
from sklearn.feature_extraction.text import TfidfVectorizer

# Load GoEmotions dataset
data = load_dataset("google-research-datasets/go_emotions", "simplified")

# Convert text into numerical TF-IDF features
vectorizer = TfidfVectorizer()
X_train = vectorizer.fit_transform(data["train"]["text"])
X_val = vectorizer.transform(data["validation"]["text"])

print("Training shape:", X_train.shape)
print("Validation shape:", X_val.shape)

# prepare the answers
from sklearn.preprocessing import MultiLabelBinarizer

binarizer = MultiLabelBinarizer(classes=range(28))
y_train = binarizer.fit_transform(data["train"]["labels"])
y_val = binarizer.transform(data["validation"]["labels"])

# train
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier

model = OneVsRestClassifier(LogisticRegression(max_iter=1000))
model.fit(X_train, y_train)

# measure
from sklearn.metrics import classification_report

predictions = model.predict(X_val)
names = data["train"].features["labels"].feature.names
print(classification_report(y_val, predictions, target_names=names, zero_division=0))

weighted_model = OneVsRestClassifier(
    LogisticRegression(max_iter=1000, class_weight="balanced")
)
weighted_model.fit(X_train, y_train)

weighted_predictions = weighted_model.predict(X_val)
print("WITH CLASS WEIGHTS")
print(classification_report(y_val, weighted_predictions, target_names=names, zero_division=0))
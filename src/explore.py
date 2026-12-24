from collections import Counter
from datasets import load_dataset

data = load_dataset("google-research-datasets/go_emotions", "simplified")
train = data["train"]
names = train.features["labels"].feature.names

print(data)
print(train[0])

counts = Counter(label for row in train for label in row["labels"])
for label, count in counts.most_common():
    print(names[label], count)
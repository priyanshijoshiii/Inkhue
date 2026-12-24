# Inkhue

Turn a piece of writing into a painting: one colour stripe per sentence, chosen by the emotion a model detects.

**Status:** planning. Nothing below is built or measured yet.

## 1. Goals

- Fine-tune a small text model and show whether it beats a simple baseline.
- Produce an image from any short piece of writing.
- Keep the user's writing on their own machine.

**Out of scope:** diagnosing mood or mental health, user accounts, training on private writing.

## 2. High-level design (HLD)

HLD answers: what are the big parts, and how does data move between them?

```mermaid
flowchart LR
  subgraph Offline training
    D[GoEmotions] --> P[Prepare labels] --> T[Train] --> E[Evaluate] --> M[(Saved model)]
  end
  subgraph Online app
    U[Your text] --> S[Split sentences] --> I[Predict] --> C[Map colours] --> R[Render image]
  end
  M --> I
```

| Choice | Instead of | Why | What we give up |
|---|---|---|---|
| Separate training and app | One notebook | Each can change without breaking the other | More files |
| One program | Microservices | One user, one small model | Parts cannot scale separately |
| Local inference | A hosted API | Writing stays private | Your machine does the work |
| No database | Storing entries | Nothing needs saving yet | No history |

## 3. Low-level design (LLD)

LLD answers: what are the modules, functions and data types inside those parts?

```
src/
  data.py       load and relabel the dataset
  split.py      text -> sentences
  models.py     keyword, baseline and DistilBERT models
  palette.py    emotion -> colour
  render.py     colours -> image
  train.py      training loop
  evaluate.py   metrics and error examples
app.py          Gradio interface
tests/
```

```python
from typing import Protocol

Scores = dict[str, float]  # emotion -> probability, each from 0 to 1

class EmotionModel(Protocol):
    def predict(self, sentences: list[str]) -> list[Scores]: ...

def split_sentences(text: str) -> list[str]: ...
def pick_colour(scores: Scores, threshold: float) -> str: ...  # hex colour
def render(colours: list[str], path: str) -> None: ...
```

Every model follows the same `EmotionModel` shape, so swapping one for another leaves the rest untouched.

`pick_colour` takes the highest-scoring emotion. If no score reaches the threshold, it uses neutral.

**Edge cases to test:** empty text, a very long sentence, emoji only, mixed languages.

## 4. ML system design

**Problem framing.** Multi-label classification: a sentence can carry several emotions. Each gets its own sigmoid score, trained with binary cross-entropy. Softmax would force the emotions to compete.

**Data.** GoEmotions (Reddit comments), using its published train, validation and test splits. Its 27 emotions plus neutral are grouped into 7: anger, disgust, fear, joy, sadness, surprise, neutral.

**Models, in order.**
1. Keyword rules, to get the pipeline working.
2. TF-IDF with logistic regression, as the baseline.
3. Fine-tuned DistilBERT.

**Metrics.** Macro-F1 and per-emotion precision and recall. Accuracy can look good while rare emotions fail.

**Threshold.** Tune it on the validation set. Use the test set only for the final comparison.

**Domain shift.** Reddit comments differ from personal writing. Hand-label about 50 non-private sentences in your own style and report results on them separately.

**Serving.** Load the model once at start-up, then predict sentences in batches.

**Monitoring.** For this size, keep a list of wrong predictions and review it. Log no user text.

## 5. Milestones

- [ ] Stripes from typed-in moods
- [ ] Ready-made model in the pipeline
- [ ] Data exploration
- [ ] Baseline and its scores
- [ ] Fine-tuned model
- [ ] Comparison and error analysis
- [ ] App and results in this README

## 6. Results

| Model | Macro-F1 (test) | Macro-F1 (own sentences) | Time per sentence |
|---|---|---|---|
| Baseline | to measure | to measure | to measure |
| DistilBERT | to measure | to measure | to measure |

## 7. Limitations

The model guesses the emotion expressed in words. It can miss sarcasm and context, and it says nothing reliable about how the writer actually feels.

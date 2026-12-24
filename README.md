# Inkhue

**Turn writing into a watercolour.**

Inkhue reads a piece of writing sentence by sentence, predicts the emotion in each one, and paints it as a soft patch of colour. The patches appear in reading order, so the picture follows how the writing changes.

**Status:** runs end to end with a ready-made emotion model. Fine-tuning my own model is the next goal.

## How it works

```mermaid
flowchart LR
  A[Your text] --> B[Split into sentences] --> C[Emotion model] --> D[Pick top emotion] --> E[Look up colour] --> F[Paint] --> G[painting.png]
```

| File | What it does |
|---|---|
| `src/main.py` | Reads your text and chooses which model to use |
| `src/split.py` | Splits text into sentences |
| `src/models.py` | `GoEmotionsModel` and the earlier `KeywordModel` |
| `src/pipeline.py` | Connects the steps and picks one mood per sentence |
| `src/palette.py` | Maps each emotion to a colour |
| `src/render.py` | Paints the watercolour with Pillow |

## The model

Inkhue uses [`SamLowe/roberta-base-go_emotions`](https://huggingface.co/SamLowe/roberta-base-go_emotions), a RoBERTa model that someone else fine-tuned on the GoEmotions dataset of Reddit comments. It predicts 27 emotions plus neutral.

- **Multi-label:** each emotion gets its own score from 0 to 1, because a sentence can carry more than one feeling.
- **One colour per sentence:** the highest score wins. Below a threshold of 0.5, the sentence is treated as neutral.
- **Batching:** all sentences are passed to the model together.

## Design choices

| Choice | Why | Trade-off |
|---|---|---|
| Small, separate modules | The model or renderer can change on its own | More files |
| Same `predict` method on every model | Models can be swapped without changing the pipeline | Each model must return the same shape |
| Ready-made model first | Proves the pipeline works and gives something to compare with | Not trained by me |
| Keyword model kept | A simple point of comparison that shows why context matters | Misses negation and unlisted words |
| Local app, no database | Your writing is processed on your computer and the text is not saved | No history |

## Limitations

- The model guesses the emotion expressed in words. It cannot tell how the writer actually feels.
- It was trained on Reddit comments, so it may misread personal or poetic writing.
- It can miss sarcasm and context from earlier sentences.
- The painting shows only the top emotion, so mixed feelings are lost.

## Roadmap

- [x] Keyword-based first version
- [x] Ready-made emotion model
- [x] Watercolour renderer
- [ ] Explore the GoEmotions data
- [ ] TF-IDF and logistic regression baseline
- [ ] Fine-tune DistilBERT
- [ ] Compare models (macro-F1, per-emotion precision and recall)
- [ ] FastAPI backend and website

No accuracy results have been measured yet.

## Setup

You need Python (developed on 3.13), Git and an internet connection for the first run. These commands are for Windows PowerShell.

```powershell
git clone https://github.com/priyanshijoshiii/Inkhue.git
cd Inkhue
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m src.main
```

On macOS or Linux, activate with `source .venv/bin/activate`.

Type or paste your text. To finish on Windows, press **Enter**, **Ctrl+Z**, **Enter** (on macOS or Linux, **Enter**, then **Ctrl+D**). The painting is saved as `painting.png`.

The first run downloads the model (about 500 MB), so it takes a while.

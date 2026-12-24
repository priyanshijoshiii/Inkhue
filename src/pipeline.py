from src.palette import pick
from src.split import split_sentences

def top_mood(scores, threshold= 0.5):
    if not scores:
        return "neutral"
    mood = max(scores, key=scores.get)
    return mood if scores[mood] >= threshold else "neutral"

def analyse(text, model):
    sentences = split_sentences(text)
    results = []
    for sentence, scores in zip(sentences, model.predict(sentences)):
        mood = top_mood(scores)
        results.append({"sentence": sentence, "mood": mood, "colour": pick(mood)})
    return results
    
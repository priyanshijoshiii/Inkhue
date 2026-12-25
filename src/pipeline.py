from src.palette import pick
from src.split import split_sentences

def top_mood(scores, threshold=0.3):
    emotions = {name: s for name, s in scores.items() if name != "neutral"}
    if not emotions:
        return "neutral"
    mood = max(emotions, key=emotions.get)
    return mood if emotions[mood] >= threshold else "neutral"

def analyse(text, model):
    sentences = split_sentences(text)
    results = []
    for sentence, scores in zip(sentences, model.predict(sentences)):
        mood = top_mood(scores)
        results.append({"sentence": sentence, "mood": mood, "colour": pick(mood)})
    return results
    
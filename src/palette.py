COLOURS = {
    # heavy
    "sadness": "#3A6EA5", "grief": "#1F2A44", "loneliness": "#5B6C8F",
    "despair": "#14141F", "emptiness": "#D9D9D6", "disappointment": "#7A8793",
    "melancholy": "#4F5D75", "emotional exhaustion": "#6E6A6F",
    # tense
    "anxiety": "#B5A642", "fear": "#4B2E5A", "frustration": "#B5523B",
    "helplessness": "#706677", "insecurity": "#A7929A", "overwhelm": "#5A1E3C",
    "restlessness": "#E07A2F", "self-doubt": "#8C8A93", "anger": "#D7263D",
    "frustrated hope": "#A68A64",
    # wistful
    "nostalgia": "#C8965A", "longing": "#8E5C8A", "yearning": "#A0527A",
    "vulnerability": "#E8C4C4", "sensitivity": "#C9B6E4", "ambivalence": "#8FA39A",
    "yearning for belonging": "#B07D9E", "desire for peace": "#A8DADC",
    # warm
    "tenderness": "#F4ACB7", "empathy": "#7FB7A4", "affection": "#F28482",
    "love": "#E0475B", "compassion": "#84A98C", "gratitude": "#E9B44C",
    "admiration": "#5E9ED6", "wonder": "#5E4AE3",
    # bright
    "joy": "#FFC93C", "hope": "#90DB8F", "ambition": "#8B1E9B",
    "determination": "#A4161A", "excitement": "#FF6B35", "pride": "#6A4C93",
    "anticipation": "#F77F00", "resilience": "#2D6A4F",
    "neutral": "#B8B8B8",
    
    "amusement": "#FFE066", "annoyance": "#C97B63", "approval": "#9BC1A0",
    "caring": "#F6BD9B", "confusion": "#9A8FB0", "curiosity": "#2EC4B6",
    "desire": "#B03060", "disapproval": "#8D6A5A", "disgust": "#6B7F3A",
    "embarrassment": "#E5989B", "nervousness": "#C9B458", "optimism": "#B7E4A0",
    "realization": "#7BDFF2", "relief": "#BDE0D0", "remorse": "#5C4B51",
    "surprise": "#FF9F1C",
}

def pick(mood):
    mood = mood.lower()
    return COLOURS.get(mood, COLOURS["neutral"])

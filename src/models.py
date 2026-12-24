import re


KEYWORDS = {
    # ==========================================
    # HEAVY EMOTIONS
    # ==========================================

    # sadness
    "sad": "sadness",
    "sadness": "sadness",
    "unhappy": "sadness",
    "miserable": "sadness",
    "upset": "sadness",
    "sorrow": "sadness",
    "tearful": "sadness",
    "heartbroken": "sadness",
    "downcast": "sadness",
    "dejected": "sadness",
    "gloomy": "sadness",
    "depressed": "sadness",
    "unpleasant": "sadness",
    "blue": "sadness",
    "downhearted": "sadness",
    "sullen": "sadness",
    "crying": "sadness",
    "weeping": "sadness",
    "tears": "sadness",

    # grief
    "grief": "grief",
    "grieving": "grief",
    "grieve": "grief",
    "mourn": "grief",
    "mourning": "grief",
    "bereaved": "grief",
    "bereavement": "grief",
    "loss": "grief",
    "devastated": "grief",
    "lament": "grief",
    "lamenting": "grief",
    "heartache": "grief",
    "mourner": "grief",
    "funeral": "grief",
    "orphaned": "grief",

    # loneliness
    "alone": "loneliness",
    "lonely": "loneliness",
    "isolated": "loneliness",
    "isolation": "loneliness",
    "abandoned": "loneliness",
    "excluded": "loneliness",
    "unwanted": "loneliness",
    "disconnected": "loneliness",
    "friendless": "loneliness",
    "forsaken": "loneliness",
    "unseen": "loneliness",
    "forgotten": "loneliness",
    "solitary": "loneliness",
    "alienated": "loneliness",

    # despair
    "despair": "despair",
    "desperate": "despair",
    "hopeless": "despair",
    "hopelessness": "despair",
    "defeated": "despair",
    "futile": "despair",
    "pointless": "despair",
    "worthless": "despair",
    "meaningless": "despair",
    "resigned": "despair",
    "bleak": "despair",
    "powerlessness": "despair",

    # emptiness
    "empty": "emptiness",
    "emptiness": "emptiness",
    "numb": "emptiness",
    "numbness": "emptiness",
    "hollow": "emptiness",
    "void": "emptiness",
    "blank": "emptiness",
    "vacant": "emptiness",
    "lifeless": "emptiness",
    "detached": "emptiness",
    "meaningless": "emptiness",

    # disappointment
    "disappointed": "disappointment",
    "disappointment": "disappointment",
    "letdown": "disappointment",
    "unfulfilled": "disappointment",
    "dismayed": "disappointment",
    "disillusioned": "disappointment",
    "unsatisfied": "disappointment",
    "discouraged": "disappointment",
    "regretful": "disappointment",
    "underwhelmed": "disappointment",

    # melancholy
    "melancholy": "melancholy",
    "wistful": "melancholy",
    "pensive": "melancholy",
    "somber": "melancholy",
    "mournful": "melancholy",
    "reflective": "melancholy",
    "brooding": "melancholy",
    "dreamy": "melancholy",
    "nostalgic": "melancholy",

    # emotional exhaustion
    "exhausted": "emotional exhaustion",
    "drained": "emotional exhaustion",
    "depleted": "emotional exhaustion",
    "burnt": "emotional exhaustion",
    "weary": "emotional exhaustion",
    "fatigued": "emotional exhaustion",
    "spent": "emotional exhaustion",
    "overextended": "emotional exhaustion",
    "worn": "emotional exhaustion",
    "tired": "emotional exhaustion",
    "overworked": "emotional exhaustion",

    # ==========================================
    # TENSE EMOTIONS
    # ==========================================

    # anxiety
    "anxious": "anxiety",
    "anxiety": "anxiety",
    "nervous": "anxiety",
    "worried": "anxiety",
    "worry": "anxiety",
    "uneasy": "anxiety",
    "apprehensive": "anxiety",
    "panicked": "anxiety",
    "overthinking": "anxiety",
    "dread": "anxiety",
    "tense": "anxiety",
    "distressed": "anxiety",
    "apprehension": "anxiety",
    "agitated": "anxiety",
    "insecure": "anxiety",

    # fear
    "afraid": "fear",
    "scared": "fear",
    "frightened": "fear",
    "terrified": "fear",
    "fearful": "fear",
    "petrified": "fear",
    "threatened": "fear",
    "intimidated": "fear",
    "unsafe": "fear",
    "horrified": "fear",
    "fright": "fear",
    "terror": "fear",
    "phobic": "fear",

    # frustration
    "frustrated": "frustration",
    "frustrating": "frustration",
    "irritated": "frustration",
    "annoyed": "frustration",
    "aggravated": "frustration",
    "exasperated": "frustration",
    "impatient": "frustration",
    "stuck": "frustration",
    "obstructed": "frustration",
    "hindered": "frustration",
    "irked": "frustration",

    # helplessness
    "helpless": "helplessness",
    "powerless": "helplessness",
    "incapable": "helplessness",
    "trapped": "helplessness",
    "defenseless": "helplessness",
    "overpowered": "helplessness",
    "dependent": "helplessness",
    "ineffectual": "helplessness",
    "overwhelmed": "helplessness",

    # insecurity
    "insecure": "insecurity",
    "uncertain": "insecurity",
    "inadequate": "insecurity",
    "inferior": "insecurity",
    "unworthy": "insecurity",
    "unconfident": "insecurity",
    "unstable": "insecurity",
    "unsure": "insecurity",
    "selfconscious": "insecurity",
    "inferiority": "insecurity",

    # overwhelm
    "overwhelmed": "overwhelm",
    "overloaded": "overwhelm",
    "swamped": "overwhelm",
    "burdened": "overwhelm",
    "overburdened": "overwhelm",
    "consumed": "overwhelm",
    "flooded": "overwhelm",
    "overstimulated": "overwhelm",
    "snowed": "overwhelm",

    # restlessness
    "restless": "restlessness",
    "restlessness": "restlessness",
    "fidgety": "restlessness",
    "agitated": "restlessness",
    "antsy": "restlessness",
    "jittery": "restlessness",
    "fidgeting": "restlessness",
    "uneasiness": "restlessness",
    "unsettled": "restlessness",

    # self-doubt
    "doubt": "self-doubt",
    "doubtful": "self-doubt",
    "hesitant": "self-doubt",
    "incompetent": "self-doubt",
    "questioning": "self-doubt",
    "uncertainly": "self-doubt",
    "inadequacy": "self-doubt",
    "incapable": "self-doubt",
    "secondguessing": "self-doubt",

    # anger
    "angry": "anger",
    "anger": "anger",
    "furious": "anger",
    "enraged": "anger",
    "rage": "anger",
    "livid": "anger",
    "hostile": "anger",
    "resentful": "anger",
    "irate": "anger",
    "outraged": "anger",
    "wrath": "anger",
    "infuriated": "anger",
    "vengeful": "anger",

    # ==========================================
    # WISTFUL EMOTIONS
    # ==========================================

    # nostalgia
    "nostalgia": "nostalgia",
    "nostalgic": "nostalgia",
    "reminiscent": "nostalgia",
    "reminiscing": "nostalgia",
    "memories": "nostalgia",
    "remembering": "nostalgia",
    "past": "nostalgia",
    "childhood": "nostalgia",
    "homesick": "nostalgia",
    "sentimental": "nostalgia",

    # longing
    "longing": "longing",
    "long": "longing",
    "miss": "longing",
    "missing": "longing",
    "yearn": "longing",
    "yearning": "longing",
    "ache": "longing",
    "crave": "longing",
    "craving": "longing",
    "wish": "longing",
    "pining": "longing",

    # yearning
    "yearned": "yearning",
    "yearns": "yearning",
    "desiring": "yearning",
    "desire": "yearning",
    "wanting": "yearning",
    "aching": "yearning",
    "aspiring": "yearning",
    "wistfulness": "yearning",

    # vulnerability
    "vulnerable": "vulnerability",
    "vulnerability": "vulnerability",
    "exposed": "vulnerability",
    "fragile": "vulnerability",
    "defenselessness": "vulnerability",
    "sensitive": "vulnerability",
    "unprotected": "vulnerability",
    "openhearted": "vulnerability",
    "raw": "vulnerability",

    # sensitivity
    "sensitivity": "sensitivity",
    "sensitive": "sensitivity",
    "delicate": "sensitivity",
    "tenderhearted": "sensitivity",
    "emotional": "sensitivity",
    "perceptive": "sensitivity",
    "responsive": "sensitivity",
    "attuned": "sensitivity",

    # ambivalence
    "ambivalent": "ambivalence",
    "ambivalence": "ambivalence",
    "conflicted": "ambivalence",
    "torn": "ambivalence",
    "mixed": "ambivalence",
    "contradictory": "ambivalence",
    "uncertain": "ambivalence",
    "indecisive": "ambivalence",
    "hesitation": "ambivalence",

    # yearning for belonging
    "belonging": "yearning for belonging",
    "belong": "yearning for belonging",
    "accepted": "yearning for belonging",
    "acceptance": "yearning for belonging",
    "included": "yearning for belonging",
    "connection": "yearning for belonging",
    "community": "yearning for belonging",
    "togetherness": "yearning for belonging",
    "fitting": "yearning for belonging",

    # desire for peace
    "peace": "desire for peace",
    "peaceful": "desire for peace",
    "tranquility": "desire for peace",
    "tranquil": "desire for peace",
    "calm": "desire for peace",
    "serenity": "desire for peace",
    "quiet": "desire for peace",
    "stillness": "desire for peace",
    "solace": "desire for peace",

    # ==========================================
    # WARM EMOTIONS
    # ==========================================

    # tenderness
    "tender": "tenderness",
    "tenderness": "tenderness",
    "gentle": "tenderness",
    "soft": "tenderness",
    "delicate": "tenderness",
    "caring": "tenderness",
    "sweet": "tenderness",
    "gentleness": "tenderness",
    "affectionate": "tenderness",

    # empathy
    "empathy": "empathy",
    "empathetic": "empathy",
    "understanding": "empathy",
    "relatable": "empathy",
    "attentive": "empathy",
    "considerate": "empathy",
    "perceptive": "empathy",
    "listening": "empathy",

    # affection
    "affection": "affection",
    "affectionate": "affection",
    "fondness": "affection",
    "fond": "affection",
    "adoration": "affection",
    "adoring": "affection",
    "devoted": "affection",
    "cherish": "affection",
    "cherished": "affection",

    # love
    "love": "love",
    "loved": "love",
    "loving": "love",
    "lover": "love",
    "beloved": "love",
    "romance": "love",
    "romantic": "love",
    "devotion": "love",
    "passion": "love",

    # compassion
    "compassion": "compassion",
    "compassionate": "compassion",
    "kind": "compassion",
    "kindness": "compassion",
    "merciful": "compassion",
    "mercy": "compassion",
    "sympathetic": "compassion",
    "benevolent": "compassion",
    "selfless": "compassion",

    # gratitude
    "grateful": "gratitude",
    "gratitude": "gratitude",
    "thankful": "gratitude",
    "appreciative": "gratitude",
    "appreciation": "gratitude",
    "blessed": "gratitude",
    "indebted": "gratitude",
    "thankfulness": "gratitude",

    # admiration
    "admire": "admiration",
    "admiration": "admiration",
    "admiring": "admiration",
    "respect": "admiration",
    "respectful": "admiration",
    "impressed": "admiration",
    "inspired": "admiration",
    "awe": "admiration",
    "reverence": "admiration",

    # wonder
    "wonder": "wonder",
    "wonderful": "wonder",
    "amazed": "wonder",
    "amazing": "wonder",
    "astonished": "wonder",
    "marvel": "wonder",
    "curious": "wonder",
    "curiosity": "wonder",
    "fascinated": "wonder",
    "aweinspiring": "wonder",

    # ==========================================
    # BRIGHT EMOTIONS
    # ==========================================

    # joy
    "happy": "joy",
    "joy": "joy",
    "joyful": "joy",
    "glad": "joy",
    "delighted": "joy",
    "cheerful": "joy",
    "elated": "joy",
    "ecstatic": "joy",
    "blissful": "joy",
    "content": "joy",
    "merry": "joy",
    "jubilant": "joy",
    "gleeful": "joy",

    # hope
    "hope": "hope",
    "hopeful": "hope",
    "optimistic": "hope",
    "optimism": "hope",
    "promising": "hope",
    "possibility": "hope",
    "faith": "hope",
    "believe": "hope",
    "believing": "hope",
    "reassured": "hope",

    # ambition
    "ambitious": "ambition",
    "ambition": "ambition",
    "aspiration": "ambition",
    "aspirational": "ambition",
    "driven": "ambition",
    "goal": "ambition",
    "goals": "ambition",
    "striving": "ambition",
    "achievement": "ambition",
    "success": "ambition",

    # determination
    "determined": "determination",
    "determination": "determination",
    "persistent": "determination",
    "perseverance": "determination",
    "persevere": "determination",
    "resolute": "determination",
    "committed": "determination",
    "steadfast": "determination",
    "disciplined": "determination",
    "unwavering": "determination",

    # excitement
    "excited": "excitement",
    "exciting": "excitement",
    "thrilled": "excitement",
    "enthusiastic": "excitement",
    "enthusiasm": "excitement",
    "eager": "excitement",
    "exhilarated": "excitement",
    "pumped": "excitement",
    "energetic": "excitement",

    # pride
    "proud": "pride",
    "pride": "pride",
    "accomplished": "pride",
    "confident": "pride",
    "triumphant": "pride",
    "achievement": "pride",
    "satisfied": "pride",
    "dignified": "pride",
    "honored": "pride",

    # anticipation
    "anticipation": "anticipation",
    "anticipate": "anticipation",
    "expecting": "anticipation",
    "awaiting": "anticipation",
    "upcoming": "anticipation",
    "eagerly": "anticipation",
    "prospect": "anticipation",
    "looking": "anticipation",

    # resilience
    "resilient": "resilience",
    "resilience": "resilience",
    "recover": "resilience",
    "recovery": "resilience",
    "persevering": "resilience",
    "endure": "resilience",
    "endurance": "resilience",
    "survive": "resilience",
    "survivor": "resilience",
    "overcome": "resilience",
    "strength": "resilience",
    "strong": "resilience",
    "bouncing": "resilience",
}

class KeywordModel:
    def predict(self, sentences):
        results = []
        
        for sentence in sentences:
            words = re.findall(r"[a-z]+", sentence.lower())
            
            scores = {
                KEYWORDS[word]: 1.0
                for word in words
                if word in KEYWORDS
            }
            results.append(scores)
        return results    

class GoEmotionsModel:
    def __init__(self):
        from transformers import pipeline
        self.classifier = pipeline(
            "text-classification",
            model="SamLowe/roberta-base-go_emotions",
            top_k=None,
            function_to_apply="sigmoid",
        )

    def predict(self, sentences):
        if not sentences:
            return []
        outputs = self.classifier(sentences, truncation=True)
        return [{d["label"]: d["score"] for d in one} for one in outputs]
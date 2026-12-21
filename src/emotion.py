"""Fine grained emotion recognition for Roman Urdu, with empathetic replies.

Roman Urdu is a low resource language variety: people write Urdu in Latin
script with flexible spelling, so models trained on English or Urdu script
miss it. This lexicon based baseline normalises common spelling variants,
scores eight emotions, handles simple negation, and returns a culturally
sensitive empathetic response template.

IMPORTANT: this is a research and teaching prototype for supportive
conversation. It is NOT a medical or mental health diagnostic tool and
must never replace professional help. If someone may be in crisis, direct
them to local emergency services and qualified professionals.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

# emotion -> Roman Urdu cue words (common spelling variants included)
LEXICON: dict[str, set[str]] = {
    "joy": {"khush", "khushi", "maza", "mazay", "shukar", "alhamdulillah",
            "behtareen", "zabardast", "kamyaab", "kamyab", "mubarak"},
    "sadness": {"udaas", "udas", "dukh", "rona", "roona", "ansoo", "aansoo",
                "dil", "toot", "akela", "akeli", "tanha", "mayoos"},
    "anxiety": {"pareshan", "pareshaan", "fikar", "tension", "ghabrahat",
                "bechain", "neend", "stress", "dar", "darr", "khoof"},
    "anger": {"gussa", "ghussa", "naraz", "naaraaz", "chir", "tang",
              "bakwaas", "bakwas", "zalim", "nafrat"},
    "fear": {"dar", "darr", "khoof", "khatra", "darawna", "sahma", "sehma"},
    "love": {"mohabbat", "pyar", "pyaar", "muhabbat", "dilbar", "jaan",
             "pasand", "acha", "achha"},
    "gratitude": {"shukriya", "shukar", "meherbani", "mehrbani", "jazakallah",
                  "nawazish", "ehsaan", "ehsan"},
    "hope": {"umeed", "ummed", "inshallah", "inshaallah", "behtar",
             "hosla", "hausla", "sabr", "dua", "duaa"},
}

NEGATIONS = {"nahi", "nahin", "na", "mat", "kabhi"}
INTENSIFIERS = {"bohat", "boht", "bahut", "zyada", "ziada", "intehai", "had"}

RESPONSES = {
    "joy": "Ye sun kar bohat khushi hui. Allah aap ki khushiyan hamesha qaim rakhe. Kya aap batana chahenge ke sab se achi baat kya hui?",
    "sadness": "Mujhe afsos hai ke aap udaas mehsoos kar rahe hain. Aap akelay nahi hain, main sun raha hoon. Kya aap batana chahenge ke dil par kya bojh hai?",
    "anxiety": "Pareshani mein saans lena bhi mushkil lagta hai, ye bilkul samajh sakta hoon. Thora sa ruk kar gehri saans lein. Sab se zyada fikar kis baat ki hai?",
    "anger": "Aap ka gussa samajhna mushkil nahi, jab baat dil ko lage to aisa hota hai. Main sun raha hoon, aaram se batayein kya hua.",
    "fear": "Dar lagna insani baat hai, is mein koi sharam nahi. Aap is waqt mehfooz hain? Batayein kis cheez se dar lag raha hai.",
    "love": "Mohabbat bhari baatein sun kar dil khush ho jata hai. Allah aap ke rishton mein barkat de.",
    "gratitude": "Aap ke shukriye ka bohat shukriya. Allah aap ko is ka behtareen ajar de.",
    "hope": "Umeed hi sab se bari taqat hai. Inshallah halaat behtar honge, sabr aur hosla rakhein.",
    "neutral": "Main sun raha hoon. Aap jo bhi mehsoos kar rahe hain, aaram se share karein.",
}

# Words that always need a careful, human directed response.
CRISIS_CUES = {"khudkushi", "suicide", "marna", "mar", "jaan", "khatam"}
CRISIS_RESPONSE = ("Aap ki baat sun kar mujhe bohat fikar hui. Please abhi kisi "
                   "qareebi dost, ghar walay, ya ustaad se baat karein, aur agar "
                   "fori khatra hai to apni local emergency service ko call karein. "
                   "Aap ki zindagi bohat qeemti hai, madad lena kamzori nahi hai.")


def normalise(text: str) -> list[str]:
    """Lowercase tokens with repeated letters collapsed (bohaaat -> bohat
    style variation is common in Roman Urdu)."""
    tokens = re.findall(r"[a-z]+", text.lower())
    return [re.sub(r"(.)\1{2,}", r"\1", token) for token in tokens]


@dataclass
class EmotionResult:
    emotion: str
    scores: dict[str, float]
    confidence: float
    response: str
    crisis_flag: bool = False

    def summary(self) -> str:
        ranked = sorted(self.scores.items(), key=lambda kv: -kv[1])
        detail = ", ".join(f"{k}={v:.1f}" for k, v in ranked if v > 0) or "no cues"
        return (f"Emotion: {self.emotion} (confidence {self.confidence:.2f})\n"
                f"Scores: {detail}\nResponse: {self.response}")


def classify(text: str) -> EmotionResult:
    tokens = normalise(text)
    crisis = "khudkushi" in tokens or "suicide" in tokens
    scores = {emotion: 0.0 for emotion in LEXICON}
    for index, token in enumerate(tokens):
        weight = 1.0
        if index > 0 and tokens[index - 1] in INTENSIFIERS:
            weight = 1.5
        negated = index > 0 and tokens[index - 1] in NEGATIONS
        for emotion, cues in LEXICON.items():
            if token in cues:
                scores[emotion] += -weight if negated else weight
    best = max(scores, key=lambda e: scores[e])
    total = sum(v for v in scores.values() if v > 0)
    if total == 0 or scores[best] <= 0:
        emotion, confidence = "neutral", 0.0
    else:
        emotion = best
        confidence = scores[best] / total
    response = CRISIS_RESPONSE if crisis else RESPONSES[emotion]
    return EmotionResult(emotion, scores, confidence, response, crisis)

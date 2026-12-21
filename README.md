# Roman Urdu Emotion Classifier

Fine grained emotion recognition for Roman Urdu, the low resource language variety millions of Pakistanis write every day, with culturally sensitive empathetic response templates. A lexicon based baseline that normalises spelling variants, handles simple negation and intensifiers, and recognises eight emotions: joy, sadness, anxiety, anger, fear, love, gratitude, and hope.

> **Important:** this is a research and teaching prototype for supportive conversation. It is **not** a medical or mental health diagnostic tool and must never replace professional help. Crisis cues trigger a response directing the person to trusted people and local emergency services.

## How it works

```mermaid
flowchart LR
    M[Roman Urdu message] --> N[Normalisation: spelling variants]
    N --> L[Emotion lexicon scoring]
    L --> NG[Negation and intensifier handling]
    NG --> E[Dominant emotion with confidence]
    E --> R[Empathetic response template]
    M --> C{Crisis cue?}
    C -->|Yes| S[Safe completion: human and emergency support]
```

## Features

- Eight fine grained emotions with Roman Urdu cue lexicons and spelling variants
- Normalisation of repeated letter emphasis, common in informal Roman Urdu
- Negation handling ("nahi khush") and intensifiers ("bohat pareshan")
- Confidence score from the share of total emotion evidence
- Culturally sensitive empathetic responses in Roman Urdu
- Crisis cue detection with a safe, human directed response
- Zero external dependencies, Python 3.10 or newer

## Quick start

```bash
python examples/demo.py
python -m unittest discover tests
```

## Example

```python
from emotion import classify

result = classify("Kal interview hai, bohat pareshan hoon, neend bhi nahi aa rahi")
print(result.emotion)     # anxiety
print(result.response)    # empathetic Roman Urdu reply
```

## Project structure

```
src/emotion.py        lexicons, normalisation, classifier, responses
examples/demo.py      sample messages across emotions
tests/test_emotion.py unit tests
docs/design.md        design notes, ethics, and limitations
```

## Author

Faryal Anum, Software Engineer.

## License

MIT, see [LICENSE](LICENSE).

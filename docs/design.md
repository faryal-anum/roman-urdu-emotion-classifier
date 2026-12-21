# Design notes

## Why Roman Urdu

Roman Urdu has no standard spelling, mixes English words freely, and is written by millions of people who rarely type Urdu script. Models trained on English or Urdu script data perform poorly on it, yet it is exactly the language in which many people express feelings online. A transparent lexicon baseline is an honest starting point for this low resource setting.

## Design choices

- **Lexicon before machine learning.** With little labelled Roman Urdu emotion data, a curated lexicon is inspectable, correctable by native speakers, and a fair baseline for future models to beat.
- **Normalisation for real typing habits.** Repeated letters for emphasis (bohaaat), spelling variants (udaas/udas, pareshan/pareshaan), and mixed English are handled explicitly.
- **Negation and intensifiers.** "Nahi khush" must not score as joy, and "bohat pareshan" should outweigh a passing mention.
- **Responses, not just labels.** The output is an empathetic Roman Urdu reply, because the application is supportive conversation.
- **Safety first.** Crisis cues bypass normal responses and direct the person to trusted humans and emergency services.

## Ethics and limitations

- This prototype must not be presented as therapy, diagnosis, or risk assessment.
- Lexicon coverage is limited and culturally situated; sarcasm and context are missed.
- Emotion labels simplify feelings that are often mixed.

## Future work

- A consented, annotated Roman Urdu emotion dataset
- Comparison against multilingual transformer baselines
- Mixed emotion output instead of a single dominant label

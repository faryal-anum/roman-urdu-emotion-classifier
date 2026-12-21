import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from emotion import classify, normalise

class TestEmotion(unittest.TestCase):
    def test_joy_detected(self):
        self.assertEqual(classify("bohat khush hoon aaj").emotion, "joy")

    def test_sadness_detected(self):
        self.assertEqual(classify("dil udaas hai, rona aa raha hai").emotion, "sadness")

    def test_anxiety_detected(self):
        self.assertEqual(classify("bohat pareshan hoon, tension hai").emotion, "anxiety")

    def test_gratitude_detected(self):
        self.assertEqual(classify("aap ka shukriya").emotion, "gratitude")

    def test_neutral_when_no_cues(self):
        result = classify("kal university jana hai")
        self.assertEqual(result.emotion, "neutral")
        self.assertEqual(result.confidence, 0.0)

    def test_negation_reduces_score(self):
        positive = classify("khush hoon")
        negated = classify("nahi khush hoon")
        self.assertLess(negated.scores["joy"], positive.scores["joy"])

    def test_spelling_variants_normalised(self):
        self.assertIn("bohat", normalise("bohaaat khush"))
        self.assertEqual(classify("bohaaat khush hoon").emotion, "joy")

    def test_crisis_cue_flagged_with_safe_response(self):
        result = classify("khudkushi ka khayal aa raha hai")
        self.assertTrue(result.crisis_flag)
        self.assertIn("emergency", result.response)

if __name__ == "__main__":
    unittest.main()

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from emotion import classify

messages = [
    "Alhamdulillah aaj bohat khush hoon, exam mein kamyaab ho gaya",
    "Dil bohat udaas hai, akela mehsoos kar raha hoon",
    "Kal interview hai, bohat pareshan hoon, neend bhi nahi aa rahi",
    "Us ki baat par bohat gussa aa raha hai",
    "Aap ka bohat shukriya, aap ne bohat madad ki",
    "Inshallah sab behtar ho jayega, umeed hai",
]
for message in messages:
    result = classify(message)
    print(f"Message: {message}")
    print(result.summary())
    print()


import csv
from collections import Counter

FILE = "data.csv"

def analyze_data():
    words = []

    with open(FILE, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)

        for row in reader:
            for cell in row:
                words.extend(cell.lower().split())

    counter = Counter(words)

    print("Top 10 words:")
    for word, count in counter.most_common(10):
        print(word, count)

if __name__ == "__main__":
    analyze_data()

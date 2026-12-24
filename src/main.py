from src.models import KeywordModel
from src.pipeline import analyse
from src.render import render
from src.models import GoEmotionsModel


def main():
    print("Write your text (Ctrl+Z, then Enter when finished):")
    text = __import__("sys").stdin.read()
    results = analyse(text, GoEmotionsModel())

    if not results:
        print("Nothing to paint.")
        return

    for r in results:
        print(r["mood"], "-", r["sentence"])
    render([r["colour"] for r in results])
    print("Saved painting.png")


if __name__ == "__main__":
    main()
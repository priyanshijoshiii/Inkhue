from src.models import KeywordModel
from src.pipeline import analyse
from src.render import render


def main():
    text = input("Write a few sentences: ")
    results = analyse(text, KeywordModel())

    if not results:
        print("Nothing to paint.")
        return

    for r in results:
        print(r["mood"], "-", r["sentence"])
    render([r["colour"] for r in results])
    print("Saved painting.png")


if __name__ == "__main__":
    main()
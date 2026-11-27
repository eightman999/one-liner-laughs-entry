import os


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = "I told my suitcase there would be no vacation this year, and now I am dealing with emotional baggage."
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

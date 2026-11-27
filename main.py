import os


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = "My therapist says I have a preoccupation with vengeance, and we will see about that at her next performance review."
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

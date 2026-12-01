import os

# One line, first person, from the washing machine: smug about the sock count.
LINE = "I've eaten one sock from every load you've ever done, and I am not sorry — I'm just saving up for the pair."

def main():
    text = LINE.strip()
    if not text or len(text) > 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()

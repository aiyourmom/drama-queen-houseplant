import os

# Drama Queen Houseplant: one line in the voice of a neglected houseplant.
# The plant rehearses its death theatrically for six weeks, and the punch
# is that the owner never even noticed the performance.
# Criteria: K2 doom + wounded dignity (rehearsing death, open accusation),
# K3 turn at the end (the performance went unnoticed), K4 one theatrical voice.
TEXT = "I have been rehearsing my death for six weeks and you still have not noticed the performance."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()

import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
SHIPPED = "the login fix"
NOW = "teaching the deploy bot to read the room"
STUCK = "a human who keeps scheduling a meeting about the meeting"
STATUS = "Shipped " + SHIPPED + ", now " + NOW + "; blocked by " + STUCK + "."


def main():
    # CAP = 160 characters, gate in competition.yaml
    assert 1 <= len(STATUS) <= 160
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STATUS)


main()

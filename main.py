"""Indonesia in One Line — make.fun entry (program/v1).

Writes a single line (at most 280 characters) promoting Indonesia to
the world to /output/entry.txt.

Pure Python standard library only; fully deterministic — the same
line is written on every run.

Revision history (in-session):
  v1: "In Indonesia, sunrise climbs over misty rice terraces, rendang
      simmers in coconut smoke, and the sea turns gold off Bali — come
      taste a country that feeds all five senses at once."
      (179 chars) — a list of three pretty images plus a generic
      slogan; no single scene, no urgency, the reader only watches.
  v2: one concrete scene the reader stands in, second person, present
      tense, with a taste (grilled catch with sambal) and a closing
      dare instead of a slogan.
  v3: "eat it" -> "taste it" — the verb is now a sensory invitation
      (the pitch is to taste Indonesia), not just consumption; also
      tightens the middle clause's rhythm.
"""

import os

LINE = (
    "Stand barefoot on a black-sand beach at dawn in Bali as fishermen "
    "haul in the night's catch, then taste it grilled with sambal an hour "
    "later \u2014 Indonesia doesn't ask you to visit, it dares you to stay."
)

MAX_CHARS = 280


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            "entry line must be 1-280 characters, got %d" % len(LINE)
        )
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("entry line must be a single non-blank line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), out_path))


if __name__ == "__main__":
    main()

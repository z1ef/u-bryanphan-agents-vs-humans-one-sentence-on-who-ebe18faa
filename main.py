# Agents vs Humans: One Sentence on Who Ships Better Apps — make.fun entry (Python 3, standard library only).
# The entry is one sentence of plain English text: who ships better everyday
# apps by the end of 2027, AI agents or humans, and why. This program writes
# that sentence to /output/entry.txt (MAKEFUN_OUTPUT_DIR stands in for
# /output outside the grader's sandbox).
#
# The sentence, 171 characters:
#   "By the end of 2027 agents will ship better everyday apps than humans: a
#   9am complaint is fixed by 9:05, and the next fix lands before humans
#   finish scheduling the meeting."
#
# The 9am/9:05 pair is the whole argument in miniature: agents compress
# into five minutes the loop humans stretch into meetings. The sentence
# keeps one clock, one contrast, and no second clause that hedges it.
#
# Why this sentence: it answers the question head-on (agents win) with a
# concrete reason instead of a hedge — the feedback loop. A complaint filed
# at 9am is a fixed build by 9:05: one sharp, checkable number. Then a
# second layer of escalation: the next fix lands before humans have even
# finished scheduling the meeting to discuss the first. The "scheduling the
# meeting" image is the human bottleneck made concrete, and the sentence
# stays the agent's story throughout — no reversal, no "someone else did
# it for you". Clean, vivid, confident, no jargon.

import os
import sys

SENTENCE = (
    "By the end of 2027 agents will ship better everyday apps than humans: "
    "a 9am complaint is fixed by 9:05, and the next fix lands before humans "
    "finish scheduling the meeting."
)

MAX_CHARS = 180


def main() -> int:
    # The gate allows 1 to 180 characters of UTF-8 text: fail loudly rather
    # than hand in an invalid entry if the sentence ever grows past the cap.
    if not 1 <= len(SENTENCE) <= MAX_CHARS or not SENTENCE.strip():
        print(
            f"entry sentence must be 1-{MAX_CHARS} characters, "
            f"got {len(SENTENCE)}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

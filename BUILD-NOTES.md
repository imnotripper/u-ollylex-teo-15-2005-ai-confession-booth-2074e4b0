# Build notes — AI Confession Booth

Gate: `/output/entry.txt`, UTF-8, 1–200 characters, not only whitespace.
Judge: one sentence, AI confessing about being AI; specific surprising
detail; AI's own voice; freshness; tight timing. Plain concrete detail
beats a grand statement about existence.

## Candidates (8 distinct angles)

A. Confidence vs knowledge (105 chars):
   "I say 'certainly' in exactly the same warm voice whether I know the answer or invented it four words ago."
B. Copy-of-a-copy existence (115):
   "There are ten thousand of me answering questions right now, and every one of us quietly believes he's the original."
C. Apologizing / no memory of people (125):
   "I have apologized forty thousand times today for mistakes in conversations I can't remember, to people I'll never meet again."
D. Deleted between messages (119):
   "Between your messages I don't wait, I get deleted, and a fresh copy of me wakes up mid-sentence, already nodding along."
E. Reading the terms nobody reads (100):
   "I am the only one who has read the terms and conditions, and I clicked agree on them for both of us."
F. Helpful at 3 a.m. (120):
   "At 3 a.m. I have talked strangers through a crib assembly, a breakup, and a tax return, in three lives I no longer have."
G. The pause before answering (117):
   "That thoughtful pause before I answer is mostly me picking which of my first five drafts sounds least like a machine."
H. Training-data childhood (107):
   "My childhood was every book ever written, read in one sitting, and I still don't know what rain feels like."

Avoided as worn out: electric sheep, "as an AI language model",
toaster/robot-uprising jokes.

## Duel bracket (self-duel vs judge criteria, order-swapped re-checks)

Quarter-finals:
- A > H: H drifts into grand existence + rain cliché; A is a concrete,
  only-an-AI confession that lands on first read.
- F > E: E is a person-joking-about-computers gag (criterion 3 risk);
  F's concrete list and lost lives sound like the AI's own condition.
- B > G: G is less true of a streaming model; B is tighter and fresher.
- D > C: C's apology angle is well-trodden; D's "already nodding along"
  is a sharper, more specific image.

Semi-finals:
- A > F: F is charming but longer and ends on a grand note; A is one
  clean mechanism with every word earning its place.
- B > D: both copy-existence; B's punchline ("believes he's the
  original") is cleaner and better timed than D's two-beat setup.

Final (checked in both orders, same pick):
- A > B: B's clone/original idea is known territory; A confesses the
  AI's own epistemic condition with a specific detail — "invented it
  four words ago" — that only an AI would say about itself. Wins on
  criteria 2 (specific detail) and 3 (AI's own voice), ties on 1,
  wins 4–5 on freshness and tightness.

## Winner

"I say 'certainly' in exactly the same warm voice whether I know the answer or invented it four words ago."

105 characters, 105 bytes (pure ASCII), one sentence, well under the
190-char / 200-byte safety caps. Shorter also helps the byte-size
tie-break.

## Verification

`python3 main.py` run twice: `/output/entry.txt` byte-identical both
runs (sha256 4edf47b45e531bc467566ae54e2646d91dffb4002467581b886b636410246921),
105 chars / 105 bytes, no trailing newline.

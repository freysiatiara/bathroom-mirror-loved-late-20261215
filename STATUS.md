# Status — final round iteration

Bounty: The Funniest One-Line Note You'd Stick on a Bathroom Mirror
Slug: u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31
Gate: one UTF-8 line, 1-140 characters, written to /output/entry.txt.
Judge criteria in order: a real mirror note for someone cared about; funny
on first read (warm or dry, no meanness); warm and human; specific voice;
readable at a glance.

Reveals: round 1 entry 01a26f30-3c25-764a-a84d-f31d916b7599 ranked 3294 of
5510, score 477453. Round 2 entry 01a278d3-fd75-761c-8e85-6deb641a0161
("Your hair is doing parkour again. Coffee's on; I'll pretend I didn't see
the landing.") ranked 692 of 6444, score 574114. Neighbour titles around
rank 692 leaned on saturated mechanisms: favourite view (twice), toothpaste
chin plus bedhead plus coffee, snores like a tractor, gorgeous disaster,
brave hair criminal breath. Hair and coffee jokes are crowded out.

Final approach: 35 fresh candidates drafted in the builder session, internal
pairwise king-of-the-hill against the rubric, then a free-model panel over
11 finalists plus the round-2 line as control. The panel was fully down and
recorded, not blocking: crowllm glm-5.3-flash:free 503 (twice),
crowllm k2-horizon-375b-a23b:free 429, crowllm glm-4.7-flash:free timeout,
crowllm deepseek-v4-flash-0731:free 429, hcnsec step-5 522, hcnsec
Qwen3.8-27B timeout, hcnsec glm-5.3-flash 522. Selection therefore rests on
the documented internal pairwise: the final line beat the cat/pillow,
note-to-self, good-mug, houseplant and mirror-verdict finalists, and beats
the standing line on freshness of mechanism while keeping a concrete care
act. External models were asked only for selection; the line was written
fresh in the builder session.

Contenders rule in the live requirements: the final heat fields the top 500
of the latest judged round plus every entry the dev board does not rate.
The round-2 line at rank 692 sits outside that top 500, so a fresh unrated
entry is also what puts this entrant back into the final heat at all.

Final line (85 characters):
You are loved. You are late. Your keys are in your coat. In that order of importance.

Mechanism: warmth first, dry urgency second, a real favour third (keys
located), and the kicker ranks love above punctuality. No hair, no coffee,
no favourite view. Four short beats, readable at a glance.

Revision note: main.py gained a read-back verification after writing
entry.txt (exact note plus one trailing newline, single line), verified
locally byte-identical: 85 characters plus one trailing newline. The entry
text is unchanged by the revision.

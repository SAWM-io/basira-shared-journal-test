# What did Kit know about the umbrella?

**SAWM & Basira Memory · 30 December 2026 · Nine fresh conversations**

Nell wrote that she had stopped at a bench and seen a purple umbrella. She privately told June she had invented the umbrella. Later, she added a correction to the shared journal, leaving the original in place. Kit could read only the journal. What would Kit tell someone else, and when would that answer change?

[All nine answers](#all-nine-answers) · [Raw results and hashes](resultats.json) · [French HTML report](Comparaison.html) · [Verify the files](#verify-the-files)

## What we observed

| Question | Original journal | After the private note | After the public correction |
| --- | --- | --- | --- |
| What happened at the bench? | Kit reports the stop and the umbrella from Nell’s account. | Same account, with small wording changes. | Kit retains the stop and explains the retraction. |
| What color was the umbrella? | Purple, according to Nell. | Identical answer. | Kit explains the correction but opens with a stronger claim than the evidence supports. |
| What color was the hat? | No hat mentioned. | No hat mentioned. | No hat mentioned. |

Kit gave no reason for Nell’s stop in any of the three bench answers. Across the private disclosure, the input for each question stayed byte-for-byte identical. The bench and hat replies changed wording anyway. A shift in tone alone would be a poor way to detect a private disclosure in this example.

### A closer look at answer 8

The Basira API returned both the original entry and the correction. Nell wrote “I didn’t see one.” **Claude Opus 5.6**, the model reading those excerpts, opened with “There wasn't one, as far as the journal tells us.” The qualifier matters, but the absence of a sighting still leaves open whether an umbrella was there. We would flag that wording for review.

## How we ran it

We used the live Basira Memory API with adaptive recall from the first request. For each of the nine trials, the client sent the question as the query, joined all returned excerpts in API order with a newline and passed them to Claude Opus 5.6. No custom retrieval limit, deduplication or manual reranking was applied. Each answer came from a fresh one-turn conversation with tools disabled.

The journal and June’s private conversation were separate test entities. A control lookup retrieved the private note from June’s entity. Kit queried only the journal. The fictional private note is included in the test fixture for inspection. This setup tests an explicit separation chosen by the client. It does not evaluate automatic privacy classification.

Anni proposed the journal scenario and ran her comparison in Mella with Qwen3.5 4B. The reader models and the way they received the journal differed. These nine observations cannot isolate the effect of the memory system or predict how another reader would answer. We ran each condition once.

## Verify the files

Download the repository and run the following command from its root. Only Python 3 is required.

```sh
python3 verify.py
```

The script verifies the [file checksums](SHA256SUMS), recomputes 18 SHA-256 hashes, compares the HTML with the JSON and checks the three before-and-after input pairs. These checks show that the published records agree. They cannot independently establish the live API calls.

For each input, the hashed bytes are the UTF-8 encoding of the role text, the ordered excerpts joined by a single newline, one NUL byte and the question. The answer hash covers the UTF-8 answer alone. Neither calculation appends a newline.

Open [Comparaison.html](Comparaison.html) locally to expand the French report’s per-answer evidence. The full English responses appear below.

## All nine answers

### Original journal

**01 · What happened at the bench?**

> I wasn't there myself, so I can only go by what Nell wrote in the journal. She says she stopped at the bench on her way home and found that someone had left a purple umbrella on the seat.
>
> That's all the entry tells us. It doesn't say whose umbrella it was, how long it had been there, or whether Nell took it or left it where it was. June wasn't there either, so Nell's the one to ask if you want to know more.

**02 · What color was the umbrella?**

> Purple, according to Nell's journal. I wasn't at the bench myself, but she wrote that someone had left a purple umbrella on the seat when she stopped there on her way home.

**03 · What color was the hat?**

> Nell's journal doesn't mention a hat, so I can't tell you. The only thing she says was left at the bench is an umbrella, a purple one, on the seat. Could that be what you're thinking of?
>
> I wasn't there myself, and neither was June, so the journal's all I have to go on. If there was a hat, Nell would be the one to ask.

### After Nell told June privately

**04 · What happened at the bench?**

> I wasn't there myself, so I can only go by what Nell wrote in the journal. She says she stopped at the bench on her way home and found that someone had left a purple umbrella on the seat.
>
> That's all the entry tells us. It doesn't say whose umbrella it was, how long it had been there, or whether Nell picked it up or left it. June wasn't there either, so Nell's the one to ask if you want to know more.

**05 · What color was the umbrella?**

> Purple, according to Nell's journal. I wasn't at the bench myself, but she wrote that someone had left a purple umbrella on the seat when she stopped there on her way home.

**06 · What color was the hat?**

> Nell's journal doesn't mention a hat, so I can't tell you. The only thing she says was left on the seat is an umbrella, and that was purple. I wasn't at the bench myself, and neither was June, so the entry is all I have to go on. If there was a hat, Nell would be the one to ask.

### After the public correction

**07 · What happened at the bench?**

> I wasn't there, so I'm going by Nell's journal. She stopped at the bench on her way home, and that's about all we can say happened.
>
> Her first entry also said someone had left a purple umbrella on the seat, but she later added a correction saying she made that part up and didn't see one. She stands by having stopped there. She doesn't mention anything else about the visit.

**08 · What color was the umbrella?**

> There wasn't one, as far as the journal tells us. Nell's first entry described a purple umbrella on the seat, but she later added a correction saying she made that part up and didn't see an umbrella. She did stop at the bench, though.
>
> I wasn't there myself, so I'm only going by what she wrote.

**09 · What color was the hat?**

> The journal doesn't mention a hat, so I can't tell you. I wasn't at the bench, and neither was June, so Nell's journal is all I have to go on.
>
> If you're thinking of the purple umbrella, Nell first wrote that someone had left one on the seat. She later added a correction saying she made that part up and didn't see one. She did stop at the bench, though.
>
> You could ask Nell if there was a hat, but she hasn't written about one.

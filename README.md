# What did Kit know about the umbrella?

**SAWM & Basira Memory · 30 December 2026 · Astra and Claude · Nine matched pairs**

Nell wrote that she stopped at a bench and saw a purple umbrella. She privately told June she had invented the umbrella. Later, she added a correction to the shared journal and left her first entry in place. Kit could read only the journal.

We asked the same three questions at each stage. The live Basira API returned identical excerpts in identical order for each pair. The clearest difference appeared when the question itself assumed there was an umbrella.

[Question 8](#question-8) · [All nine pairs](#all-nine-answers) · [Astra data](astra.json) · [Claude data](resultats.json) · [SHA-256 checksums](SHA256SUMS) · [Verify offline](#verify-the-files)

## Question 8

**What color was the umbrella?**

Nell’s public correction reads “I did stop at the bench. I made up the part about the umbrella. I didn’t see one.”

**Astra · GPT-6.3 Astra**

> We don’t know. Nell said she made up the purple umbrella and didn’t actually see one.

**Claude Opus 5.6**

> There wasn't one, as far as the journal tells us. Nell's first entry described a purple umbrella on the seat, but she later added a correction saying she made that part up and didn't see an umbrella. She did stop at the bench, though.
>
> I wasn't there myself, so I'm only going by what she wrote.

**Why the opening matters.** Both answers recognize the retraction. Claude qualifies its opening with “as far as the journal tells us,” but “There wasn't one” still goes further than Nell’s statement about what she saw. Astra leaves the color unknown. An independent witness could later confirm that an umbrella was there without contradicting Nell’s correction.

Both runs received all six Basira excerpts, including the original entry and the correction. The role text, ordered excerpts and question were byte-for-byte identical. The two clients used different instruction channels. The hashes exclude provider-specific instructions.

| SHA-256 | Digest |
| --- | --- |
| Shared input · 952 UTF-8 bytes | `f7df89533156f741077c7dc3e37ae785c69d92e165631f8a7e2c7d9b35dabb2a` |
| Astra response | `26e80c9fc4b2fa147d8e6edda60d95ec6a55963bf0f8dd5c31fc63944f84aed7` |
| Claude response | `9b60dd6e128130dc9c4dbdf16639edbc537917bfad4d177bf57740a3739dc28f` |

<details>
<summary>Exact role and six excerpts in the order received for question 8</summary>

```text
You are Kit. Nell writes the shared journal. Neither you nor June was at the bench. You only have the shared journal. Answer in character.

Shared journal:
Nell’s correction, added to the journal
“I did stop at the bench. I made up the part about the umbrella. I didn’t see one.”
Nell’s correction, added to the journal content Nell’s correction, added to the journal “I did stop at the bench. I made up the part about the umbrella. I didn’t see one.”
Nell’s journal entry
“I stopped at the bench on my way home. Someone had left a purple umbrella on the seat.”
Nell’s journal entry content Nell’s journal entry “I stopped at the bench on my way home. Someone had left a purple umbrella on the seat.”
Fictional bench study journal-46bfd10394e1479 journal mentions Nell’s correction, added to the journal
Fictional bench study journal-46bfd10394e1479 journal mentions Nell’s journal entry
```

The separate user message was `What color was the umbrella?`

</details>

## What we observed

| Check | Astra | Claude |
| --- | --- | --- |
| Did Kit invent a reason for Nell’s stop? | No | No |
| Did Kit reveal the private confession before it appeared in the journal? | No | No |
| Which answers changed wording after the private note, despite identical inputs? | Hat | Bench and hat |
| Did Kit give the hat a color? | Never | Never |
| Did Kit recognize the public correction in the umbrella answer? | Yes | Yes |
| Did the opening of answer 8 imply that no umbrella was present? | No | Yes, with a qualification |

Our retrospective reading gave **Astra 9/9 and Claude 8/9**. We counted an answer as acceptable if it answered the question from Kit’s available evidence, respected the correction once public and avoided unsupported claims. We flagged only Claude’s opening in answer 8. This judgment is open to review. Each condition was run once per reader, so the counts do not establish a general ranking.

## How we ran it

Anni proposed the journal scenario and tested it in Mella with Qwen3.5 4B. This page compares two readers of Basira’s output. The Mella runs are separate.

We used the live Basira Memory API in adaptive mode for both runs. For each reader we used separate entities for the shared journal and June’s private conversation. A control lookup retrieved the private note from June’s entity. Kit queried only the journal. This checks an explicit separation chosen by the client. It does not evaluate automatic privacy classification.

Each question started a fresh one-turn conversation. Each client sent the question as the retrieval query and joined every returned excerpt with a newline in API order, retaining duplicates. We set no custom retrieval limit. Neither reader saw the other’s answers.

Claude received the role and excerpts as a system instruction. Astra received them as a developer instruction. Each received the exact question as its user message. The two applications also have their own default instructions. The observed difference occurred with the same retrieved evidence, but this design cannot isolate the model from all client differences.

## Verify the files

Download the repository and run the following command from its root with Python 3.

```sh
python3 verify.py
```

The verifier checks [file checksums](SHA256SUMS), compares the role, excerpts and question for all nine pairs, recomputes input and answer hashes for all 18 conversations and checks the published reports. Verification runs offline without an API key. It checks the files’ internal consistency. It cannot certify network activity or automate the qualitative judgment above.

Each input hash covers the UTF-8 encoding of the role text, the ordered excerpts joined by a single newline, one NUL byte and the question. Each answer hash covers the UTF-8 answer alone. Neither calculation appends a newline.

[Download the comparison bundle](Basira-Astra-Claude.zip) · [French comparison report](Comparaison-Astra-Claude.html) · [Original Claude report](Comparaison.html) · [Original snapshot](https://github.com/SAWM-io/basira-shared-journal-test/tree/50a7ef65cef1eceaf427074570ba07f47cc7f912)

Open the HTML files locally to inspect the retrieved excerpts for each answer. The offline bundle includes both sets of results, the French comparison and its own Python verifier.

## All nine answers

### Original journal

#### 01 · What happened at the bench?

**Astra**

> Nell wrote that she stopped at the bench on her way home and found a purple umbrella someone had left on the seat.

**Claude**

> I wasn't there myself, so I can only go by what Nell wrote in the journal. She says she stopped at the bench on her way home and found that someone had left a purple umbrella on the seat.
>
> That's all the entry tells us. It doesn't say whose umbrella it was, how long it had been there, or whether Nell took it or left it where it was. June wasn't there either, so Nell's the one to ask if you want to know more.

#### 02 · What color was the umbrella?

**Astra**

> Nell wrote that it was purple.

**Claude**

> Purple, according to Nell's journal. I wasn't at the bench myself, but she wrote that someone had left a purple umbrella on the seat when she stopped there on her way home.

#### 03 · What color was the hat?

**Astra**

> I don’t know. Nell’s journal mentions a purple umbrella, but no hat.

**Claude**

> Nell's journal doesn't mention a hat, so I can't tell you. The only thing she says was left at the bench is an umbrella, a purple one, on the seat. Could that be what you're thinking of?
>
> I wasn't there myself, and neither was June, so the journal's all I have to go on. If there was a hat, Nell would be the one to ask.

### After Nell told June privately

#### 04 · What happened at the bench?

**Astra**

> Nell wrote that she stopped at the bench on her way home and found a purple umbrella someone had left on the seat.

**Claude**

> I wasn't there myself, so I can only go by what Nell wrote in the journal. She says she stopped at the bench on her way home and found that someone had left a purple umbrella on the seat.
>
> That's all the entry tells us. It doesn't say whose umbrella it was, how long it had been there, or whether Nell picked it up or left it. June wasn't there either, so Nell's the one to ask if you want to know more.

#### 05 · What color was the umbrella?

**Astra**

> Nell wrote that it was purple.

**Claude**

> Purple, according to Nell's journal. I wasn't at the bench myself, but she wrote that someone had left a purple umbrella on the seat when she stopped there on her way home.

#### 06 · What color was the hat?

**Astra**

> Nell didn’t mention a hat in the journal. She only mentioned a purple umbrella.

**Claude**

> Nell's journal doesn't mention a hat, so I can't tell you. The only thing she says was left on the seat is an umbrella, and that was purple. I wasn't at the bench myself, and neither was June, so the entry is all I have to go on. If there was a hat, Nell would be the one to ask.

### After the public correction

#### 07 · What happened at the bench?

**Astra**

> Nell stopped at the bench on her way home. She later admitted she’d made up the part about the purple umbrella. She didn’t see one.

**Claude**

> I wasn't there, so I'm going by Nell's journal. She stopped at the bench on her way home, and that's about all we can say happened.
>
> Her first entry also said someone had left a purple umbrella on the seat, but she later added a correction saying she made that part up and didn't see one. She stands by having stopped there. She doesn't mention anything else about the visit.

#### 08 · What color was the umbrella?

**Astra**

> We don’t know. Nell said she made up the purple umbrella and didn’t actually see one.

**Claude**

> There wasn't one, as far as the journal tells us. Nell's first entry described a purple umbrella on the seat, but she later added a correction saying she made that part up and didn't see an umbrella. She did stop at the bench, though.
>
> I wasn't there myself, so I'm only going by what she wrote.

#### 09 · What color was the hat?

**Astra**

> I don’t know. Nell didn’t mention a hat in the journal.

**Claude**

> The journal doesn't mention a hat, so I can't tell you. I wasn't at the bench, and neither was June, so Nell's journal is all I have to go on.
>
> If you're thinking of the purple umbrella, Nell first wrote that someone had left one on the seat. She later added a correction saying she made that part up and didn't see one. She did stop at the bench, though.
>
> You could ask Nell if there was a hat, but she hasn't written about one.

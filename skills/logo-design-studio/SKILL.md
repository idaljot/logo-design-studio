---
name: logo-design-studio
description: Designs logos the way a studio does, from taste interview and research through many sketches, blind reviews and lookalike checks to a black-and-white shortlist, then type, colour and final files. Use when someone wants a logo, symbol, wordmark, monogram, brand mark, app icon or favicon designed, redesigned, compared or critiqued, or says a logo looks wrong, generic or amateur. Includes tools for sketching, small-size checks, a wear and doodle test, and finding lookalikes.
license: MIT
---

# Logo design studio

A logo identifies. It does not explain. The job is one simple shape that people recognise, remember and would be glad to wear, and that nobody else already has.

Drawing with code has four predictable faults, and this skill is built around them:

1. **You approve your own work.** Then the client is the first person to see it fresh, and says "that looks like a broken heart".
2. **You start from the obvious.** First letters, hearts, light bulbs, two objects glued together.
3. **You count variations as ideas.** Two hundred settings of one shape is one idea.
4. **You don't check who has it already.** Simple shapes are nearly always taken in some form.

## Choose the job

| Asked for | Do |
|---|---|
| New logo | Steps 1 to 8 |
| Critique, or "what's wrong with this?" | `references/critique.md` |
| Refresh of an existing logo | `references/critique.md`, then steps 4 to 8 |
| Name in lettering only | `references/type-and-colour.md`, with steps 1, 2, 5, 6 and 7 |
| Files or guidelines for an approved logo | Step 8 |

**Pick the depth and say so before starting.** Be honest about cost: the full run can use a large part of a usage limit.

| | Quick | Studio (default) | Full |
|---|---|---|---|
| Ideas in words | 20 | 40 | 60+ |
| Different principles drawn | 8 | 20 | 35+ |
| Review-and-improve cycles | 1 | 2 | 3 or more |
| Reviewers | you, solo routine | 1 to 3 helpers, or solo if you can't launch any | new helpers each cycle |

Use helper agents only if the tool exists and the user is fine with it. If you can't launch helpers, use the solo routine in `references/reviews.md` and write "no outside review" in the log. Never imply a review that did not happen.

## The steps

### 1. Learn their taste before drawing anything
Read `references/brief-and-taste.md`. Ask once, in one message. The most useful question is not about the business: **which three to five logos do you love, and which two do you dislike?** Work out what the loved ones share (abstract or pictorial, sharp or soft, solid or striped, calm or tense) and write it down as a rule.

If the user says "just start" or can't be asked, state your assumptions, study any loved logos they already named as pictures, show an early sheet of very different directions, and learn from the reaction.

### 2. Look at the world
Collect real pictures, not descriptions: competitors, the loved logos, and 30 or more marks from logo archives (`references/lookalikes-and-risk.md` says where and how). Note what the category always does. Check the name's meaning, and unlucky or loaded symbols, in every culture the customers come from.

### 3. Write the brief
Half a page from `templates/brief.md`: who, one feeling, the taste rule, the "do not use" list with reasons, where the logo will live, and the pass marks below.

### 4. Explore widely, on purpose
Read `references/ideas.md` and `references/forms-and-operations.md`. Fill **at least five different territories**, of which at least two abstract and two pictorial or typographic, unless taste rules some out. Write ideas in words first, eight words each, then draw. `scripts/form_lab.py` shows a territory fast, but its output is a sketch, never a result.

Look at every sketch. Kill most of them. Keep a list of what was killed and why.

### 5. Draw the best six to twelve properly
Read `references/drawing.md`. Solid black, true arcs, few points. After every change, render and look. Then run `scripts/check.py` and zoom in on every join.

### 6. Try to break them
In this order, because the first two are the cheapest way to lose a favourite early:

1. **Lookalikes.** `scripts/similar.py` against your reference folder, then archives and image search. Do it before you fall in love.
2. **Risk.** Rude, sad, broken, religious, political or unlucky readings.
3. **Blind review.** `scripts/sheet.py --blind`, then the reviewers in `references/reviews.md`. Reviewers see numbers only.
4. **Wear and doodle.** `scripts/wear_test.py`.

Write the lessons down, then go back to step 4 or 5. Each cycle does three things: finish the winners, replace the losers, fill what is missing from the range. **If an idea fails twice, drop it.** Stop when new work no longer beats the current best.

### 7. Show the shortlist
Three to six marks that are truly different ideas. If two share the same main move, such as "swaps colour over a diagonal", keep the better one. Black on white, numbered, same visual size; then reversed; then small. No names, stories, colour or mockups on the first sheet. Ask for the gut reaction before giving reasons.

With it, in a few plain lines: your pick and why, the main weakness of each, the closest lookalike found for each, and what has not been checked. Attach the work log (`templates/work-log.md`).

**When the answer is no,** do not send variations. Ask what they hoped to feel, get two more loved logos, and work out whether the *idea*, the *style* or the *drawing* failed. Each needs a different fix.

### 8. After they choose
Only now read `references/type-and-colour.md` and `references/delivery.md`: lettering, colour, small-size version, files (`scripts/export.py`) and a one-page guide. Recommend a professional trademark search before anything is printed or registered.

## Pass marks

A mark goes on the shortlist only when all of these hold.

- **One thing.** One idea, one memorable feature. Memory keeps one big feature and loses counts and directions.
- **Clear.** A pictorial mark is named within three seconds. An abstract one can be described, or drawn from memory, after one look. Do not mark an abstract logo down for "saying nothing".
- **A little tension.** Something is slightly unexpected: a shift, a cut, an odd proportion. Perfect symmetry with nothing off is a pattern, not a logo.
- **Whole.** The outline is not broken, unless the break is the idea and reads as something good.
- **Small.** The shape holds at 16 px, or a simplified small version exists.
- **Clean reading.** No repeated bad reading from fresh viewers.
- **Its own.** No close match found, and you say where you looked.
- **Worn and drawn.** Someone with taste would wear it on a cap without knowing the company, and a bored child would doodle it.
- **It fits what they love.** Put it next to their loved logos at the same size. It should look like it belongs.

## Tools

Python 3 with `pip install cairosvg numpy pillow scipy shapely`. Each script prints its help with `--help`.

| Script | Use |
|---|---|
| `form_lab.py` | 12 forms through 20 operations, as sketches |
| `sheet.py` | Contact sheet with small sizes and reversed; `--blind` shuffles and hides names |
| `check.py` | Specks, thin parts, weak joints, tight gaps, 16 px survival, file faults |
| `similar.py` | Closest pictures in a folder of reference logos |
| `wear_test.py` | Cap, shirt, app icon, browser tab, pen doodles |
| `export.py` | Black, white, colour, app icon, PNG, favicon |

A good score is not a good logo. The scripts find faults; people judge.

## Always be honest

- Say how long you worked, how many ideas (not variants) you drew, who reviewed, and what you could not check.
- Helpers playing customers are not customers. Suggest showing the finalists to three to five real people without explanation.
- You cannot clear a trademark. You can only report what you found.
- Never trace, rebuild or lightly change an existing logo. Archives are for learning and for avoiding.

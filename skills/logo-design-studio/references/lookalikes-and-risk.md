# Lookalikes and risk

Do this early. It hurts less, and simple shapes are nearly always taken in some form.

## Build a reference folder
Save pictures to compare against, 100 or more if you can:

- **Competitors**, direct and near. This matters most: similar marks in the same trade cause real trouble.
- **The big brands and software logos** everyone has on their phone.
- **Archives**, browsed by shape: Logobook (free to browse), LogoArchive, Brand New, national trademark databases, design books the user owns.
- Icon and logo packs whose licence allows this use.

Look at the pictures themselves. Descriptions of logos tell you nothing about likeness. Archive pages often load pictures only as you scroll, and many sites block automated visitors. Then ask the user for screenshots or a design book they own. If a page can't be opened, say so; don't try to get around a login or a paywall. Keep the folder private: other people's logos are not yours to publish.

## Compare
1. `python3 scripts/similar.py mark.svg refs/ --sheet near.png`, then look at the sheet. The number only sorts; your eye decides. Any plain disc scores high against every other disc, and a real neighbour can rank tenth. The first run on a big folder takes a while; later runs take seconds.
2. Browse the archive pages for the same **shape** and the same **principle** (rings, spiral, split circle, diamond).
3. Describe the mark in plain words and search for that: "diamond of nested bands split down the middle logo".
4. Ask the user to run a reverse image search on the finalists. It takes a minute and you often can't.

## Decide
| What you find | Do |
|---|---|
| Same idea, same look, same or nearby trade | drop it |
| Same idea, same look, distant trade | drop it, or tell the user plainly and let them choose |
| Same principle, clearly different drawing | acceptable; name the neighbour when presenting |
| "It reminds me of something" and you can't say what | search until you can, or drop it |

Tell the user the nearest neighbour of every finalist, even when it's distant. They will meet it one day.

## Trademark
You can't clear a mark. Before printing, signs or registration, the user needs a proper search in the countries and trade classes that matter, including the design (picture) search, ideally by a trademark professional. Free starting points are the public databases of the national offices and WIPO's Global Brand Database.

## Readings and symbols
For each culture among the customers, check:

- religious signs, and shapes close to them (crosses, crescents, lotus, wheels, open palms, flames)
- party symbols and flags, including less known local ones
- police, military and hazard signs
- extremist symbols, especially anything with hooked arms turning round a centre; look at both directions and rotated 45 degrees
- number, colour and animal meanings
- gestures and body parts, mirrored and upside down
- local history: ships, trains, chains, ropes and fences can carry pain
- what the name sounds like in the other languages

Don't guess about a culture from its stereotypes, and don't treat a religion, a nationality and a language as the same thing. Ask someone who belongs to it. If the user does, ask the user.

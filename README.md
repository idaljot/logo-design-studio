# Logo design studio

An agent skill that makes Claude (or any agent that supports `SKILL.md`) design logos the way a studio does: learn the client's taste, explore widely, then try hard to break its own work before showing it.

![Quick sketches of simple forms changed by classic operations](docs/form_lab.png)

## Why another logo skill?

Most logo skills help an AI produce tidy files. This one is about the part that usually goes wrong before that:

| What goes wrong | What this skill does |
|---|---|
| The AI judges its own logos | Blind reviews with hidden names and new reviewers each cycle, or an honest solo routine |
| Every idea is a letter, a heart or two objects glued together | Ten idea territories and a map of 12 forms by 20 operations |
| The client's taste is discovered through rejected rounds | Asks for loved logos first and turns them into a rule |
| A favourite turns out to exist already | `similar.py` compares **pictures**, including turned, mirrored and reversed ones |
| "It says nothing" kills good abstract marks | Separate pass marks for abstract and pictorial logos |
| Claims of work that wasn't done | A work log with every shortlist |

It came out of a real project in which six rounds in a row failed to convince the client. The [lessons](skills/logo-design-studio/references/lessons.md) are included.

## Would you wear it? Would a bored child draw it?

![Demo marks on a cap, a shirt, an app icon and in pen on lined paper](docs/wear-test.png)

*Made by `wear_test.py` from three simple demo shapes.*

## Install

**Claude app:** download `logo-design-studio.skill` from Releases and add it in your skill settings.

**Claude Code:**

```bash
git clone https://github.com/YOUR-NAME/logo-design-studio
cp -r logo-design-studio/skills/logo-design-studio ~/.claude/skills/
pip install -r logo-design-studio/requirements.txt
```

**Other agents:** copy `skills/logo-design-studio` to wherever your agent keeps skills.

The scripts need Python 3.9 or later, and the Cairo library (`brew install cairo` on a Mac, `apt install libcairo2` on Debian or Ubuntu).

## Use

> Design a logo for my bakery, Fold. I love the Mobil, Woolmark and CBC logos.

> What's wrong with this logo? [file]

> Does this mark look like anything that already exists?

Give it logos you love. It is the most useful thing you can say.

## What's inside

```
skills/logo-design-studio/
  SKILL.md        the process, the pass marks, how to choose the depth
  references/     taste, ideas, forms and operations, drawing, reviews,
                  lookalikes, type and colour, delivery, critique, lessons, sources
  scripts/        form_lab, sheet, check, similar, wear_test, export
  templates/      brief, work log, one-page guide
```

## Does it work?

One small test, on one real brief. Three skills, two designer agents each, three marks per designer. A reviewer agent playing a creative director scored all 18 marks without knowing who made them: this skill averaged 32.5 out of 50, another popular logo skill 30, and our own earlier version 21. A second reviewer playing customers put the three at 26, 23 and 27. The test also exposed faults in this skill (a slow lookalike tool, a missed weak-joint check, unclear steps), fixed afterwards.

That is encouraging, not proof. The sample is tiny, the reviewers were AI, and the brief suited abstract marks.

## Limits

- It can't clear a trademark. It finds lookalikes in the pictures you give it.
- No logos of real companies are bundled. Bring your own reference folder.
- Helpers playing customers are not customers. Show finalists to real people.
- A full run uses a lot of tokens. The skill tells you before it starts.

## Contributing

Useful: new operations for `form_lab.py`, reviewer prompts that catch something the current ones miss, and stories of rounds that failed. Please don't add logos you don't own.

Run `python3 tests/test_scripts.py` before opening a pull request.

## Credits

See [sources](skills/logo-design-studio/references/sources.md). Not connected with Anthropic or with any author or company named there. MIT licence.

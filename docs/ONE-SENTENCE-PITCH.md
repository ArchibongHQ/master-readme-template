# The One-Sentence Pitch

Every project is defined and described in one sentence first. That sentence
is the definition. Everything else — the README, the repository description,
the website hero, the landing page, the pitch deck, the app listing, the
social bio, branding and marketing copy — expands from it and never
contradicts it. The same sentence, or its exact components, is reused on
every surface, so the project reads identically everywhere it is described.

The format is the Founder Institute one-sentence pitch
(https://fi.co/one-sentence-pitch):

> My company, **{{name}}**, is developing **{{a defined offering}}** to help
> **{{a defined audience}}** **{{solve a problem}}** with
> **{{secret sauce}}**.

For a project or product rather than a company, adapt the opening only:

> **{{Project}}** is **{{a defined offering}}** to help
> **{{a defined audience}}** **{{solve a problem}}** with
> **{{secret sauce}}**.

If you cannot describe the project in one sentence, you do not understand it
well enough yet. Fix the definition, not the sentence. This sentence is the
opening line of every pitch at any length — elevator, three minutes, twenty
minutes — and of every description at any length. Memorability is the goal:
the reader should be able to repeat it back.

## The four components

1. **Defined offering.** Short, simple, understood by everyone: "a website",
   "a mobile application", "desktop software", "a command-line tool", "an
   agent skill". Name the thing, not the technology inside it.
2. **Defined audience.** The first group of people the offering is for,
   defined narrowly: a job function, a stage, a size, a place. "Women",
   "small businesses", "consumers", "developers" and "everyone" are too
   large to mean anything. "Office administrators at companies with fewer
   than 50 staff" is an audience. In business-to-business work, name the
   individual buyer — the person who signs — not the company. Specificity
   signals that the market is understood.
3. **Problem solved.** In words everyone understands: "reduce the time
   collecting bill payments", "turn weekly lists into tidy reports". The
   problem connects the offering to the audience; without it, the sentence
   is a feature list. It must also show how this is better than the
   existing alternatives — if a search engine already does it, the sentence
   must say why this wins — and, where the project is commercial, hint at
   the revenue model: a hand in the transaction, not a bystander's view
   of it.
4. **Secret sauce.** The unique approach that shows mastery of the problem:
   the method, the data, the network, the constraint you removed. It
   differentiates the project from the competition or hooks the audience
   in a way that makes it memorable — ideally the thing that keeps them
   coming back. Never leave it out; a pitch without sauce is a description
   of a category.

## The rules

- **No adjectives, particularly superlatives.** Never "first", "only",
  "huge", "best", "revolutionary", "world-class". They signal inexperience
  and they are claims a reader cannot check.
- **No buzzwords, acronyms or industry jargon.** If a word needs explaining,
  it does not belong in the sentence.
- **Keep it short.** It is easy to write a long sentence. The right thing is
  to be concise. One sentence, read aloud in one breath.
- **Facts, not adjectives.** Every component must be true today. A planned
  offering is described as planned, in the status line — not smuggled into
  the pitch.

## Worked examples

Weak:

> TaskFlow is a revolutionary, best-in-class productivity platform to help
> busy professionals supercharge their workflow with AI-powered synergy.

Every rule broken: superlatives, buzzwords, an audience of everyone, no
problem a person would recognise, sauce that says nothing.

Strong:

> Pocket Board is a desktop application to help solo freelancers keep daily
> tasks in three columns with a single plain-text file they own.

Offering (desktop application), audience (solo freelancers), problem (keep
daily tasks in three columns), sauce (a single plain-text file they own).
No adjectives doing work that facts should do.

## Where the sentence goes

| Surface | How it is used |
|---|---|
| README hero | The bold sentence under the title, word for word |
| Repository description | The same sentence, trimmed only if the field forces it |
| Website / landing page hero | The same sentence as the headline or sub-headline |
| Product definition / PRD | First line of the document |
| Pitch deck | Title slide or the slide after it, before any market slide |
| App store / directory listing | First sentence of the description |
| Social bio | The components compressed: offering, audience, problem |
| Branding and marketing copy | Expanded from the sentence, never contradicting it |

When any component changes — a new audience, a new offering, a sharper
sauce — the sentence changes everywhere in the same pass. A project described
three ways on three surfaces is three projects in the reader's mind.

## Checking it

The checker script warns when the bold sentence under the README title
contains hype words or has no "to help \<audience\>" clause:

```bash
python3 scripts/check_readme.py README.md --profile full
```

The checker cannot judge whether the audience is narrow enough or the sauce
is real. That judgement is the work. Read the sentence to someone outside
the project: if they can say back what it is, who it is for, and why it is
different, the sentence works.

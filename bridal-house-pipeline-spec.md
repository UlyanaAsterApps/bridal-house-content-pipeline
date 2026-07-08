# Bridal House Education — Small Problem Content Pipeline
## Build Spec for Claude Code

*Compiled from planning conversation. This is the source of truth, if anything
here conflicts with an earlier assumption, this document wins.*

---

## Handover status

**The skill has been written and is ready to install.** It lives in its own
file, `bridal-house-content-pack/SKILL.md`, downloaded separately from this
spec. That file is the single source of truth for what the skill actually
does step by step, this spec no longer duplicates that logic (see Section 7).

**Two files, two different jobs, two different destinations:**

| File | What it's for | Goes where |
|---|---|---|
| `bridal-house-content-pack/SKILL.md` | The actual skill Claude Code runs to generate a content pack | `.claude/skills/bridal-house-content-pack/SKILL.md` in your project |
| `bridal-house-pipeline-spec.md` (this file) | The build brief, form, interface states, trigger, Canva folder logic | Anywhere else in the project, e.g. project root or a `docs` folder, this is reference material, not a skill |

**First message to Claude Code, once both files are in place:**
> "Read bridal-house-pipeline-spec.md, confirm the bridal-house-content-pack
> skill is loaded, and let's build the form and local trigger described in
> Section 5 and Section 6, starting with Option B."

---

## 1. The Business Logic

**The pipeline:** 18 overarching problems → each broken into smaller problems →
each smaller problem sorted into paid ($7–$49) or free (blog/lead magnet) →
each smaller problem produces a standard content pack → paid packs sell
individually and are also included in the Bridal House Core membership
($497) → a $3,000 1-on-1 masterclass sits above everything as the top offer.

**Sorting rule (already applied to Problem #1's 21 smaller problems):**
- Does it cause real pain (stops bookings/income) or is it minor?
- Can it be fixed with a quick tip, or does it need a full lesson?
- High pain + quick fix → free content. High pain + needs real teaching →
  paid product. Low pain → leave alone (rare in practice, most sorted
  problems end up in one of the two active buckets).

**Paid vs. free no longer changes format.** Every smaller problem, regardless
of bucket, produces the same five-piece pack (see Section 2). Paid/free only
affects price and access, not what gets built.

---

## 2. The Standard Output Pack (5 pieces, per smaller problem)

1. **Long-form PDF explanation** — complex, step-by-step. Built as DOCX first
   (Canva Docs imports DOCX as fully editable text; it does NOT do this for
   PDF, a PDF import becomes a flattened, non-editable image). Export to PDF
   only as the final polished/distribution copy.
2. **Script** — long-form, conversational, written to be recorded by Ulyana or
   voiced via ElevenLabs, paired with real demonstration footage (not stock
   b-roll, see Section 5). Markdown file. Include bracketed [footage cue]
   notes for the editor.
3. **Slide deck** — NOT built directly as a file anymore. Instead, the skill's
   final step generates a structured brief (see Section 4 template) handed
   off to Claude Design, which pushes the finished deck into Canva for
   further editing.
4. **Blog post** — SEO and AI-search optimized. Structure: a direct
   "quick answer" paragraph near the top (for featured snippets / AI search
   pickup), clear H2 steps, a short FAQ block at the end. Markdown file
   (Canva Docs imports markdown directly).
5. **Sources sheet** — XLSX. YouTube links first, then web sources second.
   Clean list, URLs only, no extra columns or annotation. This exists for
   later reference-checking, not for publication.

**Removed from the standard pack:** the infographic. No longer a standard
output as of this spec.

---

## 3. Non-Negotiable Style Rules

- **No em dashes anywhere, in any output.** Use a comma, or restructure the
  sentence if a comma doesn't fit grammatically. This applies to every piece
  in the pack, no exceptions.
- **Brand voice:** first-person (as Ulyana), warm, encouraging, mentor-to-
  friend tone. Plain, simple language, no jargon. Short sentences. The
  audience is aspiring and working bridal stylists, not brides, assume no
  prior technical training.
- **External research is allowed and expected.** Pull from real sources
  (web + YouTube), synthesize into original wording, add Ulyana's own spin,
  do not closely paraphrase any single source. This is deliberate: copyright
  protects specific wording, not the underlying technique, and every pack
  gets a manual review before anything is treated as safe to closely mirror
  a source's structure.
- **Design notes for every Claude Design handoff (current standing version):**
  > "Apply the attached brand reference image for color palette, typography
  > mood, and overall visual style. Romantic, feminine, elegant, not
  > childish or overly soft. Every slide needs a visual element (icons,
  > shapes, imagery and texture), not just text on a background."

---

## 4. The Claude Design Handoff Brief (template)

At the end of each run, the skill should auto-generate a brief in this exact
shape, filled in with that problem's content, ready to paste into Claude
Design alongside the uploaded brand reference image:

```
PROJECT: Bridal House Education — "[Problem Title]" slide deck
AUDIENCE: Aspiring and working bridal hairstylists, beginner-friendly, no
prior training assumed.

BRAND VOICE: Warm, encouraging, first-person, like a mentor talking to a
friend. Simple, plain language, no jargon. Confident but never cold or
corporate. Short sentences.

DESIGN NOTES: Apply the attached brand reference image for color palette,
typography mood, and overall visual style. Romantic, feminine, elegant,
not childish or overly soft. Every slide needs a visual element (icons,
shapes, imagery and texture), not just text on a background.

GOAL: [one line describing paid product deck or free content deck]

SLIDE-BY-SLIDE CONTENT:
[pulled from the PDF/script content for that problem]
```

**Known limitation, confirmed, not a bug to fix:** there is no public API to
push this brief into Claude Design automatically. This step is manual, a
person pastes the brief and reference image into Claude Design themselves.
Everything before this step can be automated. This step currently cannot.

**Canva folder, tied to the same approval gate.** Once all four content
assets are approved (the same gate that unlocks the Design brief), the
skill should also create a new folder in Canva named after the smaller
problem (e.g. "Prep & Section"), so there's a correctly named home ready
and waiting. Folder creation is a Canva connector capability (confirmed:
the Canva MCP exposes a "create folder" tool), not something Claude Design
itself does, so this step needs the Canva connector connected and enabled
in addition to Claude Design being used for the actual deck.

**Not yet confirmed, needs a live test:** whether Claude Design's own
"send to Canva" export lets you target that specific existing folder
directly, or whether it lands in a default location that then needs a
quick manual move. Either way, the design only reaches Canva after a
person has reviewed it inside Claude Design and chosen to send it there,
so "designs only land in Canva once approved" holds regardless of which
of the two turns out to be true.

---

## 5. The Interface (what Claude Code should build)

A simple local form with three inputs:
1. Text field: smaller problem title
2. File upload: design reference image (brand/style reference for that run)
3. Checklist: which of the 5 outputs are needed (default: all checked)

On submit, the form should package these three inputs and fire the pipeline.

### Interface Flow (4 states)

**State 1, Input.** The form above. Submit button fires the pipeline.

**State 2, Working.** Immediately on submit, the form transitions to a
"creating your outputs" message with a simple loading animation. The person
should never be looking at a blank or frozen screen while the pipeline runs.

**State 3, Report & Review.** Once the pipeline finishes, show a dialogue box
listing each produced asset individually, not a flat checklist. For each
asset (long-form explanation, script, blog post, sources sheet):

- A link/preview to open the actual file
- Two actions: **Approve**, or **Request Changes**

If Request Changes is chosen, show a text field where the person describes
what needs to change on that specific asset. Submitting sends that asset,
plus the change notes, back through only that piece of the pipeline, it
regenerates the flagged asset alone, not the whole run. The person can
repeat review → flag → regenerate as many times as needed, on as many
assets as needed, independently of each other.

```
Long-form explanation      [Approved]
Script                     [Needs changes: "make step 4 shorter"] → regenerating...
Blog post                  [Approved]
Sources sheet              [Approved]
```

This means the skill's individual generation steps (Section 7, steps 4–7)
each need to be callable on their own with an added feedback input, not
just as one linear pass. A regenerate call should reuse the original
research and context, plus the new notes, not start over from scratch.

**State 4, Design handoff, unlocks only once every asset is approved.** The
brief pulls its slide content from the long-form explanation and script, so
it shouldn't be generated until those are in their final, approved form.
Once everything's approved, display the
generated Claude Design brief (Section 4 template) as plain text in a
copy-ready block, ideally with a one-click copy button. This is the
stopping point for the automated part of the flow. The person copies this
block, opens Claude Design themselves, pastes it in alongside the brand
reference image, and continues manually from there into Canva.

**Why it's built this way:** submit and walk away doesn't fit this workflow,
the person (Ulyana or you) needs to review the drafted content before it's
worth taking into Claude Design at all. The four states exist so review
happens at a natural pause point, not buried inside a wall of automation.

---

## 6. The Automation Trigger

Two viable options, worth testing both before picking one as the standard:

**Option A: Claude Code Routine, triggered via API.** The form's backend
sends one POST request to the routine's `/fire` endpoint on submit. Runs in
Anthropic's cloud, no local machine needs to stay on. Currently in research
preview, behavior/limits may change. Important constraint: routines only
have access to files in a connected repository, not arbitrary local files.
The uploaded reference image must be committed to the repo (or placed
somewhere the routine can fetch it) as part of the submit step, it cannot
just stay on the local machine.

**Option B: Local headless trigger.** Form submit runs `claude -p` directly
on the local machine instead of calling a cloud routine. Simpler to build
and test first, but requires the machine to be on and available at submit
time. Good first version before committing to Option A.

**Recommendation: build Option B first to validate the skill logic end to
end, then move to Option A once the skill itself is proven.**

**Connectors this pipeline needs, checked and enabled before it'll work:**
- Canva connector, connected and enabled, for the folder-creation step
  (Section 4). Note the earlier caveat: Brand Kit colors/fonts pull
  through reliably via this connector, custom logo/icon graphics in the
  Brand Kit's Graphics section have not been reliable, worth a live test
  rather than assuming.
- Claude Design, separate app, opened manually for the deck-building step,
  not something this pipeline calls directly.

---

## 7. The Skill Logic (what runs after trigger fires)

**This logic now lives in the skill itself, not here.** See
`bridal-house-content-pack/SKILL.md` for the authoritative, step-by-step
version, research, synthesis, the four assets, the review loop, and the
Claude Design brief and Canva folder step. If this spec and the skill file
ever disagree, the skill file wins, since that's the one Claude Code
actually executes.

What's worth knowing here, at the spec level, is only the interface-facing
summary: the skill takes a problem title and produces four reviewable
assets, loops on any Request Changes notes per asset, and only produces the
Claude Design brief and Canva folder once every asset is approved. The form
Claude Code builds (Section 5) is what calls this skill and displays its
output across the four interface states, the skill itself doesn't know
anything about forms or loading animations, that's the interface's job.

**Every output is a draft.** Nothing in this pipeline is publish-ready
without Ulyana's manual true/false review of the technique content, and a
human pairing the script with real demonstration footage before any video
goes out. The pipeline produces drafts fast, it does not remove the review
step.

---

## 8. What's Already Been Tested and Works

Smaller Problem #1 ("Prep and sectioning hair properly before styling
starts") has been run through this flow once by hand, producing a full
five/six-piece pack (before the infographic was cut) and validating the
research-to-draft quality. That run is the quality bar for what the skill
should reliably reproduce.

**The skill itself has not yet been run.** It's written and ready to
install, but hasn't been tested end to end. Treat the first real run
through it as a test, not a known-good result, and compare it against the
Problem #1 pack above as the bar to hit.

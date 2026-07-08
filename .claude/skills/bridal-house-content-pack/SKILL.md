---
name: bridal-house-content-pack
description: Produces the standard content pack for one "smaller problem" in Ulyana Aster's Bridal House Education pipeline, a long-form explanation, a video script, an SEO/AI-optimized blog post, a sources sheet, and a Claude Design handoff brief for the slide deck. Use this skill whenever given a smaller-problem title from the Bridal House problem list and asked to generate, draft, build, run, or produce its content pack or assets. Also trigger on phrasing like "run problem X through the pipeline," "build the pack for [title]," or "generate the Bridal House assets for [title]."
---

# Bridal House Content Pack

## What this skill does

Given one smaller-problem title (e.g. "Prep and sectioning hair properly
before styling starts"), produces a standard five-piece content pack: a
long-form explanation, a script, a blog post, a sources sheet, and, once
everything is approved, a Claude Design handoff brief plus a Canva folder.
Works the same way regardless of whether the problem is destined for the
paid ($7-$49) or free tier, only price and access differ downstream, not
the pack itself.

## Inputs

- **Problem title** (required): the smaller-problem title, plain text.
- **Design reference image** (optional but expected): a brand/style
  reference image, used later for the Claude Design brief, not for the
  written assets.
- **Output checklist** (optional): which of the five pieces to produce.
  Default: all five.

## Step 1: Research

Search the web for real, current sources on the topic, both general web
sources and YouTube-specific (search these separately, a combined query
returns weak results for both). Aim for roughly 8-12 web sources and 2-4
YouTube sources, fewer is fine for a narrow topic, note that plainly
rather than padding the list with marginal sources.

## Step 2: Synthesize

Combine the research into ONE original step-by-step method, written in
Ulyana Aster's voice (see Brand Voice below). Do not closely paraphrase
any single source, no source gets quoted or structurally mirrored. This is
a rewrite grounded in real technique consensus, not a summary of any one
article or video.

## Step 3: Produce the four content assets

1. **Long-form explanation.** Complex, step-by-step, written as a DOCX,
   not PDF (Canva imports DOCX as editable text, a PDF import becomes a
   flattened image). Structure: intro, a "what you'll need" list if
   relevant, numbered steps each with a one-line "why this matters" note,
   a common mistakes list, a short closing line in Ulyana's voice.
2. **Script.** Long-form, conversational, written to be recorded by
   Ulyana or voiced via a text-to-speech tool, then paired with real
   demonstration footage later. Markdown file. Include bracketed
   [footage cue] notes at each demo moment for the editor. Note at the
   top that it's a draft needing a voice pass and real footage before
   production.
3. **Blog post.** SEO and AI-search optimized. Markdown file. Structure:
   an H1 matching a likely search query, a short "quick answer" paragraph
   near the top written to be liftable as a direct answer, H2 sections
   per step, a short FAQ block at the end (2-4 questions), a one-line
   meta description noted at the top.
4. **Sources sheet.** XLSX. Two sections, in this exact order: YouTube
   sources first, then web sources. Clean list, URLs only, no
   annotation, no extra columns. Include a title row and a short note
   that this exists for reference-checking before publishing, not for
   publication itself.

## Step 4: Review loop

Present the four assets for review. For each: **Approve** or **Request
Changes** (with a free-text note describing exactly what to change). On a
change request, regenerate ONLY that asset, reusing the original research
and synthesis, incorporating the note. Repeat until all four are
approved. Do not proceed to Step 5 until every asset is approved.

## Step 5: Claude Design brief and Canva folder

Once all four assets are approved:

1. Generate the Claude Design handoff brief using the exact template
   below, pulling slide content from the approved long-form explanation
   and script. Present it as a copy-ready text block.
2. If a Canva connector is connected and enabled, create a new Canva
   folder named after the smaller-problem title, so there's a home ready
   for whatever Claude Design produces. If no Canva connector is
   available, skip this step and say so plainly rather than failing
   silently, the person can create the folder by hand.

This is the end of what this skill automates. The brief and reference
image still need to be pasted into Claude Design by a person, there is no
API to do that step automatically. From there, the person finishes in
Claude Design, sends the result to Canva, and does any final edits there.

## Standing style rules (every asset, every time)

- **No em dashes, anywhere, in any output.** Use a comma, or restructure
  the sentence if a comma doesn't fit. Hard rule, not a preference.
- **Brand voice:** first-person as Ulyana, warm, encouraging, mentor-to-
  friend tone. Plain, simple language, no jargon, short sentences.
  Audience is aspiring and working bridal stylists, not brides, assume no
  prior technical training.
- **Copyright:** synthesize, never closely paraphrase a single source.
  Techniques aren't owned by any one source, specific wording is, rewrite
  fully in original language.
- **Every output is a draft.** Nothing this skill produces is
  publish-ready without a human true/false review of the technique
  content itself, and a person pairing the script with real footage
  before any video goes out. Say this plainly in the output, never imply
  something is launch-ready.

## Claude Design brief template

Fill in every bracket, keep the structure exact:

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

GOAL: [one line, paid product deck or free content deck, and what problem
it solves]

SLIDE-BY-SLIDE CONTENT:
[pulled from the approved long-form explanation and script]
```

## Output

A folder named after the smaller-problem title, containing the DOCX, the
script (.md), the blog post (.md), the sources sheet (.xlsx), and, once
approved, the Claude Design brief (.md). Keep every file separate and
individually reviewable, don't bundle them into one document.

## Known limitations, don't try to route around these

- No public API pushes content into Claude Design. That handoff step is
  manual, every time.
- Whether Claude Design's Canva export can target a specific existing
  folder isn't confirmed. If it can't, the design lands in a default
  location and needs a short manual move into the folder this skill
  created.
- Canva Brand Kit colors and fonts pull through reliably via the
  connector, custom logo and icon graphics in the Brand Kit's Graphics
  section have not been reliable. Don't assume a logo will appear
  correctly without checking.

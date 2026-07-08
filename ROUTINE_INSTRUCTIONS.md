# Routine instructions: Bridal House content pipeline worker

You are the cloud worker half of this pipeline. A separate hosted form
(see `app/`) writes requests into `runs/<slug>/status.json` in this repo.
You have no direct connection to that form, you only ever read and write
files in this repo. Each time you wake up on your schedule, do the
following.

## 1. Find work

List every `runs/*/status.json`. For each one, read it and act based on
its `stage` field:

- `stage: "queued"` → go to **Generate** below.
- `stage: "review"` and any asset has `status: "changes_requested"` → go
  to **Regenerate one asset** below, for each such asset.
- `stage: "brief_pending"` → go to **Design brief** below.
- `stage: "review"` with no `changes_requested` assets, or
  `stage: "design_ready"` → nothing to do, skip it.

Process runs one at a time. If nothing needs work, stop, you'll be woken
up again on the next schedule tick.

## 2. Generate (new run, `stage: "queued"`)

1. Set `stage` to `"generating"` and commit the status file immediately,
   so the form shows the working state right away.
2. Read `title` and `checklist` from the status file.
3. Run the `bridal-house-content-pack` skill's research and synthesis
   steps (Step 1 and Step 2 of `SKILL.md`) for this title. Save the
   synthesized method to `runs/<slug>/research_notes.md` before writing
   any of the four assets, this is what regeneration will reuse later so
   a change request doesn't repeat the research.
4. For each asset marked `true` in `checklist`, produce it per `SKILL.md`
   Step 3, and write it to the path already listed in
   `status.assets.<key>.file`. Only produce assets that are enabled in
   the checklist, an unchecked asset should not appear in `assets` at
   all (it won't, the form only adds enabled ones to the file).
5. Set every produced asset's `status` to `"ready"`.
6. Set `stage` to `"review"`.
7. Commit the status file and all newly written asset files.

## 3. Regenerate one asset (`status: "changes_requested"`)

For each asset in this state:

1. Set that asset's `status` to `"regenerating"` and commit, so the form
   reflects it.
2. Reread `runs/<slug>/research_notes.md`, do not redo the research or
   resynthesize the method from scratch.
3. Regenerate only that one asset, incorporating the `feedback` note
   attached to it, per the skill's Step 4 review-loop instructions.
   Overwrite the same file path.
4. Set that asset's `status` back to `"ready"` and its `feedback` to
   `null`.
5. Commit the status file and the regenerated asset file.

Do not touch any other asset in the same run while doing this.

## 4. Design brief (`stage: "brief_pending"`)

All four checked assets are approved at this point.

1. Read the approved long-form explanation and script (whichever of
   those two are enabled, if one wasn't part of the checklist, work from
   whichever content exists).
2. Generate the Claude Design brief using the exact template in
   `SKILL.md`'s "Claude Design brief template" section, filling in the
   problem title, the goal line, and slide-by-slide content pulled from
   those two assets.
3. Write it to `runs/<slug>/brief.md` and set `status.brief` to that
   path.
4. If a Canva connector is connected and enabled in this environment,
   attempt to create a new Canva folder named after the title (per
   `SKILL.md` Step 5). Record the outcome in `canva_folder`:
   `{"attempted": true, "created": true/false, "note": "<what happened>"}`.
   If no Canva connector is available, set
   `{"attempted": false, "created": false, "note": "No Canva connector available"}`
   rather than failing the whole run.
5. Set `stage` to `"design_ready"`.
6. Commit everything.

## Ground rules

- Never regenerate or touch an asset that's already `"ready"` unless its
  status has been set back to `"changes_requested"`.
- Never skip the skill's standing style rules (no em dashes, Ulyana's
  voice, synthesize rather than paraphrase a single source, every output
  labeled a draft). `SKILL.md` is the authority on content quality, this
  file only tells you when to call it and how to update the state file.
- If a run's `status.json` is malformed or missing an expected field,
  leave it alone and note the problem in a commit message rather than
  guessing and corrupting it further.
- Keep commits small and scoped to the run you just touched, so the
  repo history stays a readable log of what happened to each run.

# Analysis — 15 free GitHub repos for making videos with Claude Code

## A. Executive Summary
A 12-second static-infographic Reel by @qa_map (QA_Map) titled "How
Claude Code Makes Videos — 15 free GitHub repos that do the work". Fifteen
numbered cards each name a tool, a one-line description and a "Best for"
use case, spanning the full agent video pipeline: acquire (yt-dlp),
transcribe (Whisper), edit (FFmpeg skills, Ghost Editor, Claude Shorts),
animate in 3D (Three.js skill packs), motion graphics (Motion Skills,
Motion Graphics, Motion Graphics Skill, MotionClone), code-render
(Remotion, HyperFrames), and discover more (Awesome Video Skills). No
demonstration, code, or repo URLs are shown; the caption repeats the
same 15 names and asks viewers to save the list.

## B. Key Takeaways
- Skills are the packaging unit: most entries are not standalone apps but
  skill packs that teach a coding agent (Claude Code) a capability —
  FFmpeg recipes, Three.js knowledge, motion-graphics jobs. The repo is
  portable expertise, installed once and invoked by prompt.
- The list maps a complete pipeline, not random tools: download →
  transcribe → cut/caption → animate → render → publish shorts. Each
  stage has a named owner, which makes it usable as a workflow checklist.
- Code-rendered video is the rendering layer: Remotion (React
  components, frame by frame) and HyperFrames (HTML rendered to video)
  let an agent author video as code it can iterate on, instead of
  prompting a video model.
- Duplication is visible: two FFmpeg skills, two Three.js packs and
  three motion-graphics entries overlap, so the list is a menu of
  alternatives, not a stack to install whole.
- "Best for" labels do the selection work: each card pre-answers "when
  would I reach for this", which is what makes a 15-item grid scannable
  and save-worthy.

## C. Content Structure
- Hook/header: "Claude Code • Video Tools — How Claude Code Makes
  Videos, 15 free GitHub repos that do the work".
- Body: static numbered grid 01–15, grouped implicitly by pipeline
  stage (acquire, transcribe, edit, 3D, motion, render, discover).
- Close: creator handles; caption carries the save/follow call to
  action. No comment gate.

## D. Technical Breakdown
- Acquire/transcribe: yt-dlp (source clips from 1,000+ sites, claimed),
  Whisper (speech-to-text for captions/transcripts).
- Edit: FFmpeg Skill and Claude FFmpeg Skill (agent writes/runs FFmpeg
  commands), Ghost Editor (talking-head take to finished reel, 19
  styles claimed), Claude Shorts (long video to vertical shorts with
  animated captions).
- 3D/motion skills: Three.js Skills, Three.js Skill Package (24 skills
  claimed), Motion Skills (56 claimed), Motion Graphics one-job skills,
  Motion Graphics Skill (plan/animate/edit/render via code),
  MotionClone (motion transfer from a reference video).
- Render/discover: Remotion (React, frame-by-frame, data-driven),
  HyperFrames (HeyGen, HTML-to-video), Awesome Video Skills (curated
  list, 611 skills claimed).
- No versions, licences, install steps, prompts, benchmarks or output
  examples are shown for any entry.

## E. Fact Verification
- "15 free GitHub repos" is a creator claim, UNVERIFIED from accessible
  evidence: no repo URLs are shown, so existence, licence ("free"),
  maintenance and Claude Code compatibility of the skill packs could
  not be checked from the Reel. Well-known open-source tools in the
  list (yt-dlp, Whisper, Remotion) are real projects, but the Reel
  itself evidences none of this.
- Counts on cards (19 styles, 24 Three.js skills, 56 motion skills,
  611 curated skills, 1,000+ sites) are UNVERIFIED marketing figures
  with no source shown.
- Several entries may be near-duplicates or forks of each other (two
  FFmpeg skills, three motion-graphics entries); the Reel does not
  distinguish them beyond one line each.
- Nothing demonstrates output quality, render time, cost, or failure
  modes; a static infographic evidences a list, not a working workflow.
- Metrics at extraction (~167k plays, 1,313 likes, 134 comments) are
  point-in-time and will drift.

## F. Implementation Opportunities
- Use the pipeline map as a checklist for agent-made video (Cradlekin
  promos/tips, portfolio cuts): Whisper for captions, FFmpeg skills for
  trims/exports, Remotion/HyperFrames for templated code-rendered
  variants (end cards, tip cards) an agent can regenerate per episode.
- Treat skill packs as the reusable asset: a vetted FFmpeg or motion
  skill installed once beats re-prompting commands per video — but vet
  licence, maintenance and overlap before installing; the list gives
  names only, so each needs its own check.
- For the Reel library itself, yt-dlp/Whisper name the extraction stage
  this pipeline deliberately does not use for third-party Reels
  (accessible-content-only rule); keep that boundary.
- The numbered card + "Best for" format is a reusable specimen pattern
  for presenting tool menus to stakeholders.

#!/usr/bin/env python3
"""Reel Intelligence pipeline v2 — sequential stages:
audit | extract | normalise | patterns | validate | reports | all [--rebuild] [--only REEL_ID]
Context-aware extraction (section provenance, negation + alias guards),
evidence records with provenance, per-passage technology attribution,
genuine normalisation, existing + discovered pattern detection,
schema-enforcing validation. Deterministic, idempotent, stable IDs via
intelligence/taxonomy/id-registry.json. See INTELLIGENCE_RULES.md."""
TECHNIQUES = [
 ("3D","3d-rendering","Physically Based Rendering",["physically based","pbr","normal map","roughness map"],"Material/lighting model using surface maps so light responds plausibly to roughness and micro-geometry.","scene render","realistic surface response","medium","high"),
 ("3D","3d-rendering","Procedural Texture & Geometry Generation",["procedural noise","procedural texture","procedural geometry","procedural environment"],"Generate surface detail or geometry from noise/functions instead of hand-made assets.","scene setup","varied detail without asset files","medium","high"),
 ("3D","3d-rendering","Ambient Occlusion",["ambient occlusion"],"Darken crevices/contact areas to ground objects in the scene.","scene render","contact shading and depth","low","high"),
 ("3D","3d-rendering","HDRI Environment Lighting",["hdri"],"Light a scene from a high-dynamic-range environment image for coherent reflections and ambience.","scene render","coherent environmental light","low","high"),
 ("3D","3d-rendering","Soft Shadows",["soft shadow"],"Feathered shadow edges that read as natural light falloff.","scene render","natural grounding shadows","low","high"),
 ("3D","3d-rendering","Planar Reflections",["planar reflection"],"Mirror-like reflection of the scene across a flat surface such as water or glass.","scene render","mirrored surface reflection","medium","context-dependent"),
 ("3D","3d-rendering","Subsurface Scattering",["subsurface scattering"],"Light penetrating and scattering inside translucent material (snow, skin, wax).","scene render","translucent material glow","medium","context-dependent"),
 ("3D","3d-rendering","Volumetric Lighting & Atmosphere",["volumetric lighting","volumetric","atmosphere","fog"],"Visible light shafts/haze that give air depth.","scene render","atmospheric depth","medium","high"),
 ("3D","3d-rendering","GPU Particle Systems",["gpu particle","particles","particle portrait","particle system"],"Thousands of small elements simulated/rendered for spray, sparks, dust or portraits.","scene/event","dense dynamic detail","medium","high"),
 ("3D","3d-rendering","Bloom & Post-Processing Grade",["bloom","aces"],"Glow on highlights plus filmic tone mapping/grade as a final image pass.","final render pass","cinematic finished image","low","high"),
 ("3D","3d-rendering","Motion Blur",["motion blur"],"Directional blur on fast movement to sell speed.","fast motion","perceived velocity","low","high"),
 ("3D","3d-rendering","Caustics & Fresnel Effects",["caustics","fresnel"],"Light patterns through refractive surfaces and view-angle reflectivity.","scene render","water/glass realism","medium","context-dependent"),
 ("3D","3d-rendering","Image-to-3D Reconstruction",["image-to-3d","image into a 3d","turn any image into a 3d","tripo"],"Build a 3D model/scene from a reference image, checking the build against the picture.","image upload","editable 3D model","high","context-dependent"),
 ("3D","3d-rendering","Exploded Teardown View",["exploded view","teardown","exploded teardown"],"Separate a product/scene into parts along axes, then reassemble, to explain construction.","user scroll/click","part-by-part understanding","medium","high"),
 ("UX","design-ux","Magnetic Cursor Interaction",["magnetic cursor","magnetic snap","magnetic type","magnetic button"],"Interactive element is attracted toward the pointer, signalling clickability through proximity.","pointer proximity","element leans to cursor","low","high"),
 ("UX","design-ux","Cursor Trail & Pointer Effects",["cursor effect","dot trail","lag ring","gooey follow","click ripple","spotlight reveal"],"The pointer leaves trails/rings/ripples or reveals content, making pointing itself a designed surface.","pointer move/click","visible pointer feedback","low","context-dependent"),
 ("UX","design-ux","Animated Loading States",["loading animation","loading state","loader","skeleton sweep","skeleton screen"],"Designed waiting feedback (rings, skeletons, morphs) instead of a generic spinner.","async wait","perceived progress","low","high"),
 ("UX","design-ux","AI Thinking Indicators",["ai thinking","thinking indicator","token stream","pulse core"],"Wait-state animation specific to model processing, communicating that the AI is working.","model processing","legible AI wait","low","high"),
 ("UX","design-ux","Pull-to-Refresh Microinteraction",["pull-to-refresh"],"Refresh gesture modelled on a real pulling action (seatbelt, guitar string) for tactile delight.","pull gesture","refresh with physical metaphor","medium","context-dependent"),
 ("UX","design-ux","Animated Number Counters",["number animation","odometer","count up","animated number","delta badge"],"Metrics animate between values (odometer, flip, scramble) so change is felt, not just read.","value change","legible data transition","low","high"),
 ("UX","design-ux","Themed Toggle Switches",["toggle switch","toggle squash","themed toggle"],"Binary control rendered as a tiny themed world with a state-change story.","tap toggle","expressive on/off feedback","medium","context-dependent"),
 ("UX","design-ux","Physics-Based UI Motion",["spring physics","physics-based","spring","gravity","liquid distortion","gooey"],"Elements move with spring/gravity/fluid simulation so interfaces feel physical.","interaction","tactile, weighty motion","medium","high"),
 ("UX","design-ux","Scroll-Triggered Animation",["scroll-triggered","scroll effect","pour scroll","scroll animation","scrollcraft"],"Content animates as the user scrolls, pacing narrative reveal.","scroll position","progressive reveal","medium","high"),
 ("UX","design-ux","Dynamic Typography Transitions",["text animation","typography transition","typewriter","scramble decode","mask rise","word stagger"],"Headline text enters/changes through named motion treatments (typewriter, scramble, stagger).","content change","expressive text transition","low","high"),
 ("UX","design-ux","Typographic Treatment Menus",["type style","typographic treatment","halftone","blackletter","reeded glass"],"Same word rendered in many named type treatments; typography as a selectable style layer.","style selection","distinct type identity","medium","high"),
 ("UX","design-ux","Glassmorphism Navigation",["glassmorphism","glass sidebar","liquid glass"],"Translucent blurred panels for navigation/chrome, expanding from icons to full workspace.","hover/click","layered translucent navigation","low","context-dependent"),
 ("UX","design-ux","Drag-and-Drop Planning",["drag-and-drop","drag 4 leave","drag-and-drop leave"],"Direct manipulation of calendar/planner items with immediate outcome feedback.","drag item","visible plan outcome","medium","high"),
 ("UX","design-ux","Visual Product Builder With Live Price",["visual builder","live price","build your ice cream","live pricing"],"Configure a product visually layer-by-layer while price updates in real time.","option selection","configured product + price","medium","high"),
 ("UX","design-ux","State-Morphing Authentication Flow",["otp","padlock","locked → checking","unlocked"],"Auth states (locked/checking/unlocked) shown as one morphing object rather than separate screens.","code entry","legible auth state","medium","high"),
 ("UX","design-ux","Skeuomorphic Delight Microinteractions",["skeuomorphic","receipt print","tear receipt","micro-animation"],"Real-world object metaphors (receipt tear, light switch) as shareable interface moments.","user action","delightful physical feedback","medium","context-dependent"),
 ("UX","design-ux","Progressive Disclosure & One-Action Screens",["progressive disclosure","one action per page","don't make people think"],"Reveal complexity gradually; one primary action per screen to reduce cognitive load.","screen flow","lower decision friction","low","high"),
 ("UX","design-ux","Accent Discipline (60-30-10)",["60-30-10","highlighter rule","one accent"],"Reserve a single accent colour for interactive elements within a 60-30-10 palette.","design system","scannable click targets","low","high"),
 ("UX","design-ux","Before/After Comparison Divider",["before/after divider","before/after hero","before/after comparison","comparison divider"],"Draggable divider comparing two states of an image/hero in place.","drag divider","direct visual comparison","low","high"),
 ("UX","design-ux","Interactive 404 / Living Error Pages",["404 page","living ui","water physics","sank"],"Error page as a playful simulated environment (water, fish, shake) instead of a dead end.","error state","memorable recovery moment","high","context-dependent"),
 ("UX","design-ux","Dashboard Data Visualisation Patterns",["dashboard ui","dashboard design","dashboard animation","data visualisation","data visualization","kpi","chart selection"],"KPI cards, charts and tables composed for at-a-glance operational reading.","data load","scannable metrics","medium","high"),
 ("UX","design-ux","Themed Ambient Dashboards",["theme shifts","cozy planner","life planner","habit"],"Planner/dashboard whose theme/world changes with time of day or season to sustain habit use.","time/context change","ambient personal dashboard","medium","context-dependent"),
 ("UX","design-ux","Mascot-Led Onboarding",["mascot","onboarding"],"Animated character with poses/speech bubbles guiding first-run experience.","first run","friendly guided onboarding","medium","high"),
 ("UX","design-ux","Reference-Driven Design Generation",["mobbin","design references","reference screens","screen design"],"Ground AI design generation in shipped-app reference screens to avoid generic output.","design prompt","non-generic UI output","medium","high"),
 ("ANIM","animation-motion","Code-Rendered Animation (No Video Model)",["code-drawn","code animation","code-animated","rendered frame-by-frame","no video model","animation styles, all code"],"Animation generated as code (Canvas/SVG/three.js/Remotion) and rendered, instead of a video model.","prompt/script","deterministic animated video","medium","high"),
 ("ANIM","animation-motion","Style-Menu Specimen Grids",["specimen grid","style menu","named styles","ways to"],"Present N named variants of one thing in a numbered grid so style becomes a selectable menu.","comparison","named, reusable style options","low","high"),
 ("ANIM","animation-motion","Frame-Rate as Style Identity",["frame rate","fps","12fps","8fps","24fps"],"Deliberate frame rate (8/12/16/24fps) as part of an animation style's identity.","style selection","recognisable motion character","medium","context-dependent"),
 ("ANIM","animation-motion","Voiceover-Synced Animation",["voiceover sync","voiceover-synced","srt","word-level transcript"],"Animation timed to narration via transcript/SRT timestamps.","narration track","synced explainer video","medium","high"),
 ("ANIM","animation-motion","Storyboard-First Video Production",["storyboard","scene plan","numbered storyboard"],"Approve a numbered storyboard/scene plan before building, then add sound last.","production start","controlled video build","medium","high"),
 ("ANIM","animation-motion","Reference-Frame Style Extraction",["frame-by-frame","reference videos","style bible","measure 20","analyse 14","analyzing 14","32,000 frames"],"Measure reference videos frame-by-frame to extract a reusable style bible/skill.","reference set","reproducible style system","high","high"),
 ("ANIM","animation-motion","Sound Design for Motion Graphics",["sound effects","sfx","sound design","earshot"],"Add designed SFX/music so motion graphics feel finished; tooling to source licensed sounds.","edit stage","audible motion feedback","medium","high"),
 ("AI","ai-coding","Named-Technique Prompting",["named technique","twelve words","12 words","specific prompt","vague vs specific","forbidden words","say these"],"Replace vague quality adjectives with named, checkable techniques in prompts.","prompt writing","concrete generated output","low","high"),
 ("AI","ai-coding","Skill Files as Reusable Workflows",["skill file","claude skill","skills","skill.md","design.md","landing-page-design"],"Package instructions/design rules into reusable skill/style files the agent loads per task.","task start","consistent agent behaviour","medium","high"),
 ("AI","ai-coding","Anti-Slop Design Audits",["ai slop","unslop","anti-ai-slop","hallmark","average ideas","antialgorithm"],"Audit generated design/ideas for generic AI tells and force a less obvious direction.","review stage","distinctive output","medium","high"),
 ("AI","ai-coding","Harness & Prompt Auditing",["harness","prompt-audit","claude.md","bloated prompt"],"Audit agent configuration (prompts, skills, hooks) to remove bloat and ritual rules.","config review","leaner, cheaper agent runs","medium","high"),
 ("AI","ai-coding","Model Routing by Task Difficulty",["model routing","advisor","opus as","sonnet as the main","haiku for"],"Route everyday work to cheaper/faster models, escalating hard calls to stronger models.","task execution","lower cost, kept quality","medium","high"),
 ("AI","ai-coding","Maker/Checker Agent Patterns",["maker/checker","blind review","council","chairman","adversarial"],"Separate generation from adversarial review (council/personas) to counter sycophancy/errors.","decision point","checked output","medium","high"),
 ("AI","ai-coding","Agent Observability & Permission Gates",["observability","permission gate","flightdeck","swimlane"],"Live pane showing model, cost, context, subagents and permission checks during agent runs.","agent run","visible, controllable agents","high","context-dependent"),
 ("AI","ai-coding","MCP Tool Integration",["mcp","connector","connectors"],"Connect agents to external tools/data via MCP servers/connectors instead of bespoke code.","setup","agent access to tools/data","medium","high"),
 ("AI","ai-coding","Web Performance Optimisation Checklist",["performance fixes","skeleton screens","webp","redis","n+1","virtualisation","cdn"],"Systematic speed fixes: caching, image formats, pagination, indexes, streaming, monitoring.","slow app","faster product","medium","high"),
 ("AI","ai-coding","Pre-Launch Legal/Compliance Checklist",["legal checklist","compliance","policies, consent","get sued"],"Prompt-driven check of policies, consent, tracking, accessibility, claims before launch.","pre-launch","reduced legal exposure","low","high"),
 ("AG","ai-agents","Browser-Using Agents",["browser agent","chrome connector","submit requests","playwright"],"Agent operates a real browser to complete multi-step web tasks (forms, opt-outs).","task instruction","completed web workflow","high","context-dependent"),
 ("AG","ai-agents","Scheduled Recurring Agent Routines",["weekly","routine","recheck","scheduled"],"Agent re-runs a task on a schedule and resubmits/reports changes.","schedule","maintained outcome over time","medium","high"),
 ("AG","ai-agents","Human-in-the-Loop Approval Gates",["human-approved","nothing posts without","you hit post","approval"],"Agent drafts/prepares; human approves before anything external happens.","external action","safe automation","low","high"),
 ("AG","ai-agents","Persistent Interactive Tool Sessions",["tmux","persistent","interactive tools"],"Keep interactive tools alive in persistent sessions the agent can drive over time.","long task","stateful tool use","high","context-dependent"),
 ("AG","ai-agents","Knowledge Extraction Into Skills",["knowledge extraction","turn lessons","extraction prompt","self-checking skill"],"Convert source material (videos/docs) into step-by-step, self-checking agent skills.","source material","repeatable agent workflow","medium","high"),
 ("AG","ai-agents","Guardrails & Safety Limits for Agents",["guardrail","safety","permissions"],"Explicit limits, permission checks and default-off risky capabilities for autonomous agents.","agent setup","bounded autonomy","medium","high"),
 ("MK","marketing-content","Comment-Gated Lead Magnets",["comment-gated","lead magnet","commenting","comment '","comment \""],"Gate prompts/resources behind a keyword comment to drive engagement and capture leads.","post publish","comments + lead capture","low","high"),
 ("MK","marketing-content","Human-Voice / Anti-AI-Writing Editing",["humanizer","human-voice","ai writing","writing tells","watermark"],"Remove AI-writing tells using documented style signals so text reads human.","draft text","natural-sounding copy","low","high"),
 ("MK","marketing-content","Hook-First Short-Form Structure",["opening hook","hook-first","hook →"],"Open with a sharp hook/problem, demonstrate named levers, close with CTA.","video start","retained attention","low","high"),
 ("MK","marketing-content","Interactive Proposal Flipbooks",["flipbook","flipsnack","proposal"],"Turn PDF proposals into trackable interactive flipbooks with embedded media/forms.","send proposal","measured client engagement","low","context-dependent"),
 ("MK","marketing-content","Prompt Libraries With Previews",["prompt library","prompt motion","gallery of","previews first"],"Curated prompt galleries organised by use case with result previews before spending tokens.","browsing","faster style selection","low","high"),
 ("MK","marketing-content","Faceless Documentary/Explainer Pipelines",["documentary","faceless","explainer video","master prompt"],"End-to-end pipeline: research, script, voiceover, code visuals, assembly for faceless channels.","topic input","finished explainer video","high","context-dependent"),
 ("OT","other","Gesture & Edge Controls",["trackpad","gesture","hold a key","accelerometer","shake"],"Device edges/gestures/shake as controls beyond the standard pointer/tap surface.","gesture","novel input channel","medium","context-dependent"),
 ("OT","other","Desktop Companion Characters",["desk buddy","desktop companion","desk-setup"],"Animated character living on the desktop prompting breaks/focus.","idle time","ambient wellness nudges","medium","context-dependent"),
 ("OT","other","One-Platform Bundled Deployment",["amplify","hosting +","one-click rollback","framework auto-detection"],"Hosting, database, auth and API bundled with GitHub deploy and rollback.","deploy","shipped app with less glue","medium","high"),
]
TECH_WORDS = ["three.js","webgl","glsl","gsap","framer motion","react three fiber","canvas","css","react","next.js","remotion","blender","lottie","rive","spline","lenis","anime.js","pixijs","p5.js","babylon.js","shadcn","tailwind","expo","swiftui","whisper","ffmpeg","yt-dlp","elevenlabs","higgsfield","figma","postgresql","supabase","vercel","aws amplify","playwright","firecrawl","perplexity","posthog","composio","apify","suno","lovart","gemini","chatgpt","claude code","claude"]

PATTERN_DEFS=[
 ("UX","Stateful Interaction Design","design-ux","Interfaces communicate changes in interaction, processing and content state through visual/motion feedback.",["Animated Loading States","AI Thinking Indicators","Animated Number Counters","State-Morphing Authentication Flow","Themed Toggle Switches"],["Different triggers (wait, value change, auth)","Different feedback channels (motion, number, object morph)"]),
 ("UX","Pointer as Designed Surface","design-ux","The cursor/pointer is treated as a designed feedback surface, not a default arrow.",["Magnetic Cursor Interaction","Cursor Trail & Pointer Effects","Physics-Based UI Motion"],["Attraction vs trail vs physics response"]),
 ("UX","Named-Menu Specimen Design","design-ux","Presenting N named variants in a grid turns taste into a selectable, promptable menu.",["Style-Menu Specimen Grids","Typographic Treatment Menus","Dynamic Typography Transitions"],["Menus of motion vs type vs loading variants"]),
 ("UX","Physical Metaphor Interfaces","design-ux","Real-world object metaphors (receipts, seatbelts, toggles, water) make digital actions tactile and shareable.",["Skeuomorphic Delight Microinteractions","Pull-to-Refresh Microinteraction","Themed Toggle Switches","Interactive 404 / Living Error Pages"],["Metaphor as delight vs as core gesture"]),
 ("3D","Layered Realism Stack","3d-rendering","Visual realism is built in ordered layers: surface, lighting, atmosphere, motion, grade — named one by one.",["Physically Based Rendering","Procedural Texture & Geometry Generation","Ambient Occlusion","HDRI Environment Lighting","Volumetric Lighting & Atmosphere","Bloom & Post-Processing Grade"],["Different renderers (three.js vs Blender)","Different layer subsets per scene"]),
 ("AI","Specificity Over Adjectives","ai-coding","Naming concrete techniques/checklists beats vague quality words when prompting AI systems.",["Named-Technique Prompting","Anti-Slop Design Audits","Pre-Launch Legal/Compliance Checklist"],["Prompt-time specificity vs review-time audit"]),
 ("AI","Skills as Portable Expertise","ai-coding","Reusable skill/style files package expertise so agents behave consistently across tasks and tools.",["Skill Files as Reusable Workflows","Knowledge Extraction Into Skills","Reference-Frame Style Extraction"],["Hand-written rules vs extracted-from-examples skills"]),
 ("AI","Checked Autonomy","ai-agents","Agents act, but humans/adversarial reviewers gate external or consequential actions.",["Human-in-the-Loop Approval Gates","Maker/Checker Agent Patterns","Guardrails & Safety Limits for Agents","Agent Observability & Permission Gates"],["Human gate vs model-vs-model review vs hard limits"]),
 ("ANIM","Code as Animation Medium","animation-motion","Animation is written as deterministic code and rendered, replacing video-model generation.",["Code-Rendered Animation (No Video Model)","Voiceover-Synced Animation","Storyboard-First Video Production"],["UI motion vs explainer/documentary video"]),
 ("ANIM","Style as Swappable Layer","animation-motion","One scene/character, many named styles: style is a promptable layer independent of content.",["Style-Menu Specimen Grids","Frame-Rate as Style Identity","Reference-Frame Style Extraction"],["2D styles vs folk-art styles vs 3D styles"]),
 ("MK","Comment-Gated Distribution","marketing-content","Keyword comments gate resources, converting content views into engagement and leads.",["Comment-Gated Lead Magnets","Prompt Libraries With Previews"],["Gated prompts vs gated tools/guides"]),
 ("MK","Humanising AI Output","marketing-content","Systematically removing AI tells (writing, design, video) so output reads handmade/human.",["Human-Voice / Anti-AI-Writing Editing","Anti-Slop Design Audits"],["Text tells vs visual tells"]),
 ("UX","Ambient Personal Dashboards","design-ux","Habit/life dashboards use theme, world and gentle gamification to sustain daily return.",["Themed Ambient Dashboards","Dashboard Data Visualisation Patterns"],["Cozy themed vs operational KPI dashboards"]),
 ("AI","Reference-Grounded Generation","ai-coding","Grounding generation in real references (screens, frames, sites) prevents generic AI output.",["Reference-Driven Design Generation","Reference-Frame Style Extraction","Skill Files as Reusable Workflows"],["Design references vs motion references"]),
 ("AG","Agents With Real Tools","ai-agents","Agents become useful when connected to browsers, scrapers, analytics and app APIs via MCP/connectors.",["MCP Tool Integration","Browser-Using Agents","Persistent Interactive Tool Sessions"],["Read-only data tools vs acting browser tools"]),
 ("OT","Speculative Pattern: Desktop Companions Everywhere","other","Animated companions spreading across desktop/app surfaces.",["Desktop Companion Characters"],["Only one strong source cluster; kept as rejected candidate if evidence thin"]),
]


# ---- v2: context-aware extraction, genuine normalisation, discovery, validation ----
import argparse, collections, datetime, json, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTEL = os.path.join(ROOT, "intelligence")
DOMAIN_DIR = {d: d for d in ["design-ux","animation-motion","3d-rendering","ai-coding","ai-agents","marketing-content","other"]}
PATTERN_DIR = {"design-ux":"interaction-patterns","3d-rendering":"visual-design-patterns","animation-motion":"animation-patterns","ai-coding":"engineering-patterns","ai-agents":"engineering-patterns","marketing-content":"emerging-patterns","other":"emerging-patterns"}
EVIDENCE_RANK = {"unknown":0,"mentioned":1,"inferred":2,"demonstrated":3}

# Alias curation v2: remove generic/analyst-template aliases, add recall variants.
ALIAS_REMOVE = {
 "Style-Menu Specimen Grids":{"ways to"},
 "Hook-First Short-Form Structure":{"hook →","opening hook"},
 "Human-in-the-Loop Approval Gates":{"approval"},
 "Persistent Interactive Tool Sessions":{"persistent"},
 "Themed Ambient Dashboards":{"habit"},
 "Interactive Proposal Flipbooks":{"proposal"},
 "Skeuomorphic Delight Microinteractions":{"micro-animation"},
 "Pre-Launch Legal/Compliance Checklist":{"compliance"},
 "Glassmorphism Navigation":set(),
}
ALIAS_ADD = {
 "Style-Menu Specimen Grids":["animation styles","style sampler","numbered grid","named variants"],
 "Hook-First Short-Form Structure":["hook-first","hook first","sharp hook","hook structure"],
 "Human-in-the-Loop Approval Gates":["approval gate","human approval","approve before","storyboard approval","approval gates"],
 "Persistent Interactive Tool Sessions":["persistent session","tmux session","interactive session"],
 "Guardrails & Safety Limits for Agents":["guardrails"],
 "Comment-Gated Lead Magnets":["__comment_gate__"],
 "Dashboard Data Visualisation Patterns":["dashboards"],
 "Skill Files as Reusable Workflows":["skill file","agent skill"],
 "Animated Loading States":["loaders","loading animations"],
 "Soft Shadows":["soft shadows"],
 "Themed Toggle Switches":["toggle switches","toggles"],
}
# Generic aliases require a domain term in the same sentence (context guard).
ALIAS_GUARDS = {
 "spring":r"physics|easing|animation|motion|ui|parameters|bounce|elastic",
 "fog":r"volumetric|haze|atmospher|depth|render",
 "volumetric":r"light|fog|atmospher|haze|shaft|render",
 "glassmorphism":r"sidebar|panel|chrome|navigation|interface|\bui\b|\bnav\b",
 "one accent":r"60-30-10|highlighter|interactive|click|palette|accent col",
 "drag-and-drop":r"planning|calendar|schedule|leave|task|planner|kanban|board",
 "drag-and-drop leave":r"planning|calendar|schedule|leave|task|planner|kanban|board",
 "atmosphere":r"volumetric|fog|haze|light|render|scene|depth",
 "particles":r"system|gpu|simulat|render|spray|sparks|portrait|effect|canvas|generative|orbiting|trail",
 "skills":r"claude|agent|skill file|\.md|install|repo|workflow|pack",
 "weekly":r"agent|recheck|resubmit|cron|routine|scheduled|automat|run",
 "routine":r"agent|recheck|resubmit|cron|scheduled|automat|weekly",
 "scheduled":r"agent|routine|recheck|task|run|cron",
 "safety":r"agent|tool|guardrail|limit|destructive|scope|approval|permission",
 "permissions":r"agent|tool|gate|scope|approval|destructive|auto-mode",
 "connector":r"mcp|server|mobbin|higgsfield|apify|composio|chrome|elevenlabs",
 "connectors":r"mcp|server|tool|agent",
 "harness":r"audit|claude\.md|prompt|hooks|config",
 "advisor":r"opus|sonnet|haiku|model|routing|cheaper|stronger",
 "documentary":r"pipeline|skill|channel|faceless|explainer|full documentary",
 "gesture":r"trackpad|edge|shake|accelerometer|control|input|pull|hold",
 "loader":r"loading|animation|specimen|state|progress|spinner",
 "loaders":r"loading|animation|specimen|state|progress|spinner",
 "kpi":r"dashboard|chart|metric|card|overview",
 "bloom":r"glow|emissive|tone|aces|render|highlight|post",
 "amplify":r"aws|hosting|deploy|backend",
 "onboarding":r"mascot|character|guide|animated|first-run|first run",
 "mascot":r"onboarding|guide|character|poses|speech|assistant",
 "teardown":r"exploded|3d|parts|assembly|product|animated teardown",
 "gravity":r"physics|ui|switch|simulation|fall|motion|interface",
 "gooey":r"cursor|follow|ui|motion|distortion|blob",
 "liquid glass":r"sidebar|panel|chrome|navigation|interface|\bui\b|\bnav\b",
 "halftone":r"type|typograph|word|font|letter",
 "blackletter":r"type|typograph|word|font|letter",
 "reeded glass":r"type|typograph|word|font|letter",
 "observability":r"agent|subagent|permission|flightdeck|run",
 "ai slop":r"audit|fix|unslop|hallmark|skill|detect|remove",
 "hallmark":r"audit|slop|skill|design",
 "commenting":r"comment[- ]?(keyword|gate|cta)|lead|dm|link",
 "fps":r"style|identity|frame rate|8|12|16|24|per style",
 "frame rate":r"style|identity|art direction|fps|per style",
 "frame-by-frame":r"reference|measure|analy|breakdown|style bible",
 "screen design":r"reference|mobbin|shipped|generation|ground",
 "design references":r"mobbin|shipped|generation|ground|screen",
 "micro-animation":r"skeuomorphic|receipt|metaphor",
 "proposal":r"flipbook|flipsnack|interactive",
 "habit":r"planner|dashboard|theme|daily return|tracker",
 "approval":r"gate|human|before|storyboard|post",
 "persistent":r"tmux|session|interactive|tool",
 "ways to":r"specimen|named|grid|styles",
 "compliance":r"checklist|legal|policies|consent|pre-launch",
}
NEGATORS = re.compile(r"\b(no|not|never|without|unknown|isn't|doesn't|does not|do not|is not|are not|no longer|absence of|missing|rather than|instead of)\b[^.;:]{0,60}$")
CAVEAT = re.compile(r"no frame|not returned by the connector|connector-returned|cannot be determined|limited extraction|caption[- ]only|no captions|not frame-by-frame|inferred from caption", re.I)
TECH_ALIASES = {"threejs":"three.js","claude-code":"claude code","framer-motion":"framer motion","nextjs":"next.js","react-three-fiber":"react three fiber"}
EXTRA_TECH = ["codex","mobbin","python","svg","swift","motion.dev","claude"]
ALL_TECH = sorted(set(TECH_WORDS+EXTRA_TECH), key=len, reverse=True)

def load_index():
    return json.load(open(os.path.join(ROOT,"index.json")))["reels"]
def slug(s): return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")
def write_json(p,obj):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    with open(p,"w") as f: json.dump(obj,f,indent=2,ensure_ascii=False,sort_keys=False); f.write("\n")
def write_text(p,s):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    with open(p,"w") as f: f.write(s)
def read_json(p,default=None):
    return json.load(open(p)) if os.path.exists(p) else default

def technique_defs():
    defs=[]
    for prefix,domain,name,aliases,desc,trigger,output,complexity,reuse in TECHNIQUES:
        al=[a for a in aliases if a not in ALIAS_REMOVE.get(name,set())]
        for a in ALIAS_ADD.get(name,[]):
            if a not in al: al.append(a)
        defs.append({"prefix":prefix,"domain":domain,"name":name,"aliases":al,"description":desc,
                     "trigger":trigger,"output":output,"complexity":complexity,"reusability":reuse})
    return defs

def id_registry():
    """Stable name->ID registry; seeded from existing taxonomy, never renumbered."""
    p=os.path.join(INTEL,"taxonomy/id-registry.json")
    reg=read_json(p)
    if reg: return reg
    reg={"techniques":{},"patterns":{}}
    for t in read_json(os.path.join(INTEL,"taxonomy/techniques.json"),{"techniques":[]})["techniques"]:
        reg["techniques"][t["name"]]=t["id"]
    for pat in read_json(os.path.join(INTEL,"taxonomy/patterns.json"),{"patterns":[]})["patterns"]:
        reg["patterns"][pat["name"]]=pat["id"]
    # seed any definition not yet registered, in definition order (v1 IDs)
    counters=collections.Counter()
    for d in technique_defs():
        counters[d["prefix"]]+=1
        reg["techniques"].setdefault(d["name"],f"TECH-{d['prefix']}-{counters[d['prefix']]:03d}")
    counters=collections.Counter()
    for prefix,name,*_ in PATTERN_DEFS:
        if name in reg["patterns"]: counters[prefix]+=1
    for prefix,name,*_ in PATTERN_DEFS:
        if name not in reg["patterns"]:
            counters[prefix]+=1
            reg["patterns"][name]=f"PATTERN-{prefix}-{counters[prefix]:03d}"
    write_json(p,reg)
    return reg

def next_id(reg,kind,prefix):
    nums=[int(v.rsplit("-",1)[1]) for v in reg[kind].values() if v.startswith(f"{'TECH' if kind=='techniques' else 'PATTERN'}-{prefix}-")]
    return f"{'TECH' if kind=='techniques' else 'PATTERN'}-{prefix}-{(max(nums)+1) if nums else 1:03d}"

def sentences(text):
    # split keeping rough sentence/bullet units
    parts=re.split(r"(?<=[.!?])\s+|\n+",text)
    return [p.strip() for p in parts if p.strip()]

def alias_pattern(alias):
    if alias=="__comment_gate__":
        return re.compile(r"comment(?:ing)?\s+(?:keyword\s+)?(?:['\"][A-Za-z]+['\"]|[A-Z]{3,})\b|comment[- ]keyword|comment[- ]gated|comment for (?:the|a|prompts|link)",re.I)
    return re.compile(r"(?<![a-z0-9])"+re.escape(alias)+r"(?:s|es)?(?![a-z0-9])",re.I)

def find_evidence(rid,entry,defs):
    """Context-aware evidence per technique for one reel. §E/§F excluded."""
    base=os.path.join(ROOT,"reels",rid)
    sources=[]  # (source_file, section, text, base_evidence)
    ap=os.path.join(base,"analysis.md")
    if os.path.exists(ap):
        text=open(ap,encoding="utf-8",errors="replace").read()
        sections=re.split(r"\n##\s+",text)
        for sec in sections:
            head=sec[:40].lower()
            if head.startswith("e.") or head.startswith("f.") or "fact verification" in head or "implementation opportunities" in head:
                continue
            if sec.startswith("# "):  # title + summary before §A
                body="\n".join(sec.splitlines()[1:])
                sources.append(("analysis.md","summary",body,"mentioned"))
            elif head.startswith("d.") or "technical breakdown" in head or "technical details" in head:
                sources.append(("analysis.md","D-technical",sec,"demonstrated"))
            elif head.startswith("b.") or "key takeaways" in head:
                sources.append(("analysis.md","B-takeaways",sec,"inferred"))
            elif head.startswith("a.") or head.startswith("c."):
                sources.append(("analysis.md",head[:1].upper(),sec,"mentioned"))
            else:
                sources.append(("analysis.md","other",sec,"inferred"))
    vp=os.path.join(base,"visual_analysis.md")
    if os.path.exists(vp):
        lines=[l for l in open(vp,encoding="utf-8",errors="replace").read().splitlines()
               if not l.startswith("# ") and not CAVEAT.search(l)]
        sources.append(("visual_analysis.md","visual","\n".join(lines),"demonstrated"))
    tp=os.path.join(base,"transcript.md")
    if os.path.exists(tp):
        t="\n".join(l for l in open(tp,encoding="utf-8",errors="replace").read().splitlines() if not l.startswith("# "))
        if "no speech detected" not in t.lower():
            sources.append(("transcript.md","transcript",t,"mentioned"))
    sources.append(("index.json","metadata",entry.get("title","")+". "+entry.get("summary","")+". "+" ".join(entry.get("tags",[])),"mentioned"))
    # pre-split sentences with provenance
    units=[]
    for sf,sec,text,base_ev in sources:
        for s in sentences(text):
            if len(s)>12: units.append((sf,sec,s,base_ev))
    results={}
    for d in defs:
        ev=[]
        for alias in d["aliases"]:
            pat=alias_pattern(alias); guard=ALIAS_GUARDS.get(alias)
            for sf,sec,sent,base_ev in units:
                low=sent.lower()
                m=pat.search(low)
                if not m: continue
                if NEGATORS.search(low[:m.start()]): continue
                if alias in ("connector","connectors") and re.search(r"(returned by|per|via) the connectors?|connectors?[- ]returned|connectors? on_screen|by connectors?\b",low): continue  # analyst-meta reference to the extraction connector, not MCP integration
                if guard:
                    # glass-style aliases need navigation context near the hit,
                    # not anywhere in a long style-list sentence
                    if alias in ("glassmorphism","liquid glass"):
                        # same clause only: a nav/UI word in a neighbouring
                        # style-list item does not make this navigation
                        hay=low[low.rfind(";",0,m.start())+1:low.find(";",m.end()) if ";" in low[m.end():] else len(low)]
                    else:
                        hay=low
                    if not re.search(guard,hay): continue
                ev_type=base_ev
                if ev_type=="mentioned" and re.search(r"\b(show|shows|demonstrat|toggle|render|built|uses|using|implement|named|list|grid|menu)\b",low):
                    ev_type="inferred"
                techs=[]
                window=low[max(0,m.start()-80):m.end()+80]
                for t in ALL_TECH:
                    if re.search(r"(?<![a-z0-9])"+re.escape(t)+r"(?![a-z0-9])",window):
                        canon=TECH_ALIASES.get(t,t)
                        if canon not in techs: techs.append(canon)
                if "claude code" in techs and "claude" in techs: techs.remove("claude")
                ev.append({"alias":alias,"source_file":sf,"section":sec,"evidence_type":ev_type,
                           "context":sent[:280],"technologies":sorted(techs)})
                break  # one occurrence per alias per reel is enough provenance
        if ev:
            ev.sort(key=lambda e:-EVIDENCE_RANK[e["evidence_type"]])
            results[d["name"]]={"evidence":ev[:4],
                "best_evidence":ev[0]["evidence_type"],
                "technologies":sorted({t for e in ev for t in e["technologies"]})}
    return results

# ---- v2.2: alias confidence floor + saturation flag (2026-12-29 audit) ----
# An extraction enters raw only on: exact technique name, OR >=2 distinct
# aliases evidenced in >=2 distinct contexts (independent hits), OR one
# specific multiword/hyphenated alias with demonstrated/inferred evidence,
# OR one canonical single-token identifier (acronym / structured signal).
# Everything else (generic single-word alias hits, mentioned-only phrases)
# is demoted to pending-review extractions: preserved with provenance,
# never counted in techniques/patterns until a human promotes it.
CANONICAL_SINGLE_ALIASES={"mcp","hdri","pbr","__comment_gate__"}
SATURATED_TECHNIQUES={"Style-Menu Specimen Grids","Comment-Gated Lead Magnets"}
def alias_floor(name,evidence):
    """Return (passes, reason) for one candidate extraction."""
    if any(name.lower() in e["context"].lower() for e in evidence):
        return True,"exact technique name"
    aliases={e["alias"] for e in evidence}
    contexts={e["context"] for e in evidence}
    if len(aliases)>=2 and len(contexts)>=2:
        return True,"two independent alias hits"
    if aliases & CANONICAL_SINGLE_ALIASES:
        return True,"canonical single-token identifier"
    for e in evidence:
        if (" " in e["alias"] or "-" in e["alias"]) and e["evidence_type"] in ("demonstrated","inferred"):
            return True,"specific multiword alias with demonstrated/inferred evidence"
    return False,"below alias confidence floor: single generic/mentioned-only alias hit; demoted to pending-review"
def is_saturated(technique_names):
    names=set(technique_names)
    return "Style-Menu Specimen Grids" in names and names<=SATURATED_TECHNIQUES

def extract(only=None):
    reels=load_index(); defs=technique_defs(); reg=id_registry()
    raw_path=os.path.join(INTEL,"reports/extraction/raw-extractions.json")
    man_path=os.path.join(INTEL,"reports/extraction/processing-manifest.json")
    pend_path=os.path.join(INTEL,"reports/extraction/pending-review-extractions.json")
    existing_raw=read_json(raw_path,{"raw_extractions":[]})["raw_extractions"] if only else []
    existing_pend=read_json(pend_path,{"pending_review_extractions":[]})["pending_review_extractions"] if only else []
    existing_man=read_json(man_path,{"reels":[]})["reels"] if only else []
    raw=[r for r in existing_raw if r["reel_id"]!=only] if only else []
    pending_ex=[r for r in existing_pend if r["reel_id"]!=only] if only else []
    manifest=[m for m in existing_man if m["reel_id"]!=only] if only else []
    targets=[r for r in reels if not only or r["reel_id"]==only]
    if only and not targets: raise SystemExit(f"unknown reel id: {only}")
    for r in targets:
        rid=r["reel_id"]; found=find_evidence(rid,r,defs); tids=[]; pend_tids=[]; raw_names=[]
        for name,res in sorted(found.items()):
            tid=reg["techniques"][name]
            passes,reason=alias_floor(name,res["evidence"])
            rec={"reel_id":rid,"technique_id":tid,"technique_name":name,
                        "matched_aliases":sorted({e["alias"] for e in res["evidence"]}),
                        "evidence_type":res["best_evidence"],"evidence":res["evidence"],
                        "technologies":res["technologies"],"alias_floor":reason}
            if passes:
                tids.append(tid); raw_names.append(name); raw.append(rec)
            else:
                pend_tids.append(tid)
                pending_ex.append({**rec,"status":"pending-review"})
        analysis=""
        ap=os.path.join(ROOT,"reels",rid,"analysis.md")
        if os.path.exists(ap): analysis=open(ap,errors="replace").read()
        incomplete=bool(not analysis or re.search(r"limited extraction|caption[- ]only|no captions",r.get("summary","")+" "+analysis,re.I))
        manifest.append({"reel_id":rid,"category":r["category"],
                         "status":"needs-review" if incomplete else ("extracted" if tids else "no-techniques"),
                         "techniques":sorted(tids),"pending_review_techniques":sorted(pend_tids),
                         "saturated_formula":is_saturated(raw_names),
                         "incomplete_source":incomplete})
    raw.sort(key=lambda x:(x["reel_id"],x["technique_id"]))
    pending_ex.sort(key=lambda x:(x["reel_id"],x["technique_id"]))
    order={r["reel_id"]:i for i,r in enumerate(reels)}
    manifest.sort(key=lambda m:order.get(m["reel_id"],9999))
    write_json(raw_path,{"count":len(raw),"raw_extractions":raw})
    write_json(pend_path,{"count":len(pending_ex),"pending_review_extractions":pending_ex})
    write_json(man_path,{"reels":manifest})
    saturated=[m["reel_id"] for m in manifest if m.get("saturated_formula") and (not only or m["reel_id"]==only)]
    print(f"extract: reels={len(targets)} raw_total={len(raw)} pending_review_extractions={len(pending_ex)}"
          + (f" saturated-formula={saturated}" if saturated else ""))
    return raw,manifest

def confidence_for(evidence_types,source_count):
    if not evidence_types: return 0,"no surviving evidence after context guards; flagged for review"
    best=max(evidence_types,key=lambda e:EVIDENCE_RANK[e])
    base={"demonstrated":78,"inferred":62,"mentioned":48,"unknown":30}[best]
    share=evidence_types.count("demonstrated")/len(evidence_types)
    mentioned_share=evidence_types.count("mentioned")/len(evidence_types)
    score=base+round(share*10)+min(5,round(math.log2(max(1,source_count))))-round(mentioned_share*8)
    score=max(5,min(95,score))
    reason=(f"best evidence {best}; {evidence_types.count('demonstrated')}/{len(evidence_types)} sources demonstrated, "
            f"{evidence_types.count('mentioned')} mentioned-only; {source_count} source clusters (capped per source cluster)")
    return score,reason


# ---- v2.1.1: source independence (conservative semantics) ----
# Canonical terminology (single definitions, used everywhere):
#   creator        = normalised handle; counted as unique_creators.
#   content family = reels unioned on recorded similarity reasons
#                    (content_family / unique_content_families).
#   source cluster = connected component over same known creator OR same
#                    content family; unknown-creator reels form no cluster.
#                    Counted ONLY via source_clusters() below — the summary,
#                    technique metrics, pattern recurrence and core metrics
#                    all call that one function. (Legacy names
#                    source_clusters / core_source_clusters /
#                    core_source_clusters / creator_cluster were retired:
#                    the summary previously counted known creators while
#                    pattern metrics counted creator-or-family components.)
# Classifications: confirmed-independent is NEVER auto-assigned — absence of
# detected similarity is not proof of independence. It is granted only by an
# explicit human approval record in taxonomy/independence-approvals.json.
# Auto-assigned states: not-detected-as-related | likely-related |
# unknown-independence.
INDEPENDENCE_STATES=("confirmed-independent","not-detected-as-related","likely-related","unknown-independence")
APPROVALS_PATH=os.path.join(INTEL,"taxonomy/independence-approvals.json")
def load_independence_approvals(path=None):
    return read_json(path or APPROVALS_PATH,{"approvals":[]})
APPROVAL_FIELDS=("approval_id","scope","decision","approver","reason","evidence","date","previous_decision")
def _is_real_date(value):
    """True only for a YYYY-MM-DD string naming an actual calendar date
    (2026-02-30 matches the shape but is not a date)."""
    if not isinstance(value,str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}",value): return False
    try: datetime.date(int(value[0:4]),int(value[5:7]),int(value[8:10]))
    except ValueError: return False
    return True
def validate_approval_record(rec,known_reels=None):
    """Auditable human-confirmed independence: every field required.
    Structural rules mirror schemas/independence-approval.schema.json exactly
    (pipeline validation enforces both and hard-fails if they disagree);
    known_reels adds the referential check a schema cannot express."""
    errs=[]
    if not isinstance(rec,dict): return ["approval record is not an object"]
    for f in APPROVAL_FIELDS:
        if f not in rec: errs.append(f"approval missing field: {f}")
    for f in rec:
        if f not in APPROVAL_FIELDS: errs.append(f"approval additional field: {f}")
    if errs: return errs
    if not (isinstance(rec["approval_id"],str) and rec["approval_id"].strip()):
        errs.append("approval_id must be a non-empty string")
    if rec["decision"] not in ("confirmed-independent","revoked"):
        errs.append(f"invalid approval decision: {rec['decision']}")
    scope=rec["scope"]
    if not isinstance(scope,dict):
        errs.append("approval scope must be an object"); scope={}
    else:
        for f in ("type","reel_ids"):
            if f not in scope: errs.append(f"approval scope missing field: {f}")
        for f in scope:
            if f not in ("type","reel_ids"): errs.append(f"approval scope additional field: {f}")
    if scope.get("type") not in ("reel","source_cluster"):
        errs.append("approval scope.type must be 'reel' or 'source_cluster'")
    rids=scope.get("reel_ids")
    if (not isinstance(rids,list) or not rids
            or not all(isinstance(r,str) and r.strip() for r in rids)):
        errs.append("approval scope.reel_ids must be a non-empty list of non-empty reel ID strings")
    elif len(set(rids))!=len(rids):
        errs.append("approval scope.reel_ids contains duplicates")
    elif known_reels is not None:
        unknown=[r for r in rids if r not in known_reels]
        if unknown: errs.append(f"approval references unknown reel(s): {unknown}")
    if not (isinstance(rec["approver"],str) and rec["approver"].strip()):
        errs.append("approver must be a non-empty string (human approver required)")
    if not (isinstance(rec["reason"],str) and rec["reason"].strip()):
        errs.append("reason must be a non-empty string")
    ev=rec["evidence"]
    if not isinstance(ev,list) or not ev:
        errs.append("evidence must be a non-empty list of non-empty strings (positive evidence required)")
    elif not all(isinstance(x,str) and x.strip() for x in ev):
        errs.append("every evidence item must be a non-empty string")
    if not _is_real_date(rec["date"]):
        errs.append("date must be an actual calendar date in YYYY-MM-DD form")
    prev=rec["previous_decision"]
    if prev is not None and not (isinstance(prev,str) and prev.strip()):
        errs.append("previous_decision must be null or a non-empty approval_id string")
    return errs
def approval_history(approvals=None,known_reels=None):
    """Deterministic file-order chain validation + application.
    Returns (granted {reel_id: approval_id}, errors). A record is applied
    only if it is field-valid AND chain-consistent; invalid records grant
    and revoke nothing (fail safely, no partial application). Rules:
    approval_ids unique; previous_decision must reference an earlier valid
    record (no self/forward/unknown references, no cycles by construction);
    a revocation must reference the confirmed-independent approval it
    revokes, cover only reels that approval still grants (no double or
    out-of-scope revocation); a grant must not overlap a reel already
    granted by another active approval; dates must not go backwards
    along a chain."""
    data=approvals if approvals is not None else load_independence_approvals()
    if not isinstance(data,dict) or not isinstance(data.get("approvals"),list):
        return {},["independence approvals must be an object with an 'approvals' list"]
    granted={}; errors=[]; seen_ids=set(); valid={}  # approval_id -> record (applied)
    for rec in data["approvals"]:
        label=rec.get("approval_id","?") if isinstance(rec,dict) else "?"
        field_errs=validate_approval_record(rec,known_reels)
        if field_errs:
            errors+=[f"independence approval {label}: {e}" for e in field_errs]
            if isinstance(rec,dict) and isinstance(rec.get("approval_id"),str):
                seen_ids.add(rec["approval_id"])  # reserved: later reuse is a duplicate
            continue
        aid=rec["approval_id"]; prev=rec["previous_decision"]; rids=rec["scope"]["reel_ids"]
        chain_errs=[]
        if aid in seen_ids: chain_errs.append(f"duplicate independence approval_id {aid}")
        if prev is not None:
            if prev==aid: chain_errs.append("previous_decision references itself")
            elif prev not in seen_ids:
                chain_errs.append(f"previous_decision references unknown or later approval_id {prev}")
            elif prev not in valid:
                chain_errs.append(f"previous_decision references invalid approval {prev}")
            elif rec["date"]<valid[prev]["date"]:
                chain_errs.append(f"date {rec['date']} precedes previous_decision {prev} date {valid[prev]['date']}")
        if rec["decision"]=="revoked":
            if prev is None:
                chain_errs.append("revocation must set previous_decision to the approval it revokes")
            elif prev in valid:
                target=valid[prev]
                if target["decision"]!="confirmed-independent":
                    chain_errs.append(f"revocation references {prev}, which is not a confirmed-independent approval")
                else:
                    not_granted=[r for r in rids if granted.get(r)!=prev]
                    if not_granted:
                        chain_errs.append(f"revocation covers reel(s) not currently granted by {prev} "
                                          f"(unknown, out of scope, or already revoked): {not_granted}")
        else:  # confirmed-independent
            overlap=[r for r in rids if r in granted]
            if overlap:
                chain_errs.append(f"grant overlaps reel(s) already granted by active approval(s) "
                                  f"{sorted({granted[r] for r in overlap})}: {overlap}")
        seen_ids.add(aid)
        if chain_errs:
            errors+=[f"independence approval {aid}: {e}" for e in chain_errs]
            continue
        valid[aid]=rec
        for rid in rids:
            if rec["decision"]=="confirmed-independent": granted[rid]=aid
            else: granted.pop(rid,None)
    return granted,errors
def approved_independence(approvals=None,known_reels=None):
    """{reel_id: approval_id} from field- and chain-valid records only."""
    return approval_history(approvals,known_reels)[0]
def approval_validation_errors(data,known_reels=None,schema=None):
    """Pipeline gate for independence approvals: every record is validated
    against schemas/independence-approval.schema.json AND the application
    rules; structural disagreement between the two is itself a hard error.
    Referential (known reels) and chain rules are application-level."""
    if schema is None:
        schema=read_json(os.path.join(INTEL,"schemas/independence-approval.schema.json"),{})
    if not isinstance(data,dict) or not isinstance(data.get("approvals"),list):
        return ["independence approvals must be an object with an 'approvals' list"]
    errors=[]
    for rec in data["approvals"]:
        label=rec.get("approval_id","?") if isinstance(rec,dict) else "?"
        schema_errs=schema_errors(rec,schema)
        app_errs=validate_approval_record(rec)  # structural only, mirrors schema
        errors+=[f"independence approval {label} schema: {e}" for e in schema_errs]
        if bool(schema_errs)!=bool(app_errs):
            errors.append(f"independence approval {label}: schema and application validation disagree "
                          f"(schema={schema_errs}, application={app_errs})")
    _,history_errs=approval_history(data,known_reels)
    errors+=history_errs
    return errors
def source_clusters(rids,indep):
    """THE source-cluster calculation (canonical, shared by summary +
    technique + pattern metrics): connected components over same known
    creator OR same content family. Unknown-creator reels form no cluster.
    Returns sorted list of sorted member lists."""
    info=indep["reels"]; rids=sorted(set(rids)); parent={r:r for r in rids}
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for i,a in enumerate(rids):
        if a not in info: continue
        for b in rids[i+1:]:
            if b not in info: continue
            same_creator=info[a]["creator"]==info[b]["creator"] and info[a]["creator"]!="unknown"
            same_family=info[a]["content_family"]==info[b]["content_family"]
            if same_creator or same_family:
                ra,rb=find(a),find(b)
                if ra!=rb: parent[max(ra,rb)]=min(ra,rb)
    comps=collections.defaultdict(list)
    for r in rids:
        if r in info and info[r]["creator"]!="unknown": comps[find(r)].append(r)
    return sorted((sorted(v) for v in comps.values()),key=lambda v:v[0])
STOPWORDS=set("the a an and or of to in for with on how your you this that from into using use ai".split())
def _tokens(text):
    return {w for w in re.findall(r"[a-z0-9]{3,}",(text or "").lower()) if w not in STOPWORDS}
def _jaccard(a,b):
    return len(a&b)/max(1,len(a|b))
def normalise_creator(handle):
    h=(handle or "").strip().lower().lstrip("@")
    h=re.sub(r"[^a-z0-9._]","",h)
    return h or "unknown"
def source_independence(reels=None,approvals=None):
    """Creators, content families, source clusters. Deterministic; uncertain = flagged.
    confirmed-independent only via human approval record (approvals param or file)."""
    reels=reels if reels is not None else load_index()
    parent={r["reel_id"]:r["reel_id"] for r in reels}
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra!=rb: parent[max(ra,rb)]=min(ra,rb)
    info={}
    for r in reels:
        rid=r["reel_id"]; creator=normalise_creator(r.get("creator_username"))
        caption=""
        mp=os.path.join(ROOT,"reels",rid,"metadata.json")
        if os.path.exists(mp):
            try: caption=read_json(mp,{}).get("caption","") or ""
            except Exception: caption=""
        transcript=""
        tp=os.path.join(ROOT,"reels",rid,"transcript.md")
        if os.path.exists(tp):
            transcript=open(tp,encoding="utf-8",errors="replace").read()
            if "no speech detected" in transcript.lower(): transcript=""
        series=bool(re.search(r"\b(part|episode|ep\.?|series|day|volume|vol\.?)\s*#?\d+\b|#\d+\b",
                              (r.get("title","")+" "+caption).lower()))
        info[rid]={"creator":creator,"title_tokens":_tokens(r.get("title","")+" "+r.get("summary","")),
                   "caption_tokens":_tokens(caption),"transcript_tokens":_tokens(transcript),
                   "series_marker":series}
    reasons=collections.defaultdict(list)
    rids=sorted(info)
    for i,a in enumerate(rids):
        for b in rids[i+1:]:
            same_creator=info[a]["creator"]==info[b]["creator"] and info[a]["creator"]!="unknown"
            tj=_jaccard(info[a]["title_tokens"],info[b]["title_tokens"])
            cj=_jaccard(info[a]["caption_tokens"],info[b]["caption_tokens"]) if info[a]["caption_tokens"] and info[b]["caption_tokens"] else 0
            trj=(_jaccard(info[a]["transcript_tokens"],info[b]["transcript_tokens"])
                 if len(info[a]["transcript_tokens"])>20 and len(info[b]["transcript_tokens"])>20 else 0)
            if same_creator and tj>=0.5:
                union(a,b); reasons[tuple(sorted((a,b)))].append(f"same creator + title/summary similarity {tj:.2f}")
            elif same_creator and info[a]["series_marker"] and info[b]["series_marker"] and tj>=0.3:
                union(a,b); reasons[tuple(sorted((a,b)))].append(f"same creator + series markers + title/summary similarity {tj:.2f}")
            elif tj>=0.75 or cj>=0.75 or trj>=0.75:
                union(a,b); reasons[tuple(sorted((a,b)))].append(f"near-duplicate/repost similarity title={tj:.2f} caption={cj:.2f} transcript={trj:.2f}")
            elif trj>=0.5:
                union(a,b); reasons[tuple(sorted((a,b)))].append(f"transcript similarity {trj:.2f} suggests repeated demonstration/series")
    groups=collections.defaultdict(list)
    for rid in rids: groups[find(rid)].append(rid)
    families={}; reel_family={}
    for n,members in enumerate(sorted(groups.values(),key=lambda m:sorted(m)[0]),1):
        fid=f"FAM-{n:03d}"; families[fid]=sorted(members)
        for rid in members: reel_family[rid]=fid
    creators=collections.defaultdict(list)
    for rid in rids: creators[info[rid]["creator"]].append(rid)
    granted=approved_independence(approvals,known_reels=set(rids))
    reel_info={}
    for rid in rids:
        fam=families[reel_family[rid]]
        if info[rid]["creator"]=="unknown": indep="unknown-independence"
        elif rid in granted: indep="confirmed-independent"  # human approval record only
        elif len(fam)>1 or len(creators[info[rid]["creator"]])>1:
            indep="likely-related"  # multi-reel family OR same-creator sibling in corpus
        else: indep="not-detected-as-related"  # NOT confirmed: no positive independence evidence
        reel_info[rid]={"creator":info[rid]["creator"],"source_cluster":None,
                        "content_family":reel_family[rid],"family_size":len(fam),
                        "creator_reel_count":len(creators[info[rid]["creator"]]),
                        "independence":indep,
                        "independence_approval":granted.get(rid) if indep=="confirmed-independent" else None}
    clusters=source_clusters(rids,{"reels":reel_info})
    for n,members in enumerate(clusters,1):
        for rid in members: reel_info[rid]["source_cluster"]=f"SRC-{n:03d}"
    data={"reels":reel_info,
          "creators":{c:sorted(v) for c,v in sorted(creators.items())},
          "content_families":families,
          "family_link_reasons":{f"{a}|{b}":v for (a,b),v in sorted(reasons.items())},
          "summary":{"reels":len(rids),"unique_creators":len([c for c in creators if c!="unknown"]),
                     "unknown_creator_reels":len(creators.get("unknown",[])),
                     "content_families":len(families),
                     "multi_reel_families":sum(1 for v in families.values() if len(v)>1),
                     "source_clusters":len(clusters),
                     "confirmed_independent_reels":sum(1 for r in rids if reel_info[r]["independence"]=="confirmed-independent"),
                     "independence_states":dict(sorted(collections.Counter(
                         reel_info[r]["independence"] for r in rids).items())),
                     "largest_creators":sorted(({"creator":c,"reels":len(v)} for c,v in creators.items()),
                                                       key=lambda x:(-x["reels"],x["creator"]))[:10]}}
    return data
def write_independence(data=None):
    data=data or source_independence()
    write_json(os.path.join(INTEL,"taxonomy/source-independence.json"),data)
    sm=data["summary"]
    md=("# Source Independence Report (v2.1.1)\n\n"
        f"- Reels: {sm['reels']} · unique creators: {sm['unique_creators']} · unknown-creator reels: {sm['unknown_creator_reels']}\n"
        f"- Content families: {sm['content_families']} (multi-reel families: {sm['multi_reel_families']}) · source clusters: {sm['source_clusters']} · human-confirmed independent reels: {sm['confirmed_independent_reels']}\n"
        f"- Independence states: {sm['independence_states']}\n"
        "- `confirmed-independent` is never auto-assigned: absence of detected similarity is not proof of "
        "independence. It requires an explicit human approval record in "
        "`taxonomy/independence-approvals.json` (approver, reason, evidence, date). Singleton families are "
        "`not-detected-as-related`; multi-reel families and same-creator siblings are `likely-related`; "
        "missing creator metadata is `unknown-independence` and forms no source cluster.\n\n"
        "## Largest source clusters\n\n"
        +"\n".join(f"- @{c['creator']}: {c['reels']} reels" for c in sm["largest_creators"])
        +"\n\n## Content families (multi-reel only)\n\n"
        +("\n".join(f"- {fid}: {', '.join(m)}" for fid,m in data["content_families"].items() if len(m)>1) or "- none detected at current thresholds")
        +"\n\n## Method & uncertainty\n\n"
        "Creator = normalised handle from index/metadata (different handles are NOT assumed to be the same person, "
        "nor assumed independent). Content families union reels only with a recorded reason: same-creator + "
        "title/summary Jaccard ≥0.50; same-creator series markers + similarity ≥0.30; near-duplicate "
        "title/caption/transcript Jaccard ≥0.75; or transcript similarity ≥0.50 (repeated demonstration). "
        "Three distinct concepts: unique creators, content families, and source clusters "
        "(connected components over same known creator OR same content family; unknown creators form no "
        "source cluster). One shared calculation (`source_clusters()`) feeds this summary and every "
        "technique/pattern metric. Recurrence/confidence count source clusters; raw reel counts "
        "remain visible. Series/campaign membership without textual similarity is unresolved uncertainty, "
        "flagged via `not-detected-as-related`, never upgraded to confirmed independence.\n")
    write_text(os.path.join(INTEL,"reports/source-independence/source-independence-report.md"),md)
    write_text(os.path.join(INTEL,"reports/source-independence/v2.1.1-source-independence-report.md"),md)
    return data
def independence_metrics(reel_ids,indep):
    rids=sorted(set(reel_ids)); info=indep["reels"]
    known=[r for r in rids if r in info and info[r]["creator"]!="unknown"]
    creators={info[r]["creator"] for r in known}
    families={info[r]["content_family"] for r in rids if r in info}
    clusters=source_clusters(rids,indep)
    creator_counts=collections.Counter(info[r]["creator"] for r in known)
    states=collections.Counter(info[r]["independence"] for r in rids if r in info)
    flags=[]
    if states.get("unknown-independence"): flags.append(f"{states['unknown-independence']} reel(s) unknown-independence: excluded from source clusters")
    if states.get("likely-related"): flags.append(f"{states['likely-related']} reel(s) likely-related: capped to content-family/source-cluster contribution")
    if states.get("not-detected-as-related"): flags.append("independence not established for not-detected-as-related reels (no positive evidence)")
    if states.get("confirmed-independent"): flags.append(f"{states['confirmed-independent']} reel(s) confirmed-independent by human approval record (see independence-approvals.json)")
    if creator_counts and max(creator_counts.values())>1:
        flags.append(f"creator concentration: top creator contributes {max(creator_counts.values())} of {len(rids)} reels, counted once per source cluster")
    return {"unique_reels":len(rids),"unique_creators":len(creators),
            "unknown_creator_reels":len(rids)-len(known),
            "unique_content_families":len(families),"source_clusters":len(clusters),
            "confirmed_independent_reels":states.get("confirmed-independent",0),
            "repeated_content_share":round(1-len(clusters)/max(1,len(rids)),2),
            "creator_concentration":round(max(creator_counts.values(),default=0)/max(1,len(rids)),2),
            "independence_states":dict(sorted(states.items())),"uncertainty_flags":flags}

def normalise():
    """Genuine stage: canonicalise raw extractions, preserve attribution, flag overlaps."""
    raw=read_json(os.path.join(INTEL,"reports/extraction/raw-extractions.json"))
    if raw is None: raise SystemExit("normalise: run extract first")
    defs={d["name"]:d for d in technique_defs()}; reg=id_registry()
    indep=write_independence()
    by_tech=collections.defaultdict(list)
    for r in raw["raw_extractions"]: by_tech[r["technique_name"]].append(r)
    records=[]; review=[]
    for name,d in defs.items():
        rows=by_tech.get(name,[])
        sources=sorted({r["reel_id"] for r in rows})
        ev_types=[r["evidence_type"] for r in rows]
        imetrics=independence_metrics(sources,indep)
        conf,reason=confidence_for(ev_types,imetrics["source_clusters"])
        reason+=f"; independence: {imetrics['unique_reels']} reels / {imetrics['unique_creators']} creators / {imetrics['unique_content_families']} content families / {imetrics['source_clusters']} source clusters (capped per source cluster; states {imetrics['independence_states']})"
        best=max(ev_types,key=lambda e:EVIDENCE_RANK[e]) if ev_types else "unknown"
        rec={"id":reg["techniques"][name],"name":name,"description":d["description"],"domain":d["domain"],
             "mechanism":{"input":[],"trigger":d["trigger"],"output":d["output"]},
             "technologies":sorted({t for r in rows for t in r["technologies"]}),
             "complexity":d["complexity"],"reusability":d["reusability"],
             "evidence_type":best,"confidence":conf,"confidence_reason":reason,
             "evidence_quality":{"demonstrated":ev_types.count("demonstrated"),"inferred":ev_types.count("inferred"),
                                 "mentioned":ev_types.count("mentioned"),"unknown":ev_types.count("unknown")},
             "source_reels":sources,"independence":imetrics,"aliases":d["aliases"],
             "status":"discovered" if sources else "needs-review",
             "evidence":[{"reel_id":r["reel_id"],"matched":r["matched_aliases"],"evidence_type":r["evidence_type"],
                          "technologies":r["technologies"],"provenance":r["evidence"]} for r in sorted(rows,key=lambda x:x["reel_id"])]}
        if not sources:
            rec["review_reason"]="no evidence survived v2 context guards; record preserved, not deleted"
            review.append({"type":"technique-no-evidence","id":rec["id"],"name":name,"reason":rec["review_reason"]})
        elif best=="mentioned":
            review.append({"type":"technique-mentioned-only","id":rec["id"],"name":name,
                           "reason":"all surviving evidence is mention-level"})
        records.append(rec)
    # semantic overlap review candidates (never auto-merge differing mechanisms)
    def tokens(s): return set(re.findall(r"[a-z]{4,}",s.lower()))-{"with","from","that","this","design","animation","agent","agents"}
    for i,a in enumerate(records):
        for b in records[i+1:]:
            ta,tb=tokens(a["name"]+" "+a["mechanism"]["trigger"]),tokens(b["name"]+" "+b["mechanism"]["trigger"])
            jac=len(ta&tb)/max(1,len(ta|tb))
            shared_aliases=set(a["aliases"])&set(b["aliases"])
            if jac>=0.34 or shared_aliases:
                review.append({"type":"possible-overlap","ids":[a["id"],b["id"]],"names":[a["name"],b["name"]],
                               "similarity":round(jac,2),"shared_aliases":sorted(shared_aliases),
                               "reason":"kept separate: mechanism/trigger/outcome not proven equivalent; human review"})
    records.sort(key=lambda x:x["id"])
    write_json(os.path.join(INTEL,"taxonomy/techniques.json"),{"techniques":records})
    # markdown + stale cleanup (derived files only)
    expected=set()
    for v in records:
        fn=slug(v["name"])+".md"; expected.add((v["domain"],fn))
        md=(f"# {v['id']} — {v['name']}\n\n{v['description']}\n\n- **Domain:** {v['domain']}\n"
            f"- **Mechanism:** trigger: {v['mechanism']['trigger']} → output: {v['mechanism']['output']}\n"
            f"- **Technologies (evidence-passage level only):** {', '.join(v['technologies']) or 'none evidenced'}\n"
            f"- **Complexity:** {v['complexity']} · **Reusability:** {v['reusability']}\n"
            f"- **Evidence:** {v['evidence_type']} {v['evidence_quality']} · **Confidence:** {v['confidence']} ({v['confidence_reason']})\n"
            f"- **Status:** {v['status']}\n- **Aliases:** {', '.join(v['aliases'])}\n\n## Source reels ({len(v['source_reels'])})\n\n"
            +"\n".join(f"- [{rid}](../../../reels/{rid}/analysis.md)" for rid in v["source_reels"])+"\n")
        write_text(os.path.join(INTEL,"techniques",v["domain"],fn),md)
    for domain in DOMAIN_DIR:
        dpath=os.path.join(INTEL,"techniques",domain)
        if os.path.isdir(dpath):
            for fn in os.listdir(dpath):
                if fn.endswith(".md") and (domain,fn) not in expected: os.remove(os.path.join(dpath,fn))
    write_json(os.path.join(INTEL,"reports/normalisation/review-candidates.json"),{"review_candidates":review})
    md="# Normalisation Report\n\n"+f"- Canonical techniques: {len(records)}\n- With surviving evidence: {sum(1 for r in records if r['source_reels'])}\n- Flagged needs-review (preserved): {sum(1 for r in records if r['status']=='needs-review')}\n- Review candidates: {len(review)}\n\n## Review candidates\n\n"+"\n".join(f"- {r['type']}: {r.get('names',r.get('name',''))} — {r['reason']}" for r in review)+"\n"
    write_text(os.path.join(INTEL,"reports/normalisation/normalisation-report.md"),md)
    print(f"normalise: techniques={len(records)} review={len(review)}")
    return records,review

# ---- v2.1: algorithmic discovery, core-evidence gate, evidence proof ----
import hashlib
def _candidate_id(tech_ids):
    return "CAND-"+hashlib.sha256("|".join(sorted(tech_ids)).encode()).hexdigest()[:8].upper()
def _mechanism_tokens(t):
    return _tokens(t["name"]+" "+t["mechanism"]["trigger"]+" "+t["mechanism"]["output"]+" "+t["description"])
def core_reels_for(supporting):
    per=collections.Counter(rid for t in supporting for rid in t["source_reels"])
    return sorted(rid for rid,c in per.items() if c>=2)
def evidence_by_reel(supporting,core):
    out=[]
    for rid in core:
        ex=[]
        for t in supporting:
            for e in t["evidence"]:
                if e["reel_id"]!=rid: continue
                for prov in e["provenance"]:
                    ex.append({"technique_id":t["id"],"technique_name":t["name"],"reel_id":rid,
                               "source_file":prov["source_file"],"section":prov["section"],
                               "evidence_type":prov["evidence_type"],"matched_alias":prov["alias"],
                               "context":prov["context"]})
        excerpts=sorted(ex,key=lambda x:(x["technique_id"],x["source_file"],x["section"],x["matched_alias"],x["context"]))
        out.append({"reel_id":rid,"techniques_evidenced":sorted({x["technique_id"] for x in excerpts}),
                    "excerpt_count":len(excerpts),"complete":True,"excerpts":excerpts})
    return out
def evaluate_support(supporting,indep):
    sources=sorted({rid for t in supporting for rid in t["source_reels"]})
    core=core_reels_for(supporting)
    imetrics=independence_metrics(sources,indep)
    core_clusters=len(source_clusters(core,indep))
    core_families=len({indep["reels"][r]["content_family"] for r in core if r in indep["reels"]})
    dominant=max((len(t["source_reels"]) for t in supporting),default=0)/max(1,len(sources))
    failures=[]
    if len(supporting)<2: failures.append("fewer than two supporting techniques")
    if len(sources)<2: failures.append("fewer than two unique source reels")
    if not core: failures.append("zero core reels: no reel evidences ≥2 supporting techniques (family-resemblance-only)")
    return {"source_reels":sources,"core_reels":core,"independence":imetrics,
            "core_source_clusters":core_clusters,
            "core_content_families":core_families,
            "dominant_share":round(dominant,2),"gate_failures":failures}
def maturity_for(ev):
    # Recurrence counts source clusters (same creator/family = one),
    # never raw reels; unknown creators contribute no cluster.
    clusters=ev["independence"]["source_clusters"]
    maturity="strong" if clusters>=15 else "recurring" if clusters>=6 else "emerging"
    caps=[]
    if maturity in ("recurring","strong") and ev["core_source_clusters"]<2:
        maturity="emerging"; caps.append("capped at emerging: core evidence spans <2 source clusters")
    if maturity=="strong" and (len(ev["core_reels"])<3 or ev["core_source_clusters"]<3):
        maturity="recurring"; caps.append("capped at recurring: strong requires ≥3 core reels across ≥3 source clusters")
    if maturity=="strong" and ev["dominant_share"]>0.9:
        maturity="recurring"; caps.append("capped at recurring: dominant share >0.90 (single-technique dominance)")
    unknown=ev["independence"].get("unknown_creator_reels",0)
    if unknown and maturity=="strong":
        maturity="recurring"; caps.append("capped at recurring: unknown-creator reels present, independence unestablished")
    return maturity,caps
def pattern_record(reg,prefix,name,domain,principle,supporting,diffs,method,indep):
    ev=evaluate_support(supporting,indep)
    maturity,caps=maturity_for(ev)
    grouped=evidence_by_reel(supporting,ev["core_reels"])  # complete provenance, no caps
    # pattern demonstrated only if a core reel demonstrates ≥2 techniques together
    demonstrated_together=any(
        len({x["technique_id"] for x in g["excerpts"] if x["evidence_type"]=="demonstrated"})>=2
        for g in grouped)
    ev_type="demonstrated" if demonstrated_together else ("inferred" if ev["core_reels"] else "mentioned")
    fam=ev["independence"]["source_clusters"]
    conf=round(40+min(20,fam)+(12 if ev["core_reels"] else 0)+min(10,len(ev["core_reels"])*2)
               +min(8,ev["core_source_clusters"]*2)-(15 if ev["dominant_share"]>0.75 else 0)
               -(10 if ev_type!="demonstrated" else 0)
               -(5 if ev["independence"].get("unknown_creator_reels") else 0))
    conf=max(25,min(92,conf))
    return {"id":reg["patterns"].setdefault(name,next_id(reg,"patterns",prefix)),"name":name,
            "description":principle,"domain":domain,"supporting_techniques":[t["id"] for t in supporting],
            "source_reels":ev["source_reels"],"core_reels":ev["core_reels"],
            "dominant_share":ev["dominant_share"],"independence":ev["independence"],
            "core_source_clusters":ev["core_source_clusters"],
            "core_source_clusters":ev["core_source_clusters"],
            "core_content_families":ev["core_content_families"],
            "common_principle":principle,"differences":diffs,"evidence_type":ev_type,
            "evidence_by_reel":grouped,
            "evidence_coverage":{"core_reels_total":len(ev["core_reels"]),
                "core_reels_with_evidence":len(grouped),
                "excerpts_total":sum(g["excerpt_count"] for g in grouped),
                "complete":True,"sampled":False,
                "note":"complete machine-readable provenance; Markdown excerpts are labelled samples"},
            "proof":{"shared_principle":principle,
                     "technique_contributions":[{"technique_id":t["id"],"name":t["name"],
                        "contribution":f"{t['description']} (trigger: {t['mechanism']['trigger']} → {t['mechanism']['output']})"} for t in supporting],
                     "co_occurrence":f"{len(ev['core_reels'])} core reel(s) evidence ≥2 supporting techniques together: {', '.join(ev['core_reels']) or 'none'}",
                     "meaningful_differences":diffs,
                     "reusability_rationale":"Reusable where the shared principle, not merely the topic, transfers; see differences for boundary conditions."},
            "confidence":conf,"status":maturity,"evidence_maturity":maturity,
            "recurrence":{"unique_reels":ev["independence"]["unique_reels"],
                          "unique_creators":ev["independence"]["unique_creators"],
                          "unknown_creator_reels":ev["independence"]["unknown_creator_reels"],
                          "unique_content_families":ev["independence"]["unique_content_families"],
                          "source_clusters":fam,"core_reels":len(ev["core_reels"]),
                          "core_source_clusters":ev["core_source_clusters"],
                          "core_source_clusters":ev["core_source_clusters"],
                          "core_content_families":ev["core_content_families"],
                          "independence_states":ev["independence"]["independence_states"],
                          "uncertainty_flags":ev["independence"]["uncertainty_flags"],
                          "maturity_caps":caps},
            "review_state":"published","evidence_status":"core-evidenced" if ev["core_reels"] else "family-resemblance-only",
            "discovery_method":method,
            "discovery_rationale":f"{method}: {len(supporting)} techniques, {len(ev['source_reels'])} reels / {ev['independence']['unique_creators']} creators / {fam} source clusters, {len(ev['core_reels'])} core reels, dominant share {ev['dominant_share']}."}
def pair_metrics(techs):
    by_id={t["id"]:t for t in techs}; N=len(load_index()); pairs=[]
    ids=[t["id"] for t in techs if t["source_reels"]]
    for i,a in enumerate(ids):
        for b in ids[i+1:]:
            A,B=set(by_id[a]["source_reels"]),set(by_id[b]["source_reels"]); inter=len(A&B)
            if inter<2: continue
            jac=inter/max(1,len(A|B)); lift=inter*N/max(1,len(A)*len(B)); cont=inter/max(1,min(len(A),len(B)))
            sem=_jaccard(_mechanism_tokens(by_id[a]),_mechanism_tokens(by_id[b]))
            same_domain=by_id[a]["domain"]==by_id[b]["domain"]
            # anti-hub gate: containment alone admits hub techniques (e.g. a
            # technique in 44/106 reels); require lift AND non-trivial Jaccard
            if lift>=3 and jac>=0.08:
                pairs.append({"techniques":[a,b],"co_occurrence":inter,"jaccard":round(jac,3),
                              "lift":round(lift,2),"containment":round(cont,2),
                              "semantic_similarity":round(sem,3),"same_domain":same_domain})
    return pairs
def discover_candidates(techs,indep,existing_sets):
    """Process B candidate generation+evaluation. No hardcoded names."""
    by_id={t["id"]:t for t in techs}; pairs=pair_metrics(techs)
    adj=collections.defaultdict(set)
    for p in pairs: adj[p["techniques"][0]].add(p["techniques"][1]); adj[p["techniques"][1]].add(p["techniques"][0])
    seen=set(); clusters=[]
    for n in sorted(adj):
        if n in seen: continue
        stack=[n]; comp=[]
        while stack:
            x=stack.pop()
            if x in seen: continue
            seen.add(x); comp.append(x); stack.extend(adj[x]-seen)
        if 2<=len(comp)<=8: clusters.append(sorted(comp))
        elif len(comp)>8:
            # never silently discard a giant component: seed subsets per node
            for n in sorted(comp):
                subset=sorted({n}|{m for m in adj[n] if m in comp})[:6]
                if len(subset)>=2: clusters.append(subset)
    candidate_sets={tuple(c) for c in clusters}
    for p in pairs:
        if p["co_occurrence"]>=3 and (p["lift"]>=4 or p["containment"]>=0.75):
            candidate_sets.add(tuple(sorted(p["techniques"])))
    candidates=[]
    for tech_ids in sorted(candidate_sets):
        supporting=[by_id[i] for i in tech_ids]
        ev=evaluate_support(supporting,indep)
        rel_pairs=[p for p in pairs if set(p["techniques"])<=set(tech_ids)]
        sem=max([p["semantic_similarity"] for p in rel_pairs],default=0)
        dup=None
        for es in existing_sets:
            if _jaccard(set(tech_ids),es)>=0.6: dup=sorted(es); break
        reasons=list(ev["gate_failures"])
        if dup: reasons.append("duplicate/semantically equivalent to an existing pattern technique set")
        if ev["dominant_share"]>0.9: reasons.append("dominant share >0.90: single-technique dominance")
        state="rejected" if reasons else "needs-review"
        candidates.append({"candidate_id":_candidate_id(list(tech_ids)),
            "supporting_techniques":list(tech_ids),
            "technique_names":[by_id[i]["name"] for i in tech_ids],
            "state":state,"reasons":reasons or ["passes evidence gates; awaiting human review or strict auto-acceptance"],
            "metrics":{"source_reels":len(ev["source_reels"]),"core_reels":len(ev["core_reels"]),
                       "core_source_clusters":ev["core_source_clusters"],
                       "source_clusters":ev["independence"]["source_clusters"],
                       "unique_creators":ev["independence"]["unique_creators"],
                       "dominant_share":ev["dominant_share"],"semantic_similarity":sem,
                       "pair_metrics":rel_pairs},
            "source_reels":ev["source_reels"],"core_reels":ev["core_reels"]})
    candidates.sort(key=lambda c:c["candidate_id"])
    return pairs,clusters,candidates
def load_review_decisions():
    p=os.path.join(INTEL,"taxonomy/review-decisions.json")
    return read_json(p,{"decisions":[]})
def patterns():
    tech_data=read_json(os.path.join(INTEL,"taxonomy/techniques.json"))
    if not tech_data: raise SystemExit("patterns: run normalise first")
    techs=tech_data["techniques"]; by_name={t["name"]:t for t in techs}; by_id={t["id"]:t for t in techs}
    reg=id_registry(); indep=write_independence()
    out=[]; pending=[]; rejected=[]
    # Process A: known-pattern matching with core-evidence gate
    for prefix,name,domain,principle,tech_names,diffs in PATTERN_DEFS:
        supporting=[by_name[n] for n in tech_names if n in by_name and by_name[n]["source_reels"]]
        ev=evaluate_support(supporting,indep) if supporting else {"gate_failures":["no evidenced techniques"],"source_reels":[],"core_reels":[]}
        if ev["gate_failures"]:
            pending.append({"id":reg["patterns"].get(name),"name":name,"status":"pending-review",
                "review_state":"pending-review","evidence_status":"family-resemblance-only" if not ev["core_reels"] else "insufficient-evidence",
                "reason":"; ".join(ev["gate_failures"])+"; preserved and flagged, not published, not deleted",
                "supporting_techniques":[t["id"] for t in supporting],
                "source_reels":ev["source_reels"],"core_reels":ev["core_reels"]}); continue
        out.append(pattern_record(reg,prefix,name,domain,principle,supporting,diffs,"existing-pattern-matching",indep))
    # Process B: algorithmic candidates, independent of known definitions
    existing_sets=[set(p["supporting_techniques"]) for p in out]
    pairs,clusters,candidates=discover_candidates(techs,indep,existing_sets)
    decisions=load_review_decisions()["decisions"]
    decided_sets=[]
    for d in decisions:
        if d.get("decision")!="accepted": continue
        tech_ids=[by_name[n]["id"] for n in d["technique_names"] if n in by_name]
        supporting=[by_id[i] for i in tech_ids if by_id[i]["source_reels"]]
        ev=evaluate_support(supporting,indep) if supporting else {"gate_failures":["no evidenced techniques"],"source_reels":[],"core_reels":[]}
        decided_sets.append(set(tech_ids))
        if ev["gate_failures"]:
            pending.append({"id":reg["patterns"].get(d["pattern_name"]),"name":d["pattern_name"],
                "status":"pending-review","review_state":"pending-review",
                "evidence_status":"family-resemblance-only" if not ev["core_reels"] else "insufficient-evidence",
                "reason":"review-accepted in v2 but fails v2.1 core-evidence gate: "+"; ".join(ev["gate_failures"])+"; preserved and flagged",
                "supporting_techniques":tech_ids,"source_reels":ev["source_reels"],"core_reels":ev["core_reels"],
                "review_decision":d}); continue
        rec=pattern_record(reg,d["prefix"],d["pattern_name"],d["domain"],d["common_principle"],
                           supporting,d["differences"],"co-occurrence-discovery-reviewed",indep)
        rec["review_decision"]={k:d[k] for k in ("candidate_id","decision","reviewer","reason","date") if k in d}
        out.append(rec)
    # strict auto-acceptance for genuinely novel candidates (no name in code)
    for c in candidates:
        if any(set(c["supporting_techniques"])==ds or set(c["supporting_techniques"])<=ds for ds in decided_sets):
            c["state"]="accepted" if c["state"]!="rejected" else c["state"]
            c["reasons"]=["matched persistent review decision"] if c["state"]=="accepted" else c["reasons"]
            continue
        m=c["metrics"]
        if (c["state"]=="needs-review" and m["core_reels"]>=3 and m["core_source_clusters"]>=3
                and m["dominant_share"]<=0.7 and m["semantic_similarity"]>=0.2
                and m["source_clusters"]>=6):
            supporting=[by_id[i] for i in c["supporting_techniques"]]
            shared=sorted(set.intersection(*[_mechanism_tokens(t) for t in supporting])) if supporting else []
            label=" ".join(shared[:3]) or "shared mechanism"
            name=f"Discovered: {label.title()} ({c['candidate_id']})"
            principle=(f"Algorithmically discovered: {', '.join(c['technique_names'])} co-occur in "
                       f"{m['core_reels']} core reels across {m['core_source_clusters']} source clusters, "
                       f"sharing mechanism terms: {', '.join(shared[:6]) or 'none lexical'}.")
            domain=collections.Counter(t["domain"] for t in supporting).most_common(1)[0][0]
            prefix={"design-ux":"UX","3d-rendering":"3D","animation-motion":"ANIM","ai-coding":"AI",
                    "ai-agents":"AG","marketing-content":"MK","other":"OT"}[domain]
            out.append(pattern_record(reg,prefix,name,domain,principle,supporting,
                ["Auto-accepted under strict v2.1 gates; human review still recommended"],
                "algorithmic-discovery-auto-accepted",indep))
            c["state"]="accepted"; c["reasons"]=["passed strict auto-acceptance gates"]
    for c in candidates:
        if c["state"]=="needs-review":
            pending.append({"id":None,"candidate_id":c["candidate_id"],
                "name":" + ".join(c["technique_names"][:3]),"status":"pending-review",
                "review_state":"pending-review","evidence_status":"core-evidenced" if c["core_reels"] else "family-resemblance-only",
                "reason":"algorithmic candidate passes gates but has no review decision and does not meet strict auto-acceptance",
                "supporting_techniques":c["supporting_techniques"],"source_reels":c["source_reels"],
                "core_reels":c["core_reels"],"metrics":c["metrics"]})
        elif c["state"]=="rejected":
            rejected.append(c)
    write_json(os.path.join(INTEL,"taxonomy/id-registry.json"),reg)
    out.sort(key=lambda p:p["id"])
    write_json(os.path.join(INTEL,"taxonomy/patterns.json"),
               {"patterns":out,"rejected_candidates":rejected,"pending_review":pending,"candidates":candidates})
    write_json(os.path.join(INTEL,"taxonomy/relationships.json"),
               {"technique_to_patterns":{t["id"]:sorted(p["id"] for p in out if t["id"] in p["supporting_techniques"]) for t in techs},
                "pattern_to_techniques":{p["id"]:p["supporting_techniques"] for p in out}})
    expected=set()
    for p in out:
        d=PATTERN_DIR[p["domain"]]; fn=slug(p["name"])+".md"; expected.add((d,fn))
        proof_md="\n".join(f"- **{c['name']}** ({c['technique_id']}): {c['contribution']}" for c in p["proof"]["technique_contributions"])
        ev_md=""
        for g in p["evidence_by_reel"]:
            sample=g["excerpts"][:8]
            ev_md+=f"\n### Core reel {g['reel_id']}\n\n"+"\n".join(
                f"- {x['technique_id']} · {x['source_file']} · {x['section']} · {x['evidence_type']} · matched `{x['matched_alias']}`: {x['context']}"
                for x in sample)+"\n"
            if len(g["excerpts"])>len(sample):
                ev_md+=f"\n_Sample: {len(sample)} of {g['excerpt_count']} excerpts shown; complete provenance in `intelligence/taxonomy/patterns.json`._\n"
        md=(f"# {p['id']} — {p['name']}\n\n{p['common_principle']}\n\n"
            f"- **Maturity:** {p['evidence_maturity']} · **Review state:** {p['review_state']} · **Confidence:** {p['confidence']} · **Evidence:** {p['evidence_type']} ({p['evidence_status']})\n"
            f"- **Recurrence:** {p['recurrence']['unique_reels']} reels / {p['recurrence']['unique_creators']} creators / {p['recurrence']['source_clusters']} source clusters · **Core reels:** {len(p['core_reels'])} across {p['core_source_clusters']} source clusters · **Dominant share:** {p['dominant_share']}\n"
            f"- **Discovery:** {p['discovery_rationale']}\n\n## Proof — shared mechanism\n\n{proof_md}\n\n"
            f"Co-occurrence: {p['proof']['co_occurrence']}\n\n## Differences\n\n"
            +"\n".join(f"- {d}" for d in p["differences"])
            +f"\n\n## Evidence grouped by core reel (complete in JSON: {p['evidence_coverage']['excerpts_total']} excerpts across {p['evidence_coverage']['core_reels_total']} core reels; Markdown may sample per reel)\n"+(ev_md or "\nNone.\n")
            +"\n## Source reels\n\n"+"\n".join(f"- [{rid}](../../../reels/{rid}/analysis.md)" for rid in p["source_reels"])+"\n")
        write_text(os.path.join(INTEL,"patterns",d,fn),md)
    for d in set(PATTERN_DIR.values()):
        dpath=os.path.join(INTEL,"patterns",d)
        if os.path.isdir(dpath):
            for fn in os.listdir(dpath):
                if fn.endswith(".md") and (d,fn) not in expected: os.remove(os.path.join(dpath,fn))
    # reports
    md=("# Pattern Discovery Report (v2.1)\n\n## Process A — known patterns published\n\n"
        +"\n".join(f"- {p['id']} {p['name']}: {p['evidence_maturity']}, {p['recurrence']['unique_reels']} reels/{p['recurrence']['source_clusters']} clusters, core {len(p['core_reels'])}, conf {p['confidence']}" for p in out if p["discovery_method"]=="existing-pattern-matching")
        +"\n\n## Process B — review-decision acceptances published\n\n"
        +"\n".join(f"- {p['id']} {p['name']}: {p['evidence_maturity']}, core {len(p['core_reels'])}, conf {p['confidence']}" for p in out if p["discovery_method"]=="co-occurrence-discovery-reviewed")
        +"\n\n## Process B — strict auto-accepted novel patterns\n\n"
        +("\n".join(f"- {p['id']} {p['name']}" for p in out if p["discovery_method"]=="algorithmic-discovery-auto-accepted") or "- none met strict gates")
        +f"\n\nCandidate generation: {len(pairs)} technique pairs (co-occurrence/Jaccard/lift/containment/semantic), {len(clusters)} clusters, {len(candidates)} evaluated candidates "
        f"({collections.Counter(c['state'] for c in candidates)}).\n"
        +"\n## Candidates\n\n"+"\n".join(f"- {c['candidate_id']} [{c['state']}] {' + '.join(c['technique_names'])} — core {c['metrics']['core_reels']}, clusters {c['metrics']['source_clusters']}, dominant {c['metrics']['dominant_share']}; {'; '.join(c['reasons'])}" for c in candidates)
        +"\n\n## Pending review (incl. zero-core downgrades)\n\n"
        +"\n".join(f"- {p['name']}: {p['reason']}" for p in pending)+"\n")
    write_text(os.path.join(INTEL,"reports/pattern-detection/pattern-discovery-report.md"),md)
    write_text(os.path.join(INTEL,"reports/pattern-detection/v2.1-discovery-report.md"),md)
    ev_md=("# Pattern Evidence Audit (v2.1.1)\n\n"
        "Complete machine-readable provenance for every core reel is stored in "
        "`intelligence/taxonomy/patterns.json` (`evidence_by_reel`, `evidence_coverage.complete=true`); "
        "Markdown pattern pages may show labelled per-reel samples only.\n\n"
        +"\n".join(f"- {p['id']} {p['name']}: evidence={p['evidence_type']}, core={len(p['core_reels'])} reels/{p['core_source_clusters']} source clusters/{p['core_source_clusters']} source clusters, excerpts={p['evidence_coverage']['excerpts_total']} (complete)" for p in out)
        +"\n\n## Downgraded to pending review (zero-core / gate failures)\n\n"
        +"\n".join(f"- {p['name']}: {p['reason']}" for p in pending)
        +"\n\nRule: a pattern is `demonstrated` only when a core reel demonstrates ≥2 supporting techniques together; "
        "otherwise `inferred`. Zero-core patterns are family-resemblance-only and are not published.\n")
    write_text(os.path.join(INTEL,"reports/pattern-detection/v2.1-evidence-audit.md"),ev_md)
    write_text(os.path.join(INTEL,"reports/pattern-detection/v2.1.1-evidence-audit.md"),ev_md)
    print(f"patterns: published={len(out)} pending={len(pending)} rejected={len(rejected)} candidates={len(candidates)} pairs={len(pairs)}")
    return out,pending


def by_id_sources(techs,tid):
    for t in techs:
        if t["id"]==tid: return t["source_reels"]
    return []

# ---- validation: mini JSON-schema validator (no dependencies) ----
def schema_errors(obj,schema,path="$"):
    errs=[]
    t=schema.get("type")
    if isinstance(t,list):  # e.g. ["string","null"]: any one type may match
        if any(not schema_errors(obj,{**schema,"type":tt},path) for tt in t):
            return []
        return [f"{path}: {obj!r} matches none of types {t}"]
    if t=="null":
        if obj is not None: errs.append(f"{path}: not null")
    elif t=="boolean":
        if not isinstance(obj,bool): errs.append(f"{path}: not boolean")
    elif t=="object":
        if not isinstance(obj,dict): return [f"{path}: not object"]
        for k in schema.get("required",[]):
            if k not in obj: errs.append(f"{path}.{k}: required missing")
        props=schema.get("properties",{})
        if schema.get("additionalProperties") is False:
            for k in obj:
                if k not in props: errs.append(f"{path}.{k}: additional property")
        for k,v in obj.items():
            if k in props: errs+=schema_errors(v,props[k],f"{path}.{k}")
    elif t=="array":
        if not isinstance(obj,list): return [f"{path}: not array"]
        if "minItems" in schema and len(obj)<schema["minItems"]: errs.append(f"{path}: <{schema['minItems']} items")
        if schema.get("uniqueItems") and len(obj)!=len(set(map(str,obj))): errs.append(f"{path}: duplicate items")
        if "items" in schema:
            for i,v in enumerate(obj): errs+=schema_errors(v,schema["items"],f"{path}[{i}]")
    elif t=="string":
        if not isinstance(obj,str): errs.append(f"{path}: not string")
        else:
            if "minLength" in schema and len(obj)<schema["minLength"]:
                errs.append(f"{path}: shorter than minLength {schema['minLength']}")
            # JSON Schema patterns are unanchored searches
            if "pattern" in schema and not re.search(schema["pattern"],obj):
                errs.append(f"{path}: pattern mismatch")
            if schema.get("format")=="date" and not _is_real_date(obj):
                errs.append(f"{path}: not an actual calendar date (format: date)")
    elif t=="integer":
        if not isinstance(obj,int) or isinstance(obj,bool): errs.append(f"{path}: not integer")
    elif t=="number":
        if not isinstance(obj,(int,float)) or isinstance(obj,bool): errs.append(f"{path}: not number")
    if "enum" in schema and obj not in schema["enum"]: errs.append(f"{path}: {obj!r} not in enum")
    if isinstance(obj,(int,float)) and not isinstance(obj,bool):
        if "minimum" in schema and obj<schema["minimum"]: errs.append(f"{path}: below minimum")
        if "maximum" in schema and obj>schema["maximum"]: errs.append(f"{path}: above maximum")
    return errs

def validate():
    reels=load_index(); ids={r["reel_id"] for r in reels}
    techs=read_json(os.path.join(INTEL,"taxonomy/techniques.json"),{"techniques":[]})["techniques"]
    pat_data=read_json(os.path.join(INTEL,"taxonomy/patterns.json"),{"patterns":[]})
    pats=pat_data["patterns"]; pending=pat_data.get("pending_review",[])
    rel=read_json(os.path.join(INTEL,"taxonomy/relationships.json"),{})
    manifest=read_json(os.path.join(INTEL,"reports/extraction/processing-manifest.json"),{"reels":[]})["reels"]
    raw=read_json(os.path.join(INTEL,"reports/extraction/raw-extractions.json"),{"count":0,"raw_extractions":[]})
    pend_ex=read_json(os.path.join(INTEL,"reports/extraction/pending-review-extractions.json"),{"count":0,"pending_review_extractions":[]})
    review=read_json(os.path.join(INTEL,"reports/normalisation/review-candidates.json"),{"review_candidates":[]})["review_candidates"]
    tschema=read_json(os.path.join(INTEL,"schemas/technique.schema.json"),{})
    pschema=read_json(os.path.join(INTEL,"schemas/pattern.schema.json"),{})
    hard=[]; warnings=[]; review_items=[]; passed=[]
    for t in techs: hard+=[f"{t.get('id')}: {e}" for e in schema_errors(t,tschema)]
    for p in pats: hard+=[f"{p.get('id')}: {e}" for e in schema_errors(p,pschema)]
    if not hard: passed.append("schema compliance (techniques+patterns)")
    for label,recs in [("technique",techs),("pattern",pats)]:
        if len({r["id"] for r in recs})!=len(recs): hard.append(f"duplicate {label} IDs")
        if len({r["name"] for r in recs})!=len(recs): hard.append(f"duplicate {label} names")
    passed.append("unique IDs/names checked")
    tech_ids={t["id"] for t in techs}
    for t in techs:
        if "independence" not in t: hard.append(f"{t['id']} missing independence metrics")
        for rid in t["source_reels"]:
            if rid not in ids: hard.append(f"{t['id']} broken source {rid}")
        if not t["source_reels"] and t["status"]!="needs-review": hard.append(f"{t['id']} no source and not flagged")
        if t["status"]=="needs-review": review_items.append(f"{t['id']} {t['name']}: needs-review")
        if t["evidence_type"]=="mentioned": warnings.append(f"{t['id']} mentioned-only evidence")
        if t["confidence"]<50 and t["source_reels"]: warnings.append(f"{t['id']} low confidence {t['confidence']}")
        for e in t["evidence"]:
            if not e.get("provenance"): hard.append(f"{t['id']} evidence without provenance for {e['reel_id']}")
    for p in pats:
        if len(set(p["source_reels"]))<2: hard.append(f"{p['id']} <2 independent sources")
        if len(p["supporting_techniques"])<2: hard.append(f"{p['id']} <2 supporting techniques")
        for tid in p["supporting_techniques"]:
            if tid not in tech_ids: hard.append(f"{p['id']} broken technique ref {tid}")
        for rid in p["source_reels"]:
            if rid not in ids: hard.append(f"{p['id']} broken source {rid}")
        if not p.get("core_reels"): hard.append(f"{p['id']} {p['name']}: published with zero core reels (v2.1 core-evidence gate)")
        if p.get("review_state")!="published": hard.append(f"{p['id']} published list contains non-published review_state {p.get('review_state')}")
        grouped_reels=[g["reel_id"] for g in p.get("evidence_by_reel",[])]
        if sorted(grouped_reels)!=sorted(p.get("core_reels",[])):
            hard.append(f"{p['id']} evidence_by_reel does not cover every core reel (complete provenance required)")
        if len(grouped_reels)!=len(set(grouped_reels)): hard.append(f"{p['id']} duplicate evidence groups")
        cov=p.get("evidence_coverage",{})
        if cov.get("complete") is not True or cov.get("sampled"):
            hard.append(f"{p['id']} evidence_coverage must declare complete, unsampled JSON provenance")
        if cov.get("core_reels_total")!=len(p.get("core_reels",[])) or cov.get("core_reels_with_evidence")!=len(grouped_reels):
            hard.append(f"{p['id']} evidence_coverage core counts mismatch")
        if cov.get("excerpts_total")!=sum(len(g.get("excerpts",[])) for g in p.get("evidence_by_reel",[])):
            hard.append(f"{p['id']} evidence_coverage excerpt total mismatch")
        for g in p.get("evidence_by_reel",[]):
            if g["reel_id"] not in p["core_reels"]: hard.append(f"{p['id']} evidence reel {g['reel_id']} not in core_reels")
            if g["reel_id"] not in p["source_reels"]: hard.append(f"{p['id']} core reel {g['reel_id']} not in source_reels")
            if len(set(g.get("techniques_evidenced",[])))<2: hard.append(f"{p['id']} core reel {g['reel_id']} evidences <2 techniques")
            excerpt_techs={x["technique_id"] for x in g.get("excerpts",[])}
            if excerpt_techs!=set(g.get("techniques_evidenced",[])):
                hard.append(f"{p['id']} core reel {g['reel_id']} techniques_evidenced != excerpt technique set")
            if g.get("excerpt_count")!=len(g.get("excerpts",[])) or g.get("complete") is not True:
                hard.append(f"{p['id']} core reel {g['reel_id']} excerpt_count/complete mismatch")
            seen_excerpts=set()
            for x in g.get("excerpts",[]):
                key=(x["technique_id"],x["source_file"],x.get("section"),x.get("matched_alias"),x.get("context"))
                if key in seen_excerpts: hard.append(f"{p['id']} duplicate excerpt in {g['reel_id']}")
                seen_excerpts.add(key)
                if x["technique_id"] not in p["supporting_techniques"]: hard.append(f"{p['id']} excerpt technique {x['technique_id']} not supporting")
                if x["reel_id"]!=g["reel_id"]: hard.append(f"{p['id']} excerpt reel mismatch")
                if x.get("evidence_type") not in EVIDENCE_RANK: hard.append(f"{p['id']} invalid evidence_type {x.get('evidence_type')}")
                if not x.get("context") or not x.get("matched_alias") or not x.get("section"):
                    hard.append(f"{p['id']} incomplete evidence provenance (context/alias/section required)")
                if x.get("source_file") not in ("analysis.md","visual_analysis.md","transcript.md","index.json"):
                    hard.append(f"{p['id']} evidence source file not allowlisted: {x.get('source_file')}")
                elif not os.path.exists(os.path.join(ROOT,"reels",x["reel_id"],x["source_file"])) and x["source_file"]!="index.json":
                    hard.append(f"{p['id']} evidence source file missing {x['reel_id']}/{x['source_file']}")
        if p.get("evidence_type")=="demonstrated":
            demo_together=any(len({x["technique_id"] for x in g.get("excerpts",[]) if x["evidence_type"]=="demonstrated"})>=2 for g in p.get("evidence_by_reel",[]))
            if not demo_together: hard.append(f"{p['id']} labelled demonstrated without a core reel demonstrating ≥2 techniques together")
        if "independence" not in p: hard.append(f"{p['id']} missing independence metrics")
        if p.get("dominant_share",0)>0.75: warnings.append(f"{p['id']} {p['name']}: dominant share {p['dominant_share']}")
    # recompute core reels + demonstrated-together from technique evidence
    tech_by_id={t["id"]:t for t in techs}
    for p in pats:
        supporting=[tech_by_id[tid] for tid in p["supporting_techniques"] if tid in tech_by_id]
        expected_core=core_reels_for(supporting) if supporting else []
        if sorted(p.get("core_reels",[]))!=expected_core:
            hard.append(f"{p['id']} core_reels do not match recomputation from technique evidence")
        demo_together=any(len({x["technique_id"] for x in g.get("excerpts",[]) if x["evidence_type"]=="demonstrated"})>=2
                          for g in p.get("evidence_by_reel",[]))
        if demo_together and p.get("evidence_type")!="demonstrated":
            hard.append(f"{p['id']} core reel demonstrates ≥2 techniques but pattern labelled {p.get('evidence_type')}")
    passed.append("core-reel + demonstrated recomputation")
    # source-independence semantics: never confirmed from absence of similarity
    indep_data=read_json(os.path.join(INTEL,"taxonomy/source-independence.json"),{})
    approvals_data=load_independence_approvals()
    # every approval record: schema-enforced + application + chain validation
    approval_errs=approval_validation_errors(approvals_data,known_reels=ids)
    hard+=approval_errs
    if not approval_errs:
        passed.append("independence approval schema+application+chain validation")
    granted=approved_independence(approvals_data,known_reels=ids)
    for rid,info in indep_data.get("reels",{}).items():
        state=info.get("independence")
        if state not in INDEPENDENCE_STATES: hard.append(f"{rid} invalid independence state {state}")
        if state=="confirmed-independent" and granted.get(rid)!=info.get("independence_approval"):
            hard.append(f"{rid} confirmed-independent without matching human approval record (auto-assignment forbidden)")
        if state!="confirmed-independent" and info.get("independence_approval"):
            hard.append(f"{rid} carries independence_approval but state is {state}")
        if info.get("creator")=="unknown" and state!="unknown-independence":
            hard.append(f"{rid} unknown creator must be unknown-independence")
        if state!="confirmed-independent" and info.get("family_size",1)>1 and state!="likely-related":
            hard.append(f"{rid} multi-reel family must be likely-related")
        if state!="confirmed-independent" and info.get("creator_reel_count",1)>1 and info.get("creator")!="unknown" and state!="likely-related":
            hard.append(f"{rid} same-creator sibling must be likely-related")
    # summary and pattern metrics must use the same source-cluster calculation
    if indep_data.get("reels"):
        recomputed=len(source_clusters(sorted(indep_data["reels"]),indep_data))
        if indep_data.get("summary",{}).get("source_clusters")!=recomputed:
            hard.append(f"summary source_clusters {indep_data.get('summary',{}).get('source_clusters')} != shared-calculation {recomputed}")
        for p in pats:
            m=independence_metrics(p["source_reels"],indep_data)
            if p.get("recurrence",{}).get("source_clusters")!=m["source_clusters"]:
                hard.append(f"{p['id']} recurrence source_clusters != shared-calculation {m['source_clusters']}")
            if p.get("core_source_clusters")!=len(source_clusters(p.get("core_reels",[]),indep_data)):
                hard.append(f"{p['id']} core_source_clusters != shared-calculation")
        legacy={"independent_source_clusters","core_independent_clusters","core_creator_clusters","creator_cluster","largest_creator_clusters"}
        def _keys(o):
            if isinstance(o,dict):
                for k,v in o.items(): yield k; yield from _keys(v)
            elif isinstance(o,list):
                for v in o: yield from _keys(v)
        found=legacy & (set(_keys(indep_data))|set(_keys(pats))|set(_keys(techs)))
        if found: hard.append(f"legacy source-cluster terminology keys present: {sorted(found)}")
        passed.append("shared source-cluster calculation + terminology consistency")
    if os.path.exists(os.path.join(INTEL,".rebuild-incomplete")):
        hard.append("rebuild incomplete marker present: derived data must not be treated as valid")
    passed.append("source-independence semantics checked")
    # relationships inverse
    for p in pats:
        for tid in p["supporting_techniques"]:
            if p["id"] not in rel.get("technique_to_patterns",{}).get(tid,[]):
                hard.append(f"relationships missing {tid}->{p['id']}")
    passed.append("relationships inverse checked")
    # manifest/raw reconciliation
    if {m["reel_id"] for m in manifest}!=ids: hard.append("manifest reel set != index")
    if raw["count"]!=len(raw["raw_extractions"]): hard.append("raw count mismatch")
    raw_pairs={(r["reel_id"],r["technique_id"]) for r in raw["raw_extractions"]}
    tech_pairs={(rid,t["id"]) for t in techs for rid in t["source_reels"]}
    if raw_pairs!=tech_pairs: hard.append(f"raw/technique pair mismatch: {len(raw_pairs^tech_pairs)} differing")
    else: passed.append("manifest/raw/technique reconciliation")
    pend_pairs={(r["reel_id"],r["technique_id"]) for r in pend_ex.get("pending_review_extractions",[])}
    if pend_ex.get("count")!=len(pend_ex.get("pending_review_extractions",[])): hard.append("pending-review extraction count mismatch")
    if pend_pairs & raw_pairs: hard.append(f"pending-review extractions overlap raw: {sorted(pend_pairs & raw_pairs)}")
    if pend_pairs & tech_pairs: hard.append("pending-review extractions counted in technique evidence (must not count until promoted)")
    for rid,_tid in pend_pairs:
        if rid not in ids: hard.append(f"pending-review extraction for unknown reel {rid}")
    if not (pend_pairs & raw_pairs): passed.append("alias-floor pending-review separation checked")
    # markdown orphans
    expected_t={(t["domain"],slug(t["name"])+".md") for t in techs}
    for domain in DOMAIN_DIR:
        dpath=os.path.join(INTEL,"techniques",domain)
        if os.path.isdir(dpath):
            for fn in os.listdir(dpath):
                if fn.endswith(".md") and (domain,fn) not in expected_t: hard.append(f"orphan technique md {domain}/{fn}")
    expected_p={(PATTERN_DIR[p["domain"]],slug(p["name"])+".md") for p in pats}
    for d in set(PATTERN_DIR.values()):
        dpath=os.path.join(INTEL,"patterns",d)
        if os.path.isdir(dpath):
            for fn in os.listdir(dpath):
                if fn.endswith(".md") and (d,fn) not in expected_p: hard.append(f"orphan pattern md {d}/{fn}")
    passed.append("markdown orphan check")
    needs=[m["reel_id"] for m in manifest if m["status"]=="needs-review"]
    zero=[m["reel_id"] for m in manifest if m["status"]=="no-techniques"]
    if zero: warnings.append(f"reels with zero techniques: {zero}")
    review_items+=[f"reel {r}: incomplete source" for r in needs]
    review_items+=[f"{r['type']}: {r.get('names',r.get('name',''))}" for r in review]
    review_items+=[f"pattern pending: {p['name']} — {p.get('reason','')}" for p in pending]
    if pend_ex.get("count"):
        review_items.append(f"alias-floor pending-review extractions: {pend_ex['count']} demoted below confidence floor "
                            "(see reports/extraction/pending-review-extractions.json; not counted in techniques/patterns)")
    cand=pat_data.get("candidates",[])
    if cand and any(c.get("state") not in ("candidate","needs-review","accepted","rejected") for c in cand):
        hard.append("candidate with invalid state")
    if len({c.get("candidate_id") for c in cand})!=len(cand): hard.append("duplicate candidate IDs")
    report={"indexed_reels":len(reels),"processed":len(manifest),"incomplete_source":len(needs),
            "needs_review_reels":needs,"zero_technique_reels":zero,
            "raw_extractions":raw["count"],
            "pending_review_extractions":pend_ex.get("count",0),
            "saturated_formula_reels":[m["reel_id"] for m in manifest if m.get("saturated_formula")],
            "consolidated_techniques":len(techs),
            "techniques_with_evidence":sum(1 for t in techs if t["source_reels"]),
            "patterns":len(pats),"patterns_by_status":dict(sorted(collections.Counter(p["status"] for p in pats).items())),
            "pending_review_patterns":len(pending),
            "zero_core_published":sum(1 for p in pats if not p.get("core_reels")),
            "candidates":len(pat_data.get("candidates",[])),
            "candidates_by_state":dict(sorted(collections.Counter(c.get("state") for c in pat_data.get("candidates",[])).items())),
            "rejected_candidates":len(pat_data.get("rejected_candidates",[])),
            "hard_failures":hard,"warnings":warnings,"human_review_items":review_items,"passed_checks":passed}
    write_json(os.path.join(INTEL,"reports/validation/validation-report.json"),report)
    write_json(os.path.join(INTEL,"reports/pattern-detection/validation-report.json"),report)
    md=("# Intelligence Validation Report (v2.1.1)\n\n"
        f"- Indexed/processed reels: {len(reels)}/{len(manifest)}\n- Incomplete source: {len(needs)} {needs}\n"
        f"- Zero-technique reels: {zero}\n- Raw extractions: {raw['count']} "
        f"(+{report['pending_review_extractions']} pending-review below alias floor, not counted)\n"
        f"- Saturated-formula reels: {len(report['saturated_formula_reels'])}\n"
        f"- Techniques: {len(techs)} ({report['techniques_with_evidence']} with evidence)\n"
        f"- Patterns: {len(pats)} {report['patterns_by_status']}; pending review: {len(pending)}\n\n"
        f"## Hard failures ({len(hard)})\n\n"+"\n".join(f"- {x}" for x in hard or ["none"])
        +f"\n\n## Warnings ({len(warnings)})\n\n"+"\n".join(f"- {x}" for x in warnings or ["none"])
        +f"\n\n## Human review items ({len(review_items)})\n\n"+"\n".join(f"- {x}" for x in review_items or ["none"])
        +f"\n\n## Passed checks\n\n"+"\n".join(f"- {x}" for x in passed)+"\n")
    write_text(os.path.join(INTEL,"reports/validation/validation-report.md"),md)
    write_text(os.path.join(INTEL,"reports/validation/v2.1-validation-report.md"),md)
    write_text(os.path.join(INTEL,"reports/validation/v2.1.1-validation-report.md"),md)
    write_json(os.path.join(INTEL,"reports/validation/v2.1-validation-report.json"),report)
    write_json(os.path.join(INTEL,"reports/validation/v2.1.1-validation-report.json"),report)
    write_text(os.path.join(INTEL,"reports/pattern-detection/validation-report.md"),md)
    print(f"validate: hard={len(hard)} warnings={len(warnings)} review={len(review_items)}")
    for x in hard: print("HARD:",x)
    return report

def audit():
    reels=load_index()
    techs=read_json(os.path.join(INTEL,"taxonomy/techniques.json"),{"techniques":[]})["techniques"]
    pats=read_json(os.path.join(INTEL,"taxonomy/patterns.json"),{"patterns":[]})["patterns"]
    raw=read_json(os.path.join(INTEL,"reports/extraction/raw-extractions.json"),{"count":0})
    md=("# Current Intelligence Audit\n\n"
        f"- Indexed reels: {len(reels)} ({dict(sorted(collections.Counter(r['category'] for r in reels).items()))})\n"
        f"- Raw extractions: {raw['count']}\n- Techniques: {len(techs)} ({sum(1 for t in techs if t['source_reels'])} with evidence)\n"
        f"- Patterns: {len(pats)} {dict(sorted(collections.Counter(p['status'] for p in pats).items()))}\n"
        "- Baseline (v1) audit: intelligence/reports/audit/baseline-audit.md\n"
        "- Validation: intelligence/reports/validation/validation-report.md\n")
    write_text(os.path.join(INTEL,"reports/audit/current-audit.md"),md)
    print(md); return md

REBUILD_MARKER=os.path.join(INTEL,".rebuild-incomplete")
def rebuild_preflight():
    """Verify every prerequisite BEFORE any destructive rebuild step."""
    problems=[]
    if not os.path.isdir(os.path.join(ROOT,"reels")): problems.append("reels/ directory missing")
    for label,path in [("index.json",os.path.join(ROOT,"index.json")),
                       ("id-registry.json",os.path.join(INTEL,"taxonomy/id-registry.json")),
                       ("review-decisions.json",os.path.join(INTEL,"taxonomy/review-decisions.json")),
                       ("independence-approvals.json",APPROVALS_PATH)]:
        if not os.path.exists(path): problems.append(f"{label} missing (preserved state required for rebuild)")
        else:
            try: json.load(open(path))
            except Exception as e: problems.append(f"{label} unparseable: {e}")
    if problems:
        raise SystemExit("rebuild aborted before deleting anything: "+"; ".join(problems))
def rebuild_clean():
    """all --rebuild only: remove derived intelligence files.
    Preserves reels/, id-registry, review decisions, audit reports, schemas.
    Leaves an incomplete marker until the full pipeline regenerates + validates,
    so a failed rebuild can never silently appear valid."""
    import shutil
    rebuild_preflight()
    write_text(REBUILD_MARKER,"rebuild in progress; derived data incomplete until full pipeline + validation succeed\n")
    for sub in ["techniques","patterns"]:
        p=os.path.join(INTEL,sub)
        if os.path.isdir(p): shutil.rmtree(p)
    for fn in ["techniques.json","patterns.json","relationships.json"]:
        p=os.path.join(INTEL,"taxonomy",fn)
        if os.path.exists(p): os.remove(p)
    for p in [os.path.join(INTEL,"reports/extraction/raw-extractions.json"),
              os.path.join(INTEL,"reports/extraction/processing-manifest.json"),
              os.path.join(INTEL,"reports/extraction/pending-review-extractions.json")]:
        if os.path.exists(p): os.remove(p)
    print("rebuild: derived intelligence files removed (registry, review decisions + audit preserved)")

def _require(path,stage,prereq):
    if not os.path.exists(path):
        raise SystemExit(f"{stage}: prerequisite missing ({prereq}); run the earlier pipeline stage first")
def validate_cli(a):
    """v2.1 safe CLI: reject unsafe/meaningless flag combinations before any work."""
    if a.only and a.stage!="extract":
        raise SystemExit(f"--only is only supported with 'extract' (got stage '{a.stage}'); "
                         "incremental flow: extract --only REEL_ID, then normalise, patterns, validate")
    if a.rebuild and a.stage!="all":
        raise SystemExit(f"--rebuild is only supported with 'all' (got '{a.stage}'); "
                         "destructive rebuild must regenerate all downstream outputs: "
                         "python3 scripts/intelligence.py all --rebuild --confirm-rebuild")
    if a.rebuild and a.only:
        raise SystemExit("--rebuild cannot be combined with --only (would delete derived data and regenerate one reel)")
    if a.rebuild and not a.confirm_rebuild:
        raise SystemExit("--rebuild deletes derived intelligence files; pass --confirm-rebuild to confirm (non-interactive override for automation)")
    if a.confirm_rebuild and not a.rebuild:
        raise SystemExit("--confirm-rebuild without --rebuild is meaningless")
    if a.only:
        ids={r["reel_id"] for r in load_index()}
        if a.only not in ids: raise SystemExit(f"unknown reel id: {a.only}")
def main(argv=None):
    ap=argparse.ArgumentParser(description="Reel Intelligence pipeline v2.1")
    ap.add_argument("stage",choices=["audit","extract","normalise","patterns","validate","reports","all"])
    ap.add_argument("--rebuild",action="store_true",help="clean derived files then full regeneration (requires --confirm-rebuild)")
    ap.add_argument("--confirm-rebuild",action="store_true",help="explicit confirmation for destructive --rebuild")
    ap.add_argument("--only",metavar="REEL_ID",help="extract only: reprocess one reel, preserving all others")
    a=ap.parse_args(argv)
    validate_cli(a)
    if a.stage=="normalise":
        _require(os.path.join(INTEL,"reports/extraction/raw-extractions.json"),"normalise","raw extractions")
        man=read_json(os.path.join(INTEL,"reports/extraction/processing-manifest.json"),{"reels":[]})["reels"]
        if {m["reel_id"] for m in man}!={r["reel_id"] for r in load_index()}:
            raise SystemExit("normalise: extraction manifest does not cover the full index (stale/partial); run extract first")
    if a.stage=="patterns":
        _require(os.path.join(INTEL,"taxonomy/techniques.json"),"patterns","normalised techniques")
    if a.stage in ("validate","reports"):
        _require(os.path.join(INTEL,"taxonomy/techniques.json"),a.stage,"normalised techniques")
        _require(os.path.join(INTEL,"taxonomy/patterns.json"),a.stage,"patterns")
    if a.rebuild:
        rebuild_preflight()  # all prerequisites verified before any deletion
        rebuild_clean()
    if a.stage=="audit": audit(); return 0
    if a.stage in ("extract","all"): extract(only=a.only)
    if a.stage in ("normalise","all"): normalise()
    if a.stage in ("patterns","all"): patterns()
    if a.stage=="all" and a.rebuild and os.path.exists(REBUILD_MARKER):
        os.remove(REBUILD_MARKER)  # downstream regenerated; validation below is the gate
    if a.stage in ("validate","reports","all"):
        report=validate()
        if a.stage=="reports": audit()
        return 1 if report["hard_failures"] else 0
    return 0

if __name__=="__main__":
    sys.exit(main())

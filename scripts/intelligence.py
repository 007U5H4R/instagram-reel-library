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
 ("3D","3d-rendering","Volumetric Lighting & Atmosphere",["volumetric","atmosphere","fog"],"Visible light shafts/haze that give air depth.","scene render","atmospheric depth","medium","high"),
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
import argparse, collections, json, math, os, re, sys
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
 "fog":r"volumetric|light|haze|atmospher|depth|render|scene",
 "atmosphere":r"volumetric|fog|haze|light|render|scene|depth",
 "particles":r"system|gpu|simulat|render|spray|sparks|portrait|effect|canvas|generative|orbiting|trail",
 "skills":r"claude|agent|skill file|\.md|install|repo|workflow|pack",
 "weekly":r"agent|recheck|resubmit|cron|routine|scheduled|automat|run",
 "routine":r"agent|recheck|resubmit|cron|scheduled|automat|weekly",
 "scheduled":r"agent|routine|recheck|task|run|cron",
 "safety":r"agent|tool|guardrail|limit|destructive|scope|approval|permission",
 "permissions":r"agent|tool|gate|scope|approval|destructive|auto-mode",
 "connector":r"mcp|server|mobbin|higgsfield|apify|composio|tool|chrome|elevenlabs",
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
 "liquid glass":r"nav|sidebar|menu|chrome|panel|interface|ui",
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
NEGATORS = re.compile(r"\b(no|not|never|without|unknown|isn't|doesn't|does not|do not|is not|are not|no longer|absence of|missing)\b[^.;:]{0,60}$")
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
                if guard and not re.search(guard,low): continue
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

def extract(only=None):
    reels=load_index(); defs=technique_defs(); reg=id_registry()
    raw_path=os.path.join(INTEL,"reports/extraction/raw-extractions.json")
    man_path=os.path.join(INTEL,"reports/extraction/processing-manifest.json")
    existing_raw=read_json(raw_path,{"raw_extractions":[]})["raw_extractions"] if only else []
    existing_man=read_json(man_path,{"reels":[]})["reels"] if only else []
    raw=[r for r in existing_raw if r["reel_id"]!=only] if only else []
    manifest=[m for m in existing_man if m["reel_id"]!=only] if only else []
    targets=[r for r in reels if not only or r["reel_id"]==only]
    if only and not targets: raise SystemExit(f"unknown reel id: {only}")
    for r in targets:
        rid=r["reel_id"]; found=find_evidence(rid,r,defs); tids=[]
        for name,res in sorted(found.items()):
            tid=reg["techniques"][name]; tids.append(tid)
            raw.append({"reel_id":rid,"technique_id":tid,"technique_name":name,
                        "matched_aliases":sorted({e["alias"] for e in res["evidence"]}),
                        "evidence_type":res["best_evidence"],"evidence":res["evidence"],
                        "technologies":res["technologies"]})
        analysis=""
        ap=os.path.join(ROOT,"reels",rid,"analysis.md")
        if os.path.exists(ap): analysis=open(ap,errors="replace").read()
        incomplete=bool(not analysis or re.search(r"limited extraction|caption[- ]only|no captions",r.get("summary","")+" "+analysis,re.I))
        manifest.append({"reel_id":rid,"category":r["category"],
                         "status":"needs-review" if incomplete else ("extracted" if tids else "no-techniques"),
                         "techniques":sorted(tids),"incomplete_source":incomplete})
    raw.sort(key=lambda x:(x["reel_id"],x["technique_id"]))
    order={r["reel_id"]:i for i,r in enumerate(reels)}
    manifest.sort(key=lambda m:order.get(m["reel_id"],9999))
    write_json(raw_path,{"count":len(raw),"raw_extractions":raw})
    write_json(man_path,{"reels":manifest})
    print(f"extract: reels={len(targets)} raw_total={len(raw)}")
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
            f"{evidence_types.count('mentioned')} mentioned-only; {source_count} independent source reels (capped contribution)")
    return score,reason

def normalise():
    """Genuine stage: canonicalise raw extractions, preserve attribution, flag overlaps."""
    raw=read_json(os.path.join(INTEL,"reports/extraction/raw-extractions.json"))
    if raw is None: raise SystemExit("normalise: run extract first")
    defs={d["name"]:d for d in technique_defs()}; reg=id_registry()
    by_tech=collections.defaultdict(list)
    for r in raw["raw_extractions"]: by_tech[r["technique_name"]].append(r)
    records=[]; review=[]
    for name,d in defs.items():
        rows=by_tech.get(name,[])
        sources=sorted({r["reel_id"] for r in rows})
        ev_types=[r["evidence_type"] for r in rows]
        conf,reason=confidence_for(ev_types,len(sources))
        best=max(ev_types,key=lambda e:EVIDENCE_RANK[e]) if ev_types else "unknown"
        rec={"id":reg["techniques"][name],"name":name,"description":d["description"],"domain":d["domain"],
             "mechanism":{"input":[],"trigger":d["trigger"],"output":d["output"]},
             "technologies":sorted({t for r in rows for t in r["technologies"]}),
             "complexity":d["complexity"],"reusability":d["reusability"],
             "evidence_type":best,"confidence":conf,"confidence_reason":reason,
             "evidence_quality":{"demonstrated":ev_types.count("demonstrated"),"inferred":ev_types.count("inferred"),
                                 "mentioned":ev_types.count("mentioned"),"unknown":ev_types.count("unknown")},
             "source_reels":sources,"aliases":d["aliases"],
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

# Reviewed acceptances from Process-B discovery candidates (orchestrator review).
ACCEPTED_DISCOVERED = [
 ("ANIM","Audio as the Finishing Layer","animation-motion",
  "Motion/video work is finished by a designed audio pass: SFX/music, voiceover timing and sound-last sequencing make generated motion feel professional.",
  ["Sound Design for Motion Graphics","Voiceover-Synced Animation","Storyboard-First Video Production","Faceless Documentary/Explainer Pipelines"],
  ["SFX sweetening vs narration timing vs pipeline assembly","Sound as polish vs sound as structural clock"]),
 ("UX","Simulated Matter","design-ux",
  "Interfaces and scenes feel alive when matter is simulated (particles, spring/gravity/fluid physics, motion blur) rather than keyframed.",
  ["GPU Particle Systems","Physics-Based UI Motion","Motion Blur"],
  ["3D particle spectacle vs 2D UI springs vs blur as speed cue"]),
 ("UX","Character as Guide & Companion","design-ux",
  "A persistent character guides onboarding or accompanies the user, turning instruction/presence into a relationship.",
  ["Mascot-Led Onboarding","Desktop Companion Characters"],
  ["First-run guidance vs ambient desktop presence"]),
 ("MK","Preview Before Commitment","marketing-content",
  "Show the result/preview before asking for spend, signup or send, so commitment is informed by evidence.",
  ["Prompt Libraries With Previews","Before/After Comparison Divider","Interactive Proposal Flipbooks"],
  ["Prompt previews vs visual comparison vs proposal tracking"]),
]

def pattern_record(reg,prefix,name,domain,principle,supporting,diffs,method):
    sources=sorted({rid for t in supporting for rid in t["source_reels"]})
    per_reel=collections.Counter(rid for t in supporting for rid in t["source_reels"])
    core=sorted(rid for rid,c in per_reel.items() if c>=2)
    dominant=max((len(t["source_reels"]) for t in supporting),default=0)/max(1,len(sources))
    status="strong" if len(sources)>=15 else "recurring" if len(sources)>=6 else "emerging"
    conf=round(45+min(25,len(sources))+ (15 if core else 0) + min(10,len(core)*2) - (15 if dominant>0.75 else 0))
    conf=max(30,min(92,conf))
    ev_types=[t["evidence_type"] for t in supporting]
    excerpts=[]
    for t in supporting:
        for e in t["evidence"][:1]:
            if e["provenance"]: excerpts.append({"technique_id":t["id"],"reel_id":e["reel_id"],
                "context":e["provenance"][0]["context"][:200],"source_file":e["provenance"][0]["source_file"]})
    return {"id":reg["patterns"].setdefault(name,next_id(reg,"patterns",prefix)),"name":name,
            "description":principle,"domain":domain,"supporting_techniques":[t["id"] for t in supporting],
            "source_reels":sources,"core_reels":core,"dominant_share":round(dominant,2),
            "common_principle":principle,"differences":diffs,
            "evidence_type":max(ev_types,key=lambda e:EVIDENCE_RANK[e]) if ev_types else "unknown",
            "evidence_excerpts":excerpts,"confidence":conf,"status":status,"discovery_method":method,
            "discovery_rationale":f"{method}: {len(supporting)} techniques, {len(sources)} independent reels, {len(core)} core reels evidencing ≥2 techniques, dominant share {round(dominant,2)}."}

def discover_candidates(techs):
    """Process B: co-occurrence graph clustering, independent of PATTERN_DEFS."""
    by_id={t["id"]:t for t in techs}; N=len(load_index())
    edges=[]
    ids=[t["id"] for t in techs if t["source_reels"]]
    for i,a in enumerate(ids):
        for b in ids[i+1:]:
            A,B=set(by_id[a]["source_reels"]),set(by_id[b]["source_reels"])
            inter=len(A&B)
            if inter<3: continue
            lift=inter*N/(len(A)*len(B)); containment=inter/min(len(A),len(B))
            if lift>=3 or containment>=0.75:
                edges.append((a,b,inter,round(lift,2),round(containment,2)))
    adj=collections.defaultdict(set)
    for a,b,*_ in edges: adj[a].add(b); adj[b].add(a)
    seen=set(); clusters=[]
    for n in sorted(adj):
        if n in seen: continue
        stack=[n]; comp=[]
        while stack:
            x=stack.pop()
            if x in seen: continue
            seen.add(x); comp.append(x); stack.extend(adj[x]-seen)
        if 2<=len(comp)<=8: clusters.append(sorted(comp))
    return edges,clusters

def patterns():
    tech_data=read_json(os.path.join(INTEL,"taxonomy/techniques.json"))
    if not tech_data: raise SystemExit("patterns: run normalise first")
    techs=tech_data["techniques"]; by_name={t["name"]:t for t in techs}; reg=id_registry()
    out=[]; rejected=[]; pending=[]
    # Process A: existing definitions
    for prefix,name,domain,principle,tech_names,diffs in PATTERN_DEFS:
        supporting=[by_name[n] for n in tech_names if n in by_name and by_name[n]["source_reels"]]
        sources={rid for t in supporting for rid in t["source_reels"]}
        if len(sources)<2 or len(supporting)<2:
            pending.append({"id":reg["patterns"].get(name),"name":name,"status":"pending-review",
                            "reason":f"only {len(sources)} independent source reels / {len(supporting)} evidenced techniques after v2 guards; preserved, not published",
                            "source_reels":sorted(sources)}); continue
        out.append(pattern_record(reg,prefix,name,domain,principle,supporting,diffs,"existing-pattern-matching"))
    # Process B: discovery
    edges,clusters=discover_candidates(techs)
    existing_sets=[set(p["supporting_techniques"]) for p in out]
    accepted_names=set()
    for prefix,name,domain,principle,tech_names,diffs in ACCEPTED_DISCOVERED:
        supporting=[by_name[n] for n in tech_names if n in by_name and by_name[n]["source_reels"]]
        sources={rid for t in supporting for rid in t["source_reels"]}
        if len(sources)<2 or len(supporting)<2:
            pending.append({"id":reg["patterns"].get(name),"name":name,"status":"pending-review",
                            "reason":"discovered candidate failed evidence gate after v2 guards","source_reels":sorted(sources)}); continue
        out.append(pattern_record(reg,prefix,name,domain,principle,supporting,diffs,"co-occurrence-discovery-reviewed"))
        accepted_names.add(name)
    accepted_sets=[set(p["supporting_techniques"]) for p in out]
    for comp in clusters:
        if any(set(comp)<=s or s<=set(comp) for s in accepted_sets):
            continue
        names=[next(t["name"] for t in techs if t["id"]==cid) for cid in comp]
        sources=sorted({rid for cid in comp for rid in by_id_sources(techs,cid)})
        pending.append({"id":None,"name":" + ".join(names[:3]),"status":"pending-review",
                        "reason":"co-occurrence cluster not accepted as a shared-principle pattern on review",
                        "supporting_techniques":comp,"source_reels":sources})
    write_json(os.path.join(INTEL,"taxonomy/id-registry.json"),reg)
    out.sort(key=lambda p:p["id"])
    write_json(os.path.join(INTEL,"taxonomy/patterns.json"),{"patterns":out,"rejected_candidates":rejected,"pending_review":pending})
    write_json(os.path.join(INTEL,"taxonomy/relationships.json"),
               {"technique_to_patterns":{t["id"]:sorted(p["id"] for p in out if t["id"] in p["supporting_techniques"]) for t in techs},
                "pattern_to_techniques":{p["id"]:p["supporting_techniques"] for p in out}})
    expected=set()
    for p in out:
        d=PATTERN_DIR[p["domain"]]; fn=slug(p["name"])+".md"; expected.add((d,fn))
        md=(f"# {p['id']} — {p['name']}\n\n{p['common_principle']}\n\n- **Status:** {p['status']} · **Confidence:** {p['confidence']} · **Evidence:** {p['evidence_type']}\n"
            f"- **Independent source reels:** {len(p['source_reels'])} · **Core reels (≥2 techniques):** {len(p['core_reels'])} · **Dominant share:** {p['dominant_share']}\n"
            f"- **Discovery:** {p['discovery_rationale']}\n\n## Supporting techniques\n\n"
            +"\n".join(f"- {tid}" for tid in p["supporting_techniques"])
            +"\n\n## Differences\n\n"+"\n".join(f"- {d}" for d in p["differences"])
            +"\n\n## Source reels\n\n"+"\n".join(f"- [{rid}](../../../reels/{rid}/analysis.md)" for rid in p["source_reels"])+"\n")
        write_text(os.path.join(INTEL,"patterns",d,fn),md)
    for d in set(PATTERN_DIR.values()):
        dpath=os.path.join(INTEL,"patterns",d)
        if os.path.isdir(dpath):
            for fn in os.listdir(dpath):
                if fn.endswith(".md") and (d,fn) not in expected: os.remove(os.path.join(dpath,fn))
    # discovery report
    md=("# Pattern Discovery Report\n\n## Existing patterns reinforced (Process A)\n\n"
        +"\n".join(f"- {p['id']} {p['name']}: {p['status']}, {len(p['source_reels'])} reels, core {len(p['core_reels'])}, conf {p['confidence']}" for p in out if p["discovery_method"]=="existing-pattern-matching")
        +"\n\n## New patterns discovered (Process B, co-occurrence + review)\n\n"
        +"\n".join(f"- {p['id']} {p['name']}: {p['status']}, {len(p['source_reels'])} reels, core {len(p['core_reels'])}, conf {p['confidence']}" for p in out if "discovery" in p["discovery_method"])
        +f"\n\nCo-occurrence edges (∩≥3, lift≥3 or containment≥0.75): {len(edges)}; clusters: {len(clusters)}.\n"
        +"\n## Pending review / rejected\n\n"
        +"\n".join(f"- {p['name']}: {p['reason']}" for p in pending+rejected)+"\n")
    write_text(os.path.join(INTEL,"reports/pattern-detection/pattern-discovery-report.md"),md)
    print(f"patterns: published={len(out)} pending={len(pending)} edges={len(edges)} clusters={len(clusters)}")
    return out,pending

def by_id_sources(techs,tid):
    for t in techs:
        if t["id"]==tid: return t["source_reels"]
    return []

# ---- validation: mini JSON-schema validator (no dependencies) ----
def schema_errors(obj,schema,path="$"):
    errs=[]
    t=schema.get("type")
    if t=="object":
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
        elif "pattern" in schema and not re.match(schema["pattern"],obj): errs.append(f"{path}: pattern mismatch")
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
        if not p.get("core_reels"): warnings.append(f"{p['id']} {p['name']}: zero core reels (family-resemblance only)")
        if p.get("dominant_share",0)>0.75: warnings.append(f"{p['id']} {p['name']}: dominant share {p['dominant_share']}")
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
    review_items+=[f"pattern pending: {p['name']}" for p in pending]
    report={"indexed_reels":len(reels),"processed":len(manifest),"incomplete_source":len(needs),
            "needs_review_reels":needs,"zero_technique_reels":zero,
            "raw_extractions":raw["count"],"consolidated_techniques":len(techs),
            "techniques_with_evidence":sum(1 for t in techs if t["source_reels"]),
            "patterns":len(pats),"patterns_by_status":dict(sorted(collections.Counter(p["status"] for p in pats).items())),
            "pending_review_patterns":len(pending),
            "hard_failures":hard,"warnings":warnings,"human_review_items":review_items,"passed_checks":passed}
    write_json(os.path.join(INTEL,"reports/validation/validation-report.json"),report)
    write_json(os.path.join(INTEL,"reports/pattern-detection/validation-report.json"),report)
    md=("# Intelligence Validation Report (v2)\n\n"
        f"- Indexed/processed reels: {len(reels)}/{len(manifest)}\n- Incomplete source: {len(needs)} {needs}\n"
        f"- Zero-technique reels: {zero}\n- Raw extractions: {raw['count']}\n"
        f"- Techniques: {len(techs)} ({report['techniques_with_evidence']} with evidence)\n"
        f"- Patterns: {len(pats)} {report['patterns_by_status']}; pending review: {len(pending)}\n\n"
        f"## Hard failures ({len(hard)})\n\n"+"\n".join(f"- {x}" for x in hard or ["none"])
        +f"\n\n## Warnings ({len(warnings)})\n\n"+"\n".join(f"- {x}" for x in warnings or ["none"])
        +f"\n\n## Human review items ({len(review_items)})\n\n"+"\n".join(f"- {x}" for x in review_items or ["none"])
        +f"\n\n## Passed checks\n\n"+"\n".join(f"- {x}" for x in passed)+"\n")
    write_text(os.path.join(INTEL,"reports/validation/validation-report.md"),md)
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

def rebuild_clean():
    """--rebuild: remove derived intelligence files (not audit reports, not registry)."""
    import shutil
    for sub in ["techniques","patterns"]:
        p=os.path.join(INTEL,sub)
        if os.path.isdir(p): shutil.rmtree(p)
    for fn in ["techniques.json","patterns.json","relationships.json"]:
        p=os.path.join(INTEL,"taxonomy",fn)
        if os.path.exists(p): os.remove(p)
    for p in [os.path.join(INTEL,"reports/extraction/raw-extractions.json"),
              os.path.join(INTEL,"reports/extraction/processing-manifest.json")]:
        if os.path.exists(p): os.remove(p)
    print("rebuild: derived intelligence files removed (registry + audit preserved)")

def main(argv=None):
    ap=argparse.ArgumentParser(description="Reel Intelligence pipeline v2")
    ap.add_argument("stage",choices=["audit","extract","normalise","patterns","validate","reports","all"])
    ap.add_argument("--rebuild",action="store_true",help="clean derived files then full regeneration")
    ap.add_argument("--only",metavar="REEL_ID",help="incrementally reprocess one reel, preserving others")
    a=ap.parse_args(argv)
    if a.rebuild and a.stage in ("all","extract"): rebuild_clean()
    if a.stage=="audit": audit(); return 0
    if a.stage in ("extract","all"): extract(only=a.only)
    if a.stage in ("normalise","all"): normalise()
    if a.stage in ("patterns","all"): patterns()
    if a.stage in ("validate","reports","all"):
        report=validate()
        if a.stage=="reports": audit()
        return 1 if report["hard_failures"] else 0
    return 0

if __name__=="__main__":
    sys.exit(main())

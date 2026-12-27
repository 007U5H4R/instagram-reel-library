#!/usr/bin/env python3
"""Sequential Reel Intelligence pipeline. Stages run independently:
audit | extract | normalise | patterns | validate | reports | all [--rebuild] [--only REEL_ID]
Rule-based extraction over analysis/visual/transcript; no invented technologies
(technologies recorded only when named in the reel's own files). Idempotent:
stable IDs from taxonomy order; reruns regenerate identical records."""
import argparse, json, os, re, sys, collections, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTEL = os.path.join(ROOT, "intelligence")

# id-prefix, domain, name, aliases/keywords, description, mechanism(trigger,output), complexity, reusability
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
DOMAIN_DIR = {"design-ux":"design-ux","animation-motion":"animation-motion","3d-rendering":"3d-rendering","ai-coding":"ai-coding","ai-agents":"ai-agents","marketing-content":"marketing-content","other":"other"}

def load_index():
    return json.load(open(os.path.join(ROOT,"index.json")))["reels"]
def reel_text(rid):
    base=os.path.join(ROOT,"reels",rid); out={}
    for name,key in [("analysis.md","analysis"),("visual_analysis.md","visual"),("transcript.md","transcript")]:
        p=os.path.join(base,name)
        out[key]=open(p,encoding="utf-8",errors="replace").read() if os.path.exists(p) else ""
    return out
def slug(s): return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")
def write_json(p,obj):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    with open(p,"w") as f: json.dump(obj,f,indent=2,ensure_ascii=False); f.write("\n")
def write_text(p,s):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    with open(p,"w") as f: f.write(s)

def extract():
    reels=load_index(); raw=[]; manifest=[]
    counters=collections.Counter()
    records={}
    for prefix,domain,name,aliases,desc,trigger,output,complexity,reuse in TECHNIQUES:
        counters[prefix]+=1
        tid=f"TECH-{prefix}-{counters[prefix]:03d}"
        records[tid]={"id":tid,"name":name,"description":desc,"domain":domain,
          "mechanism":{"input":[],"trigger":trigger,"output":output},"technologies":[],
          "complexity":complexity,"reusability":reuse,"evidence_type":"inferred","confidence":0,
          "source_reels":[],"aliases":aliases,"status":"discovered","evidence":[]}
    for r in reels:
        rid=r["reel_id"]; texts=reel_text(rid)
        full=(r["title"]+" "+r["summary"]+" "+" ".join(r.get("tags",[]))+" "+texts["analysis"]+" "+texts["visual"]+" "+texts["transcript"]).lower()
        strong=(texts["visual"]+" "+texts["analysis"]).lower()
        found=[]
        for rec in records.values():
            hits=[a for a in rec["aliases"] if re.search(r"(?<![a-z])"+re.escape(a)+r"(?![a-z])",full)]
            if not hits: continue
            demonstrated=any(re.search(r"(?<![a-z])"+re.escape(a)+r"(?![a-z])",strong) for a in hits)
            conf=88 if demonstrated and len(hits)>1 else 80 if demonstrated else 62
            techs=[t for t in TECH_WORDS if re.search(r"(?<![a-z])"+re.escape(t)+r"(?![a-z])",full)]
            raw.append({"reel_id":rid,"technique_id":rec["id"],"matched_aliases":hits,
                        "evidence_type":"demonstrated" if demonstrated else "inferred","confidence":conf})
            found.append(rec["id"])
            if rid not in rec["source_reels"]: rec["source_reels"].append(rid)
            rec["evidence"].append({"reel_id":rid,"matched":hits,"evidence_type":"demonstrated" if demonstrated else "inferred"})
            for t in techs:
                if t not in rec["technologies"]: rec["technologies"].append(t)
            if demonstrated: rec["evidence_type"]="demonstrated"
            rec["confidence"]=max(rec["confidence"],conf)
        incomplete = not texts["analysis"] or "limited extraction" in (r["summary"]+texts["analysis"]).lower() or "caption only" in r["title"].lower() or "no captions" in r["summary"].lower()
        manifest.append({"reel_id":rid,"category":r["category"],"status":"needs-review" if incomplete else "extracted",
                         "techniques":found,"incomplete_source":bool(incomplete)})
    kept={k:v for k,v in records.items() if v["source_reels"]}
    for v in kept.values():
        v["technologies"]=sorted(v["technologies"])[:12]
        v["source_reels"]=sorted(v["source_reels"])
        v["evidence"]=sorted(v["evidence"],key=lambda e:e["reel_id"])
        if len(v["source_reels"])>=5: v["confidence"]=min(95,v["confidence"]+5)
    write_json(os.path.join(INTEL,"reports/extraction/raw-extractions.json"),{"raw_extractions":raw,"count":len(raw)})
    write_json(os.path.join(INTEL,"taxonomy/techniques.json"),{"techniques":sorted(kept.values(),key=lambda x:x["id"])})
    write_json(os.path.join(INTEL,"reports/extraction/processing-manifest.json"),{"generated_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"reels":manifest})
    # markdown per technique
    for v in kept.values():
        md=f"# {v['id']} — {v['name']}\n\n{v['description']}\n\n- **Domain:** {v['domain']}\n- **Mechanism:** trigger: {v['mechanism']['trigger']} → output: {v['mechanism']['output']}\n- **Technologies (named in source reels only):** {', '.join(v['technologies']) or 'none named'}\n- **Complexity:** {v['complexity']} · **Reusability:** {v['reusability']}\n- **Evidence:** {v['evidence_type']} · **Confidence:** {v['confidence']}\n- **Aliases:** {', '.join(v['aliases'])}\n\n## Source reels ({len(v['source_reels'])})\n\n" + "\n".join(f"- [{rid}](../../../reels/{rid}/analysis.md)" for rid in v["source_reels"]) + "\n"
        write_text(os.path.join(INTEL,"techniques",DOMAIN_DIR[v["domain"]],slug(v["name"])+".md"),md)
    print(f"extract: reels={len(reels)} raw={len(raw)} techniques={len(kept)}")
    return kept,manifest,raw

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
def patterns():
    techs={t["id"]:t for t in json.load(open(os.path.join(INTEL,"taxonomy/techniques.json")))["techniques"]}
    by_name={t["name"]:t for t in techs.values()}
    out=[]; rejected=[]; counters=collections.Counter()
    for prefix,name,domain,principle,tech_names,diffs in PATTERN_DEFS:
        supporting=[by_name[n] for n in tech_names if n in by_name]
        sources=sorted({rid for t in supporting for rid in t["source_reels"]})
        if len(sources)<2 or len(supporting)<2:
            rejected.append({"name":name,"reason":f"only {len(sources)} independent source reels / {len(supporting)} techniques","source_reels":sources}); continue
        counters[prefix]+=1
        status="strong" if len(sources)>=15 else "recurring" if len(sources)>=6 else "emerging"
        conf=min(92,60+len(sources)*2)
        rec={"id":f"PATTERN-{prefix}-{counters[prefix]:03d}","name":name,"description":principle,"domain":domain,
             "supporting_techniques":[t["id"] for t in supporting],"source_reels":sources,
             "common_principle":principle,"differences":diffs,"evidence_type":"demonstrated","confidence":conf,"status":status}
        out.append(rec)
        dmap={"design-ux":"interaction-patterns","3d-rendering":"visual-design-patterns","animation-motion":"animation-patterns","ai-coding":"engineering-patterns","ai-agents":"engineering-patterns","marketing-content":"emerging-patterns","other":"emerging-patterns"}
        md=f"# {rec['id']} — {name}\n\n{principle}\n\n- **Status:** {status} · **Confidence:** {conf} · **Evidence:** demonstrated\n- **Independent source reels:** {len(sources)}\n\n## Supporting techniques\n\n"+"\n".join(f"- {t['id']} {t['name']} ({len(t['source_reels'])} reels)" for t in supporting)+"\n\n## Differences\n\n"+"\n".join(f"- {d}" for d in diffs)+"\n\n## Source reels\n\n"+"\n".join(f"- [{rid}](../../../reels/{rid}/analysis.md)" for rid in sources)+"\n"
        write_text(os.path.join(INTEL,"patterns",dmap[domain],slug(name)+".md"),md)
    write_json(os.path.join(INTEL,"taxonomy/patterns.json"),{"patterns":out,"rejected_candidates":rejected})
    write_json(os.path.join(INTEL,"taxonomy/relationships.json"),{"technique_to_patterns":{t:sorted(p["id"] for p in out if t in p["supporting_techniques"]) for t in techs}})
    print(f"patterns: {len(out)} rejected={len(rejected)}")
    return out,rejected

def validate():
    reels=load_index(); ids={r["reel_id"] for r in reels}
    techs=json.load(open(os.path.join(INTEL,"taxonomy/techniques.json")))["techniques"]
    pats=json.load(open(os.path.join(INTEL,"taxonomy/patterns.json")))
    manifest=json.load(open(os.path.join(INTEL,"reports/extraction/processing-manifest.json")))["reels"]
    raw=json.load(open(os.path.join(INTEL,"reports/extraction/raw-extractions.json")))
    failures=[]
    if len({t["id"] for t in techs})!=len(techs): failures.append("duplicate technique IDs")
    if len({p["id"] for p in pats["patterns"]})!=len(pats["patterns"]): failures.append("duplicate pattern IDs")
    for t in techs:
        if not t["source_reels"]: failures.append(f"{t['id']} no source")
        for rid in t["source_reels"]:
            if rid not in ids: failures.append(f"{t['id']} broken source {rid}")
    for p in pats["patterns"]:
        if len(set(p["source_reels"]))<2: failures.append(f"{p['id']} <2 independent sources")
    report={"generated_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),
      "indexed_reels":len(reels),"processed":len(manifest),
      "incomplete_source":sum(1 for m in manifest if m["incomplete_source"]),
      "needs_review":[m["reel_id"] for m in manifest if m["status"]=="needs-review"],
      "raw_extractions":raw["count"],"consolidated_techniques":len(techs),
      "patterns":len(pats["patterns"]),"patterns_by_status":dict(collections.Counter(p["status"] for p in pats["patterns"])),
      "rejected_pattern_candidates":pats["rejected_candidates"],
      "validation_failures":failures}
    write_json(os.path.join(INTEL,"reports/pattern-detection/validation-report.json"),report)
    md="# Intelligence Validation Report\n\n"+"\n".join([
      f"- Indexed reels: {report['indexed_reels']}",f"- Processed: {report['processed']}",
      f"- Incomplete source data: {report['incomplete_source']} (needs review: {', '.join(report['needs_review']) or 'none'})",
      f"- Raw technique extractions: {report['raw_extractions']}",
      f"- Consolidated techniques: {report['consolidated_techniques']}",
      f"- Patterns: {report['patterns']} {report['patterns_by_status']}",
      f"- Rejected pattern candidates: {len(report['rejected_pattern_candidates'])}",
      f"- Validation failures: {failures or 'none'}",""])
    write_text(os.path.join(INTEL,"reports/pattern-detection/validation-report.md"),md)
    print(json.dumps(report,indent=1)[:1500]); return report

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("stage",choices=["extract","normalise","patterns","validate","reports","all"])
    ap.add_argument("--rebuild",action="store_true"); ap.add_argument("--only")
    a=ap.parse_args()
    # normalise is intrinsic: aliases map to canonical techniques during extract (see INTELLIGENCE_RULES.md)
    if a.stage in ("extract","normalise","all"): extract()
    if a.stage in ("patterns","all"): patterns()
    if a.stage in ("validate","reports","all"): validate()

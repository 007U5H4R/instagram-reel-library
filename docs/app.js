"use strict";
const RAW="https://raw.githubusercontent.com/007U5H4R/instagram-reel-library/main/";
const bust="?v="+new Date().toISOString().slice(0,13).replace(/[-T]/g,""); // hourly cache-bust
const $=id=>document.getElementById(id);
// Route programmatic jumps through Lenis when active (smooth-scroll.js),
// native scrollIntoView otherwise (reduced motion / CDN failure).
const scrollToEl=el=>{if(window.ReelScroll)window.ReelScroll.to(el);else if(el)el.scrollIntoView();};
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const fmt=n=>n==null?"—":Number(n).toLocaleString("en-IN");
const compact=n=>n==null?"—":Intl.NumberFormat("en",{notation:"compact",maximumFractionDigits:1}).format(n);
/* Desktop pixel icons (>=860px): chunky drawn glyphs matching the mobile
   emoji set, in the same pixel style as the hero hearts / speaker icon.
   Mobile is untouched: ico() renders the original emoji (.emo, shown on
   mobile) plus the drawn icon (.px-ico, shown only >=860px, where .emo
   is hidden). px() alone is a desktop-only icon where mobile has none
   (chips, filter labels). Maps are 16x16: # = currentColor, o = white
   highlight, x = dark detail. */
const PIXEL={"home":".......##......./......####....../.....######...../....########..../...##########.../..############../.##############./################/..############../..####....####../..####.xx.####../..####.xx.####../..####.xx.####../..####.xx.####../..############../................","clock":".....######...../...##########.../..############../..###......###../.###...##...###./.##....##....##./.##....##....##./.##....#####.##./.##..........##./.##..........##./.###........###./..###......###../..############../...##########.../.....######...../................","folder":"..######......../.########......./.##############./################/##xxxxxxxxxxxx##/##x##########x##/##x##########x##/##x##########x##/##x##########x##/##x##########x##/##x##########x##/##x##########x##/##xxxxxxxxxxxx##/################/................/................","brain":"....####.####.../..############../.##############./.##..##########./##....##..####../##....##...###../.######....##.../..####..#####.../.##....##..##.../##.....##...##../##..####....##../.########..###../..############../....##....##..../................/................","robot":".......##......./......####....../..############../.##############./.##xx######xx##./.##xx######xx##./.##############./..##xxxxxxxx##../..############../...##########.../.##.########.##./.##.########.##./....###..###..../....###..###..../...####..####.../................","book":"..############../.##############./.##oooooooooo##./.##o########o##./.##oooooooooo##./.##o########o##./.##oooooooooo##./.##o#####oooo##./.##oooooooooo##./.##oooooooooo##./.##oooooooooo##./.##############./..############../................/................/................","telescope":"..........#####./.........#######/........##xxx###/.......##xxx##../......#####...../.....####......./....####......../...####..##...../..####....##..../..###......##.../.####.......##../.##..##......##./.....##........./....##..##....../...##....##...../..##......##....","monitor":".##############./.#oooooooooooo#./.#o##########o#./.#o#oooooooo#o#./.#o#o######o#o#./.#o#oooooooo#o#./.#o##########o#./.#oooooooooooo#./.##############./......####....../......####....../....##########../..##############/................/................/................","clapper":"..##..##..##..#./.###############/.##xx##xx##xx##./.###############/.##oooooooooo##./.##o########o##./.##oooooooooo##./.##o######oooo##/.##oooooooooo##./.##o########o##./.##oooooooooo##./.##oooooooooo##./.##############./................/................/................","heart":"..####....####../.######..######./##oo############/#ooo###########./################/################/.##############./.##############./..############../...##########.../....########..../.....######...../......####....../.......##......./................/................","trophy":"..############../.##############./##.##########.##/##.##oooooo##.##/.#.##oooooo##.#./..#.########.#../...##########.../....########..../.....######...../......####....../......####....../....##########../...############./..##############/................/................","bulb":".....######...../...##########.../..############../..##oooooooo##../.##oooooooooo##./.##ooo####ooo##./.##oo#oooo#oo##./.##oo#oooo#oo##./..##o#oooo#o##../..###oooooo###../...##########.../....########..../....#x#x#x#x#.../....########..../.....######...../................","receipt":"..############../..#oooooooooo#../..#o########o#../..#oooooooooo#../..#o########o#../..#oooooooooo#../..#o######oooo#./..#oooooooooo#../..#o########o#../..#oooooooooo#../..#o#####ooooo#./..#oooooooooo#../..#o#o#o#o#o#.../..############../................/................","people":"...####...####../..######..#####./..##xx##..##xx#./..######..#####./...####....###../..#############./.##############./################/###xx######xx###/###xx######xx###/################/################/################/................/................/................","person":".....######...../....########..../....########..../....##xxxx##..../....########..../.....######...../................/...##########.../..############../.##############./################/################/################/................/................/................","puzzle":"......####....../.....######...../.....######...../..############../..############../..#############./..##############/..##############/..#############./..############../..#####..#####../..####....####../..############../..############../................/................","loop":"....########..../..############../.####......####./####........####/##...........###/##............../##............../##....######..../..............##/..............##/...###........##/..####........##/.####......####./..############../....########..../................","cabinet":"..############../..#oooooooooo#../..#o...##...o#../..#oooooooooo#../..############../..#oooooooooo#../..#o...##...o#../..#oooooooooo#../..############../..#oooooooooo#../..#o...##...o#../..#oooooooooo#../..############../................/................/................","clipboard":".....######...../....########..../...##########.../..############../..#oooooooooo#../..#o########o#../..#oooooooooo#../..#o########o#../..#oooooooooo#../..#o######oooo#./..#oooooooooo#../..#oooooooooo#../..############../................/................/................","warning":".......##......./......####....../......####....../.....######...../.....##oo##...../....###oo###..../....###oo###..../...####oo####.../...####oo####.../..#####oo#####../..#####..#####../.######oo######./################/................/................/................","check":"................/............##../...........###../..........####../.........####.../.##.....####..../.###...####...../.####.####....../..#######......./...#####......../....###........./.....#........../................/................/................/................","shield":"..############../.##############./.##oooooooooo##./.##oooooooooo##./.##ooo####ooo##./.##oo######oo##./.##oo######oo##./.##ooo####ooo##./..##oooooooo##../..##oooooooo##../...##oooooo##.../....##oooo##..../.....######...../......####....../.......##......./................","palette":".....######...../...##########.../..############../.##xx####oo###../.#xxxx##oooo##../##xx#####oo###../###############./##oo##########../#oooo#######..../##oo########..../.#########....../..#######......./...#####......../................/................/................","laptop":"..############../..#oooooooooo#../..#o########o#../..#o#oooooo#o#../..#o#o####o#o#../..#o#oooooo#o#../..#o########o#../..#oooooooooo#../..############../.##############./################/................/................/................/................/................","megaphone":"..........####../.........######./........##oooo#./.......##ooooo#./..########oooo#./.#########oooo#./################/.#########oooo#./..########oooo#./.......##oooo#../......###......./.....###......../.....###......../....####......../................/................","cube":".......##......./.....######...../...##########.../.##############./##ooooo##xxxxx##/##ooooo##xxxxx##/##ooooo##xxxxx##/##ooooo##xxxxx##/##ooooo##xxxxx##/.#ooooo##xxxxx#./..####oo##xxx#../....########..../......####....../................/................/................","flask":".....######...../.....#oooo#...../.....#oooo#...../.....#oooo#...../....##oooo##..../....#oooooo#..../...#oooooooo#.../...#oo####oo#.../..#oo######oo#../..#o########o#../.#o##########o#./.##############./................/................/................/................","compass":".....######...../...##########.../..############../..###......###../.##....##....##./.##...#oo#...##./.##..#oooo#..##./.##.#oo##oo#.##./.##..#oooo#..##./.##...#oo#...##./.##....##....##./..###......###../..############../...##########.../.....######...../................","rocket":".......##......./......####....../.....######...../.....######...../....########..../....##oooo##..../....##oooo##..../....########..../...##########.../..############../.###.######.###./.##...####...##./......####....../.....#oooo#...../....##oooo##..../.....######.....","baby":".......##......./......####....../.....######...../....########..../...##########.../...##xx##xx##.../...##########.../...###xxxx###.../....########..../.....######...../...##########.../..############../.##############./.##############./..############../................","box":"..############../.##############./################/##ooooo##ooooo##/##ooooo##ooooo##/##ooooo##ooooo##/##ooooo##ooooo##/##ooooo##ooooo##/##ooooo##ooooo##/##ooooo##ooooo##/.##############./..############../................/................/................","sparkles":".......##......./.......##......./......####....../..#...####...#../.###.######.###./..############../...##########.../....########..../...##########.../..############../.###.######.###./..#...####...#../......####....../.......##......./.......##......./................","film":".##############./.##x##xxxx##x##./.##x##xxxx##x##./.##############./.##x##xxxx##x##./.##x##xxxx##x##./.##############./.##x##xxxx##x##./.##x##xxxx##x##./.##############./.##x##xxxx##x##./.##x##xxxx##x##./.##############./................/................/................","picture":".##############./.#oooooooooooo#./.#oo##oooooooo#./.#o####ooooooo#./.#oo##oo##oooo#./.#ooooo####oo##./.#oooo######o##./.#ooo##########./.#oo###########./.#o############./.##############./................/................/................/................/................","scissors":"..####....####../.#oooo#..#oooo#./.#oooo#..#oooo#./..####....####../...##......##.../....##....##..../.....######...../......####....../.....######...../....##....##..../...##......##.../..##........##../.##..........##./................/................/................","globe":".....######...../...##########.../..############../..##..####..##../.##...####...##./.##...####...##./################/################/.##...####...##./.##...####...##./..##..####..##../..############../...##########.../.....######...../................/................","chart":"..##............/..##........###./..##........###./..##..###...###./..##..###...###./..##..###...###./..##..###...###./..##..###...###./..##..###...###./..#############./..#############./................/................/................/................/................","masks":".##########...../############..../##xx####xx##..../##xx####xx##..../############..../.##xxxxxx##...../..########....../....##########../...############./...##xx####xx##./...##xx####xx##./...############./....##xxxxxx##../.....########.../................/................","eye":"................/.....######...../...##########.../..############../.####......####./##....####....##/##...######...##/##...##xx##...##/##...######...##/##....####....##/.####......####./..############../...##########.../.....######...../................/................","crown":".##....##....##./.###...##...###./.####..##..####./.##############./.##############./.##xx##xx##xx##./.##############./.##############./..############../................/................/................/................/................/................/................","play":"....##........../....####......../....######....../....########..../....##########../....############/....##########../....########..../....######....../....####......../....##........../................/................/................/................/................","camera":".....######...../....########..../.##############./##oooooooooooo##/##ooo######ooo##/##oo########oo##/##oo##oooo##oo##/##oo##oooo##oo##/##oo########oo##/##ooo######ooo##/##oooooooooooo##/.##############./................/................/................/................","bricks":".##############./.#oooooo##oooo#./.#oooooo##oooo#./.##############./.#oo##oooooo##o#/.#oo##oooooo##o#/.##############./.#oooooo##oooo#./.#oooooo##oooo#./.##############./................/................/................/................/................/................","bolt":"........######../.......#######../......######..../.....######...../....######....../...##########.../..############../.....######...../....######....../...######......./..######......../..#####........./..####........../..###.........../................/................","target":".....######...../...##########.../..############../..##oooooooo##../.##oo######oo##./.##o########o##./.##o##oooo##o##./.##o##o##o##o##./.##o##oooo##o##./.##o########o##./.##oo######oo##./..##oooooooo##../..############../...##########.../.....######...../................","code":"....##......##../...###......###./..####......####/.####........###/####..........##/.####........###/..####......####/...###......###./....##......##../................/................/................/................/................/................/................","flag":"..##............/..############../..############../..##########..../..########....../..##########..../..############../..##............/..##............/..##............/..##............/..##............/..##............/..##............/................/................","search":"....######....../..##########..../.##........##.../.##........##.../##..........##../##..........##../##..........##../.##........##.../.##........##.../..##########..../....######.##.../...........###../............###./.............###/..............##/................","sort":"...##.....##..../..####...####.../.######.######../...##.....##..../...##.....##..../...##.....##..../...##.....##..../...##.....##..../...##.....##..../.######.######../..####...####.../...##.....##..../................/................/................/................","tag":".##########...../.##ooooooo###.../.#oo##oooooo###./.#oooooo######../.#ooooooooo###../.#oooooooooo##../.#ooooooooooo##./..#oooooooooo##./...#ooooooooo##./....#oooooooo##./.....#ooooooo##./......#########./................/................/................/................","chevron":".....##........./.....####......./.....######...../.....########.../.....##########./.....########.../.....######...../.....####......./.....##........./................/................/................/................/................/................/................","sunset":".......##......./...#...##...#.../....########..../..############../.##############./################/################/.##############./..############../................/.##..##..##..##./..##..##..##..../.##..##..##..##./................/................/................","city":"..####....####../..#oo#....#oo#../..#oo#.##.#oo#../..####.##.####../..#oo#.##.#oo#../..#oo#.##.#oo#../..####.##.####../..#oo#.##.#oo#../..#oo#.##.#oo#../..####.##.####../################/################/................/................/................/................","tree":".......##......./......####....../.....######...../....########..../...##########.../..############../.##############./..############../...##########.../....########..../......####....../......####....../.....######...../................/................/................","mountain":".......##......./......####....../.....######...../....##oooo##..../...##oooooo##.../..############../.##############./################/################/################/################/................/................/................/................/................"};
const _pxCache={};
function px(name,cls){
 if(!_pxCache[name]){
  const rows=(PIXEL[name]||PIXEL.sparkles).split("/");let rects="";
  rows.forEach((row,y)=>{let x=0;while(x<row.length){const ch=row[x];
   if(ch==="."){x++;continue;}let w=1;while(x+w<row.length&&row[x+w]===ch)w++;
   rects+=`<rect x="${x}" y="${y}" width="${w}" height="1" fill="${ch==="#"?"currentColor":ch==="o"?"#fff":"#1b1040"}"/>`;x+=w;}});
  _pxCache[name]=`<svg viewBox="0 0 16 16" aria-hidden="true" shape-rendering="crispEdges">${rects}</svg>`;}
 return `<span class="px-ico${cls?" "+cls:""}" aria-hidden="true">${_pxCache[name]}</span>`;}
const ico=(name,emoji,cls)=>`<span class="emo" aria-hidden="true">${emoji}</span>`+px(name,cls);
const CAT_PX={"design-ui-ux":"palette","ai-coding":"laptop","marketing-content":"megaphone","ai-agents":"robot","3d-rendering":"cube","ai-models-tools":"flask","product-management":"compass","business-startups":"rocket","parenting-childcare":"baby",other:"box"};
const SUB_PX={"ui-motion":"sparkles","animation-style-menus":"film","ui-ux-patterns":"puzzle","poster-graphic":"picture","video-editing":"scissors","web-design":"globe","dashboard-dataviz":"chart","other-design":"masks"};
/* static HTML icon slots (tabs, banners, filter labels) */
document.querySelectorAll("[data-px]").forEach(el=>{el.outerHTML=px(el.dataset.px);});
const JEV_FALLBACK={auto_categorised:20,fallback_to_claude:2,audit_progress:20,audit_target:25,confidence_threshold:0.85,criteria_version:"v2.1",as_of:"2027-01-02"};
const CAT_ICON={"design-ui-ux":"🎨","ai-coding":"💻","marketing-content":"📣","ai-agents":"🤖","3d-rendering":"🧊","ai-models-tools":"🧪","product-management":"🧭","business-startups":"🚀","parenting-childcare":"👶",other:"📦"};
const CAT_COLOR={"design-ui-ux":"#ff5da2","ai-coding":"#38bdf8","marketing-content":"#fbbf24","ai-agents":"#a78bfa","3d-rendering":"#22d3ee","ai-models-tools":"#4ade80",other:"#94a3b8"};
const SUB_ICON={"ui-motion":"✨","animation-style-menus":"🎞️","ui-ux-patterns":"🧩","poster-graphic":"🖼️","video-editing":"✂️","web-design":"🌐","dashboard-dataviz":"📊","other-design":"🎭"};
const THUMB=[["🌅","sunset","linear-gradient(180deg,#7c3aed,#ff9a3d)"],["🏙️","city","linear-gradient(180deg,#1e1b4b,#db2777)"],["🌳","tree","linear-gradient(180deg,#38bdf8,#4ade80)"],["🏔️","mountain","linear-gradient(180deg,#bae6fd,#7c3aed)"],["💻","laptop","linear-gradient(180deg,#312e81,#0891b2)"],["📚","book","linear-gradient(180deg,#581c87,#b45309)"]];
const AV_COLORS=["#fbcfe8","#bae6fd","#bbf7d0","#fde68a","#ddd6fe","#fecaca","#a5f3fc","#fed7aa"];
let entries=[],techniques=[],patterns=[],validation={},pending=[],jev=JEV_FALLBACK;
let filters={q:"",platform:"",category:"",subcategory:"",creator:"",tag:"",sort:"recent"},shown=30;

async function getJSON(path,fallback){
  try{const r=await fetch(RAW+path+bust);if(!r.ok)throw new Error(r.status);return await r.json();}
  catch(e){if(fallback!==undefined)return fallback;throw new Error(path+": "+e.message);}
}
const byId=id=>entries.find(e=>e.reel_id===id);
const dateOf=e=>{const d=new Date(e.processed_at||e.published_at);return isNaN(d)?null:d;};
const dateStr=e=>{const d=dateOf(e);return d?d.toLocaleDateString("en-GB",{day:"numeric",month:"short",year:"numeric"}):"";};
function hash(s){let h=0;for(const c of String(s))h=(h*31+c.charCodeAt(0))>>>0;return h;}
function avatar(name){const n=(name||"?").replace(/^@/,"");const ini=n.split(/[._-]/).filter(Boolean).slice(0,2).map(x=>x[0].toUpperCase()).join("")||"?";
 return `<span class="avatar" style="background:${AV_COLORS[hash(n)%8]}" aria-hidden="true">${esc(ini)}</span>`;}
const TOPIC_IMG=new Set(["ui-motion","animation-style-menus","ui-ux-patterns","poster-graphic","video-editing","web-design","dashboard-dataviz","other-design","ai-coding","ai-agents","ai-models-tools","marketing-content","3d-rendering","design-ui-ux","parenting-childcare","other"]);
const DOMAIN_IMG={"animation-motion":"animation-style-menus","design-ux":"ui-ux-patterns","design":"design-ui-ux","video":"video-editing","product-management":"other","business-startups":"other"};
function topicImg(topic){const t=TOPIC_IMG.has(topic)?topic:(DOMAIN_IMG[topic]||"other");return `assets/${t}.svg`;}
function thumb(e){const[icon,pxName,bg]=THUMB[hash(e.reel_id)%THUMB.length];const topic=e.subcategory||e.category;
 return `<div class="thumb" style="background:${bg}" role="img" aria-label="Retro pixel art for ${esc(topic||"entry")}">${ico(pxName,icon)}<img src="${topicImg(topic)}" alt="" loading="lazy" onerror="this.remove()"><span class="play" aria-hidden="true">${ico("play","▶")}</span></div>`;}
function domainThumb(domain,pxName,icon,bg){return `<div class="thumb" style="background:${bg}" role="img" aria-label="Retro pixel art for ${esc(domain||"topic")}">${ico(pxName,icon)}<img src="${topicImg(domain)}" alt="" loading="lazy" onerror="this.remove()"></div>`;}
function engage(e){const g=e.engagement||{};if(g.likes==null&&g.views==null)return"";
 return `<span class="chip engage">${ico("heart","💗")} ${compact(g.likes)}${g.views!=null?" · "+ico("eye","👁","eye")+" "+compact(g.views):""}</span>`;}
function entryCard(e,rank){
 const rankHtml=rank?`<div class="rank ${rank===2?"silver":rank===3?"bronze":""}">${rank===1?'<span class="crown">'+ico("crown","👑")+'</span>':""}${rank}</div>`:"";
 return `<article class="card">${rankHtml}${thumb(e)}<div class="card-body">
  <h3><a href="${esc(e.source_url)}" target="_blank" rel="noopener">${esc(e.title)}</a></h3>
  <div class="row">${avatar(e.creator_username)}<span>${e.creator_username?"@"+esc(e.creator_username):"creator unknown"} · ${esc(dateStr(e))} · ${esc(e.platform||"")}</span></div>
  <div class="row">${engage(e)}<span class="chip">${px(CAT_PX[e.category]||"box")}${esc(e.category)}</span>${e.subcategory?`<span class="chip gold">${px(SUB_PX[e.subcategory]||"sparkles")}${esc(e.subcategory)}</span>`:""}</div>
 </div></article>`;}

function renderHero(){
 // Level/XP from the live entry count: 200 entries = Lv.05, XP 0/50 to Lv.6.
 const n=entries.length,level=Math.floor(n/50)+1,xp=n%50;
 const hard=(validation.hard_failures||[]).length;
 // 3 pink hearts = 0 hard failures; each hard failure costs a heart.
 const filled=hard===0?3:Math.max(0,3-hard);
 const heart=lost=>`<svg class="heart${lost?" lost":""}" viewBox="0 0 24 20" aria-hidden="true" shape-rendering="crispEdges"><path d="M4 2h6v2h4V2h6v2h2v6h-2v2h-2v2h-2v2h-2v2h-4v-2H8v-2H6v-2H4v-2H2V4h2z"/><rect class="heart-shine" x="5" y="4" width="3" height="3"/></svg>`;
 const hearts=$("hero-hearts");
 hearts.innerHTML=[0,1,2].map(i=>heart(i>=filled)).join("");
 hearts.setAttribute("aria-label",`${filled} of 3 hearts · ${hard} hard failure${hard===1?"":"s"}`);
 hearts.title=hearts.getAttribute("aria-label");
 $("plaque-count").textContent=fmt(n);
 $("xp-label").textContent=`XP ${xp}/50`;
 $("xp-next").textContent=`to Lv.${level+1}`;
 $("xp-fill").style.width=(xp/50*100)+"%";
 $("xp-bar").setAttribute("aria-valuenow",xp);
 $("level-box").textContent=`Lv.${String(level).padStart(2,"0")}`;
}
function renderSnapshot(){
 const design=entries.filter(e=>e.category==="design-ui-ux").length;
 $("design-share").textContent=entries.length?Math.round(design/entries.length*100)+"% design":"";
 const ig=entries.filter(e=>e.platform==="instagram").length,yt=entries.filter(e=>e.platform==="youtube").length;
 $("snapshot-meta").innerHTML=`${fmt(entries.length)} entries · ${ico("camera","📸")} Instagram ${fmt(ig)} · ${ico("play","▶️")} YouTube ${fmt(yt)} · live from index.json`;
 // heatmap last 12 weeks; local date keys (toISOString is UTC and shifts counts a day in IST)
 const dayKey=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,"0")}-${String(d.getDate()).padStart(2,"0")}`;
 const counts={};entries.forEach(e=>{const d=dateOf(e);if(d){const k=dayKey(d);counts[k]=(counts[k]||0)+1;}});
 const today=new Date();today.setHours(0,0,0,0);
 const bucket=c=>c===0?0:c<=4?1:c<=9?2:c<=19?3:c<=49?4:5;
 // mobile / original: Sun–Sat columns
 const end=new Date(today);end.setDate(end.getDate()+(6-end.getDay()));
 const start=new Date(end);start.setDate(start.getDate()-83);
 let html="";
 for(let d=new Date(start);d<=end;d.setDate(d.getDate()+1)){
   const k=dayKey(d),c=d>today?0:(counts[k]||0);
   html+=`<span class="tile t${bucket(c)}" title="${k}: ${c} entries"></span>`;
 }
 $("heatmap").innerHTML=html;
 // desktop: Mon–Sun rows, full-width grid (CSS >=860px; hidden on mobile)
 const endD=new Date(today);endD.setDate(endD.getDate()+((7-endD.getDay())%7));
 const startD=new Date(endD);startD.setDate(startD.getDate()-83);
 let htmlD="",sum=0;
 const dayLabels=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"];
 for(let r=0;r<7;r++){htmlD+=`<span class="hm-daylabel">${dayLabels[r]}</span>`;
   for(let w=0;w<12;w++){const d=new Date(startD);d.setDate(d.getDate()+w*7+r);
     const c=d>today?0:(counts[dayKey(d)]||0);sum+=c;
     const label=d.toLocaleDateString("en-GB",{weekday:"short",day:"numeric",month:"short",year:"numeric"});
     htmlD+=`<span class="tile t${bucket(c)}" title="${label}: ${c} ${c===1?"entry":"entries"}"></span>`;}}
 $("heatmap-desktop").innerHTML=htmlD;
 $("heatmap-pill").textContent=sum===entries.length
   ?`Last 12 weeks · ${fmt(sum)} entries`
   :`Last 12 weeks · ${fmt(sum)} of ${fmt(entries.length)} entries`;
}
function renderKpis(){
 const creators=new Set(entries.map(e=>e.creator_username).filter(Boolean)).size;
 const hard=(validation.hard_failures||[]).length;
 const kpis=[
  ["👥","people",creators,"Creators","purple",""], ["🧩","puzzle",techniques.length,"Techniques","blue","intelligence"],
  ["🔁","loop",patterns.length,"Published patterns","teal","intelligence"],
  ["🗄️","cabinet",validation.raw_extractions??"—","Raw extractions","sand",""],
  ["📋","clipboard",validation.pending_review_extractions??pending.length,"Pending review","pink","quality-pending"],
  ["⚠️","warning",(validation.needs_review_reels||[]).length,"Needs review","amber","quality-needs"],
  ["✅","check",(validation.saturated_formula_reels||[]).length,"Saturated formula","mint","quality-saturated"],
  ["🛡️","shield",hard,"Hard failures",hard?"hard-bad":"lilac",""]];
 $("kpis").innerHTML=kpis.map(([icon,pxName,num,lab,cls,act])=>
  `<button type="button" class="kpi ${cls}" data-act="${act}"><span class="icon" aria-hidden="true">${ico(pxName,icon)}</span>
   <span><span class="num">${fmt(num)}</span><br><span class="lab">${lab}</span></span>${act?'<span class="chev" aria-hidden="true">'+ico("chevron","›")+'</span>':""}</button>`).join("");
 $("kpis").querySelectorAll("[data-act]").forEach(b=>b.onclick=()=>{
   const a=b.dataset.act;if(!a)return;
   if(a==="intelligence")scrollToEl(document.querySelector("#intelligence"));
   else showQuality(a.replace("quality-",""));});
}
function barRows(el,rows,onPick){
 const max=Math.max(1,...rows.map(r=>r.count));
 el.innerHTML=rows.map(r=>`<button type="button" class="bar-row" data-v="${esc(r.value)}">
  <span class="bar-lab">${r.icon?ico(r.px,r.icon):""} ${esc(r.label)}</span>
  <span class="bar-track"><span class="bar-fill" style="display:block;width:${Math.max(2,r.count/max*100)}%;background:${r.color}"></span></span>
  <span class="bar-val">${fmt(r.count)} · ${r.share}%</span></button>`).join("");
 el.querySelectorAll(".bar-row").forEach(b=>b.onclick=()=>onPick(b.dataset.v));
}
function renderCharts(){
 const cats={};entries.forEach(e=>cats[e.category]=(cats[e.category]||0)+1);
 barRows($("category-chart"),Object.entries(cats).sort((a,b)=>b[1]-a[1]).map(([c,n])=>(
  {value:c,label:c,icon:CAT_ICON[c]||"📦",px:CAT_PX[c]||"box",count:n,share:Math.round(n/entries.length*100),color:CAT_COLOR[c]||"#a78bfa"})),
  v=>{filters.category=v;syncControls();renderBrowse();scrollToEl($("entries"));});
 const design=entries.filter(e=>e.category==="design-ui-ux");
 const subs={};design.forEach(e=>{if(e.subcategory)subs[e.subcategory]=(subs[e.subcategory]||0)+1;});
 barRows($("subcategory-chart"),Object.entries(subs).sort((a,b)=>b[1]-a[1]).map(([c,n])=>(
  {value:c,label:c,icon:SUB_ICON[c]||"🎨",px:SUB_PX[c]||"palette",count:n,share:design.length?Math.round(n/design.length*100):0,color:"#ff5da2"})),
  v=>{filters.category="design-ui-ux";filters.subcategory=v;syncControls();renderBrowse();scrollToEl($("entries"));});
}
function renderRecent(){
 $("recent-list").innerHTML=[...entries].sort((a,b)=>dateOf(b)-dateOf(a)).slice(0,6).map(e=>entryCard(e)).join("");
}
function renderLoved(){
 const liked=entries.filter(e=>e.engagement&&e.engagement.likes!=null);
 const viewed=entries.filter(e=>e.engagement&&e.engagement.views!=null);
 $("loved-meta").textContent=`Likes known for ${fmt(liked.length)} of ${fmt(entries.length)} entries · views for ${fmt(viewed.length)} of ${fmt(entries.length)} · metrics captured at extraction time.`;
 $("loved-list").innerHTML=[...liked].sort((a,b)=>b.engagement.likes-a.engagement.likes).slice(0,6)
   .map((e,i)=>entryCard(e,i+1)).join("");
}
function creatorStats(){
 const map={};entries.forEach(e=>{if(e.creator_username)(map[e.creator_username]=map[e.creator_username]||[]).push(e);});
 return Object.entries(map).map(([name,list])=>{
   const focus={};list.forEach(e=>{const k=e.subcategory||e.category;focus[k]=(focus[k]||0)+1;});
   const top=Object.entries(focus).sort((a,b)=>b[1]-a[1])[0];
   return{name,list,count:list.length,focus:top?top[0]:"mixed",all:top&&top[1]===list.length};})
  .sort((a,b)=>b.count-a.count||a.name.localeCompare(b.name));
}
function renderLeaderboard(){
 const cs=creatorStats(),repeat=cs.filter(c=>c.count>1),one=cs.filter(c=>c.count===1);
 const repeatEntries=repeat.reduce((s,c)=>s+c.count,0),unknown=entries.filter(e=>!e.creator_username).length;
 $("creator-meta").textContent=`${fmt(cs.length)} creators · ${fmt(repeat.length)} repeat creators hold ${fmt(repeatEntries)} of ${fmt(entries.length)} entries (${entries.length?Math.round(repeatEntries/entries.length*100):0}%) · ${fmt(one.length)} one-hit creators · ${fmt(unknown)} entr${unknown===1?"y has":"ies have"} no creator recorded.`;
 $("creator-stats").innerHTML=[[cs.length,"Creators"],[repeat.length,"Repeat creators"],[one.length,"One-hit creators"],[unknown,"No creator recorded"]]
   .map(([n,l])=>`<div class="mini"><b>${fmt(n)}</b>${l}</div>`).join("");
 $("leaderboard").innerHTML=cs.slice(0,10).map((c,i)=>`<button type="button" class="lb-row" data-creator="${esc(c.name)}">
   <span class="rank ${i===1?"silver":i===2?"bronze":""}">${i===0?'<span class="crown">'+ico("crown","👑")+'</span>':""}${i+1}</span>${avatar(c.name)}
   <span><span class="lb-name">@${esc(c.name)}</span><br><span class="lb-focus">${c.all?"all":"mostly"} ${esc(c.focus)}</span></span>
   <span class="chip lb-chip">${px(SUB_PX[c.focus]||CAT_PX[c.focus]||"sparkles")}${esc(c.focus)}</span><span class="count">${c.count}</span><span aria-hidden="true">${ico("chevron","›")}</span></button>`).join("");
 $("leaderboard").querySelectorAll("[data-creator]").forEach(b=>b.onclick=()=>{
   filters.creator=b.dataset.creator;syncControls();renderBrowse();scrollToEl($("entries"));});
}
function filtered(){
 let list=entries.filter(e=>{
  if(filters.platform&&e.platform!==filters.platform)return false;
  if(filters.category&&e.category!==filters.category)return false;
  if(filters.subcategory&&e.subcategory!==filters.subcategory)return false;
  if(filters.creator&&e.creator_username!==filters.creator)return false;
  if(filters.tag&&!(e.tags||[]).includes(filters.tag))return false;
  if(filters.q){const hay=(e.title+" "+(e.summary||"")+" "+(e.tags||[]).join(" ")+" "+(e.creator_username||"")).toLowerCase();
    if(!hay.includes(filters.q.toLowerCase()))return false;}
  return true;});
 if(filters.sort==="likes")list.sort((a,b)=>(b.engagement?.likes??-1)-(a.engagement?.likes??-1));
 else if(filters.sort==="views")list.sort((a,b)=>(b.engagement?.views??-1)-(a.engagement?.views??-1));
 else list.sort((a,b)=>dateOf(b)-dateOf(a));
 return list;
}
function renderBrowse(){
 const list=filtered();
 $("browse-count").textContent=`${fmt(list.length)} of ${fmt(entries.length)} entries`;
 $("browse-list").innerHTML=list.slice(0,shown).map(e=>entryCard(e)).join("");
 $("browse-empty").hidden=list.length>0;
 $("show-more").hidden=list.length<=shown;
 $("show-more").textContent=`Show more (${fmt(list.length-shown)} remaining)`;
}
function syncControls(){
 $("search").value=filters.q;$("sort").value=filters.sort;
 $("creator-filter").value=filters.creator;$("tag-filter").value=filters.tag;$("subcategory-filter").value=filters.subcategory;
 document.querySelectorAll("#platform-pills .pill-btn").forEach(b=>b.setAttribute("aria-pressed",b.dataset.v===filters.platform));
 document.querySelectorAll("#category-pills .pill-btn").forEach(b=>b.setAttribute("aria-pressed",b.dataset.v===filters.category));
}
function buildControls(){
 const ig=entries.filter(e=>e.platform==="instagram").length,yt=entries.filter(e=>e.platform==="youtube").length;
 $("platform-pills").innerHTML=[["",`All Platforms · ${entries.length}`],["instagram",ico("camera","📸")+` Instagram · ${ig}`],["youtube",ico("play","▶️")+` YouTube · ${yt}`]]
  .map(([v,l])=>`<button type="button" class="pill-btn" data-v="${v}" aria-pressed="${v===""}">${l}</button>`).join("");
 const cats=[...new Set(entries.map(e=>e.category))].sort();
 $("category-pills").innerHTML=[["","All categories"],...cats.map(c=>[c,c])]
  .map(([v,l])=>`<button type="button" class="pill-btn" data-v="${esc(v)}" aria-pressed="${v===""}">${v?px(CAT_PX[v]||"box"):""}${esc(l)}</button>`).join("");
 const creators=[...new Set(entries.map(e=>e.creator_username).filter(Boolean))].sort();
 $("creator-filter").innerHTML='<option value="">@username</option>'+creators.map(c=>`<option>@${esc(c)}</option>`).join("");
 // creator option values need bare names
 [...$("creator-filter").options].forEach(o=>{if(o.text.startsWith("@")&&o.text!=="@username")o.value=o.text.slice(1);});
 const tagCount={};entries.forEach(e=>(e.tags||[]).forEach(t=>tagCount[t]=(tagCount[t]||0)+1));
 const tags=Object.entries(tagCount).sort((a,b)=>b[1]-a[1]).slice(0,80).map(x=>x[0]);
 $("tag-filter").innerHTML='<option value="">e.g. claude</option>'+tags.map(t=>`<option>${esc(t)}</option>`).join("");
 const subs=[...new Set(entries.map(e=>e.subcategory).filter(Boolean))].sort();
 $("subcategory-filter").innerHTML='<option value="">All subcategories</option>'+subs.map(s=>`<option>${esc(s)}</option>`).join("");
 document.querySelectorAll("#platform-pills .pill-btn").forEach(b=>b.onclick=()=>{filters.platform=b.dataset.v;shown=30;syncControls();renderBrowse();});
 document.querySelectorAll("#category-pills .pill-btn").forEach(b=>b.onclick=()=>{filters.category=b.dataset.v;shown=30;syncControls();renderBrowse();});
 $("search").oninput=e=>{filters.q=e.target.value;shown=30;renderBrowse();};
 $("sort").onchange=e=>{filters.sort=e.target.value;renderBrowse();};
 $("creator-filter").onchange=e=>{filters.creator=e.target.value;shown=30;renderBrowse();};
 $("tag-filter").onchange=e=>{filters.tag=e.target.value;shown=30;renderBrowse();};
 $("subcategory-filter").onchange=e=>{filters.subcategory=e.target.value;shown=30;renderBrowse();};
 $("clear-filters").onclick=()=>{filters={q:"",platform:"",category:"",subcategory:"",creator:"",tag:"",sort:"recent"};shown=30;syncControls();renderBrowse();};
 $("show-more").onclick=()=>{shown+=30;renderBrowse();};
}
function renderIntelligence(){
 $("intel-meta").textContent=`${fmt(techniques.length)} consolidated techniques and ${fmt(patterns.length)} published patterns distilled from the entries.`;
 $("tab-patterns").innerHTML=`${ico("puzzle","🧩")} ${patterns.length} Published Patterns`;
 $("tab-techniques").innerHTML=`${ico("bricks","🧱")} ${techniques.length} Techniques`;
 const sorted=[...patterns].sort((a,b)=>(b.source_reels||[]).length-(a.source_reels||[]).length);
 $("pattern-list").innerHTML=sorted.map(p=>`<article class="card">
   ${domainThumb(p.domain,"loop","🔁","linear-gradient(180deg,#581c87,#db2777)")}
   <div class="card-body"><div class="row"><span class="chip gold">${esc((p.status||"recurring").toUpperCase())}</span><span class="chip">${esc(p.domain)}</span></div>
   <h3 class="pattern-title">${esc(p.name)}</h3><p>${esc(p.description)}</p>
   <div class="row"><span class="chip pink">${ico("bricks","🧱")} ${fmt((p.source_reels||[]).length)} sources</span></div></div></article>`).join("");
 const ts=[...techniques].sort((a,b)=>(b.source_reels||[]).length-(a.source_reels||[]).length);
 $("technique-list").innerHTML=ts.map(t=>`<article class="card">
   ${domainThumb(t.domain,"puzzle","🧩","linear-gradient(180deg,#1e3a8a,#0891b2)")}
   <div class="card-body"><div class="row"><span class="chip">${esc(t.domain)}</span>${(t.source_reels||[]).length<=2?'<span class="chip gold">thin evidence</span>':""}</div>
   <h3>${esc(t.name)}</h3><p>${esc(t.description)}</p>
   <div class="row"><button type="button" data-tech="${esc(t.id)}">${ico("bricks","🧱")} ${fmt((t.source_reels||[]).length)} evidence entries ${ico("chevron","›")}</button>
   <span class="chip">confidence ${esc(t.confidence)}</span><span class="chip">${esc(t.complexity||"")}</span></div></div></article>`).join("");
 $("technique-list").querySelectorAll("[data-tech]").forEach(b=>b.onclick=()=>drillTechnique(b.dataset.tech));
 $("tab-patterns").onclick=()=>setIntelTab(true);
 $("tab-techniques").onclick=()=>setIntelTab(false);
}
function setIntelTab(patternsOn){
 $("tab-patterns").setAttribute("aria-pressed",patternsOn);
 $("tab-techniques").setAttribute("aria-pressed",!patternsOn);
 $("pattern-list").hidden=!patternsOn;$("technique-list").hidden=patternsOn;$("drilldown").hidden=true;
}
function drillTechnique(id){
 const t=techniques.find(x=>x.id===id);if(!t)return;
 const list=(t.source_reels||[]).map(byId).filter(Boolean);
 $("drilldown").hidden=false;
 $("drilldown").innerHTML=`<h3>${esc(t.name)} — ${fmt(list.length)} evidence entries</h3><div class="cards">${list.map(e=>entryCard(e)).join("")||"<p>No evidence entries yet.</p>"}</div>`;
 scrollToEl($("drilldown"));
}
function qualitySets(){
 return{needs:validation.needs_review_reels||[],zero:validation.zero_technique_reels||[],
        saturated:validation.saturated_formula_reels||[]};
}
function renderQuality(){
 const q=qualitySets();
 const byTech={};pending.forEach(p=>byTech[p.technique_name]=(byTech[p.technique_name]||0)+1);
 const topPending=Object.entries(byTech).sort((a,b)=>b[1]-a[1]).slice(0,5);
 const cards=[["needs","⚠️","warning","Needs review",q.needs.length,"Incomplete or limited-extraction sources."],
  ["zero","🧩","puzzle","No technique yet",q.zero.length,"Entries with zero consolidated techniques."],
  ["saturated","✅","check","Saturated formula",q.saturated.length,"Style-menu / comment-gate formula entries."],
  ["pending","📋","clipboard","Pending review",validation.pending_review_extractions??pending.length,
   "Below-floor alias hits, preserved not counted. Top: "+topPending.map(([n,c])=>`${n} ×${c}`).join(", ")]];
 $("quality-list").innerHTML=cards.map(([key,icon,pxName,lab,n,blurb])=>`<article class="card">
   <div class="thumb" style="background:linear-gradient(180deg,#3b1470,#7c3aed)" aria-hidden="true">${ico(pxName,icon)}</div>
   <div class="card-body"><h3>${lab}</h3><p>${esc(blurb)}</p>
   <div class="row"><button type="button" data-q="${key}">${fmt(n)} entries ${ico("chevron","›")}</button></div></div></article>`).join("");
 $("quality-list").querySelectorAll("[data-q]").forEach(b=>b.onclick=()=>showQuality(b.dataset.q));
}
function showQuality(key){
 const q=qualitySets();const detail=$("quality-detail");detail.hidden=false;
 if(key==="pending"){
   const byTech={};pending.forEach(p=>byTech[p.technique_name]=(byTech[p.technique_name]||0)+1);
   const rows=Object.entries(byTech).sort((a,b)=>b[1]-a[1]);
   const max=Math.max(1,...rows.map(r=>r[1]));
   detail.innerHTML=`<h3>Pending review by technique (${fmt(pending.length)})</h3>`+rows.map(([n,c])=>
     `<div class="bar-row" style="cursor:default"><span class="bar-lab">${esc(n)}</span>
      <span class="bar-track"><span class="bar-fill" style="display:block;width:${c/max*100}%;background:#ff5da2"></span></span>
      <span class="bar-val">×${c}</span></div>`).join("");
 }else{
   const ids=q[key]||[];const list=ids.map(byId).filter(Boolean);
   detail.innerHTML=`<h3>${esc(key)} — ${fmt(ids.length)} entries</h3><div class="cards">${list.map(e=>entryCard(e)).join("")}</div>`;
 }
 scrollToEl(detail);
}
function renderJev(){
 $("jev-meta").textContent=`as of ${jev.as_of||""} · view-only public snapshot, updated on each ingest`;
 const cards=[["🧱","bricks",jev.auto_categorised,"Auto-categorised"],["⚡","bolt",jev.fallback_to_claude,"Fallback to Muse"],
  ["🎯","target","≥"+Number(jev.confidence_threshold).toFixed(2),"Confidence threshold"],["</>","code",jev.criteria_version,"Criteria"]];
 $("jev-grid").innerHTML=cards.map(([icon,pxName,num,lab])=>`<div class="jev-card"><span class="icon" aria-hidden="true">${ico(pxName,icon)}</span>
   <span><span class="num">${esc(num)}</span><br><span class="lab">${lab}</span></span></div>`).join("");
 const done=jev.audit_progress,target=jev.audit_target,pct=target?Math.round(done/target*100):0;
 const segs=Array.from({length:target},(_,i)=>`<i class="${i<done?"on":""}"></i>`).join("");
 $("jev-audit").innerHTML=`<div class="row"><span aria-hidden="true">${ico("clipboard","📋")}</span><strong class="pixel" style="color:var(--gold)">BLIND AUDIT PROGRESS</strong>
   <span class="chip pink" style="margin-left:auto">${done} / ${target} (${pct}%)</span></div>
   <div class="segments" role="progressbar" aria-valuenow="${done}" aria-valuemax="${target}">${segs}</div>
   <p class="meta" style="margin:0">${ico("flag","🚩")} ${Math.max(0,target-done)} more auto decisions until the blind accuracy audit.</p>`;
}
async function main(){
 try{
  const[index,tech,pat,val,pend,jevData]=await Promise.all([
   getJSON("index.json"),getJSON("intelligence/taxonomy/techniques.json"),
   getJSON("intelligence/taxonomy/patterns.json"),
   getJSON("intelligence/reports/validation/validation-report.json",{}),
   getJSON("intelligence/reports/extraction/pending-review-extractions.json",{pending_review_extractions:[]}),
   getJSON("jev-stats.json",JEV_FALLBACK)]);
  entries=index.reels||index.entries||[];
  techniques=tech.techniques||[];patterns=pat.patterns||[];validation=val||{};
  pending=pend.pending_review_extractions||[];jev=jevData||JEV_FALLBACK;
  renderHero();renderSnapshot();renderKpis();renderCharts();renderRecent();renderLoved();
  renderLeaderboard();buildControls();renderBrowse();renderIntelligence();renderQuality();renderJev();
  $("status").textContent=`Live · ${fmt(entries.length)} entries · updated ${index.updated_at?new Date(index.updated_at).toLocaleString("en-IN",{timeZone:"Asia/Kolkata"})+" IST":""}`;
 }catch(err){
  $("status").textContent="";
  const e=$("error");e.hidden=false;
  e.innerHTML=`<strong>Couldn't load live data.</strong> ${esc(err.message)} <button type="button" onclick="location.reload()">Retry</button>`;
 }
}
main();

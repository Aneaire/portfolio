#!/usr/bin/env python3
"""Rebuild Angelo's resume in HTML at the measured Canva geometry."""
import pathlib, shutil

OUT = pathlib.Path("/tmp/opencode/resume")
PHOTO = OUT / "photo-000.png"

SUMMARY = (
    "Full-stack developer, four years at Expert Solution Outsourcing, building "
    "internal tools and automation for operations teams. Next.js and Node on the "
    "front, n8n or Zapier holding together systems that were never built to talk. "
    "Recent work: HiGantic, a SaaS for building custom AI agents, and Hometown AI, "
    "a RAG platform that role-plays sales calls and answers staff questions from "
    "company documents. I write the spec before the build and stay on the client "
    "call until it ships. I work in Claude Code and Cursor daily, so cycles stay "
    "short and diffs stay reviewable."
)

WORK = [
    ("HiGantic",
     "an agent-builder SaaS: conversational agent creation, 50+ tools, persistent memory, multi-model loop."),
    ("Hometown AI",
     "RAG over company SOPs, plus a sales-training mode that role-plays homeowner objections."),
    ("Hometown Roofing",
     "rebuilt a Wix site as a custom React app; n8n lead capture and drip campaigns."),
    ("WellChat AI",
     "Gemini dual-persona mental-health platform with crisis detection and PayMongo billing."),
    ("ANEAIRE Coding Agent",
     "internal agent grounded in the team's own codebase conventions and tooling."),
    ("n8n Automation Suite",
     "webhook forms, quote handlers, and report generators on Railway, replacing manual entry."),
]

EXP = [
    "Build and maintain internal tools and client-facing web apps in React, Next.js, Node, and TypeScript, from data schema through deploy.",
    "Designed the RAG and agent layer behind Hometown AI: document ingestion, chunking, embedding, and retrieval over company SOPs and FAQs.",
    "Built the sales-training mode there, where the assistant role-plays a homeowner across cold calls, door knocks, and insurance claims so reps practise before the field.",
    "Added an evaluation pass before rollout: test sets and regression checks on retrieval quality, so answers were measured rather than assumed.",
    "Automate business handoffs with n8n, Zapier, and Google Cloud Functions, covering form intake, CRM updates, billing events, and internal notifications.",
    "Own integrations end to end: REST and webhook work for Stripe, PayMongo, HubSpot, and Google Workspace, including failure handling and retries.",
    "Feed HubSpot and Salesforce from site forms, keeping lead and lifecycle data in sync without manual export.",
    "Run deploys and monitoring on Vercel and Railway; most releases ship without a manual step, and failures surface before a client notices.",
    "Deployed an internal coding agent grounded in the team's own conventions, so new developers get context-aware help from day one.",
    "Work daily in Claude Code and Cursor, keeping AI output reviewable with small diffs, tests, and a written spec before the first prompt.",
    "Rebuilt a client's Wix site as a custom React build, migrating every page and wiring n8n lead capture and drip campaigns in place of manual outreach.",
    "Set up PostHog event tracking on client builds, so usage and performance questions get answered from data instead of opinion.",
    "Review PRs and set the front-end patterns the rest of the team builds on, and write the handoff notes when a project ships.",
]

PROJECTS = [
    ("HiGantic",
     "AI agent builder. Conversational agent creation, 50+ tools, autonomous workspaces, Slack and Notion integrations. React 19, Convex, Hono, AI SDK."),
    ("Hometown AI",
     "internal RAG platform for a roofing company: sales-training role-play, grounded knowledge base, public API over the same index."),
    ("WellChat AI",
     "mental-health companion with dual-persona Gemini routing, crisis detection, PayMongo subscriptions. React 19, Convex, Clerk."),
    ("Slick Custom Auto",
     "cinematic site for a Dubai custom-build and mobile-maintenance workshop: scroll-driven hero, finish study, WhatsApp enquiry. React, Vite, GSAP; Vercel."),
    ("n8n Automation Suite",
     "production workflows on Railway: lead capture, quote handlers, booking reports, drip campaigns."),
]

AIWORK = [
    ("RAG pipelines", "chunking, embedding, and retrieval over company SOPs, with grounded answers and source citations."),
    ("Agentic loops", "tool calling, persistent memory, and multi-model routing through the Vercel AI SDK and Claude."),
    ("Workflow automation", "webhook-triggered n8n and Zapier flows replacing manual entry across CRM and billing."),
    ("Evaluation", "test sets and regression checks before rollout, so retrieval quality is measured rather than assumed."),
]

TOOLS = [
    ("Languages:", "TypeScript, JavaScript, SQL"),
    ("Frontend:", "React, Next.js, React Native, Tailwind CSS, shadcn/ui, Framer Motion"),
    ("Backend &amp; APIs:", "Node.js, Hono, Express.js, REST APIs, webhooks, Google Cloud Functions"),
    ("AI &amp; Automation:", "Vercel AI SDK, Claude, Gemini, RAG systems, agentic workflows, n8n, Zapier"),
    ("Data &amp; Infrastructure:", "PostgreSQL, Convex, Supabase, Pinecone, Docker, Vercel, Railway"),
    ("Integrations &amp; Analytics:", "Google Workspace APIs, Stripe, PayMongo, HubSpot, PostHog"),
]

EXTRA = [
    ("SchoolSync Scheduler", "class scheduling for schools: conflict-free assignment of courses, teachers, rooms. Next.js, Drizzle, Turso."),
    ("Fran&ccedil;ois Portfolio", "cinematic portfolio for a multimedia specialist: video showreel, service listings, testimonials. Next.js."),
    ("Noonu / Moonu", "anime and manga apps with server-side caching and cookie-based progress tracking. Next.js, TanStack Query."),
    ("Personalized Gallery", "T3-stack image gallery with Postgres, Drizzle, and PostHog analytics. Deployed on Vercel."),
]

def bullets(items, cls=""):
    return "".join(f'<li class="{cls}">{b}</li>' for b in items)

def toolrows(items):
    return "".join(f'<li><b>{n}</b> {d}</li>' for n, d in items)

def namebullets(items):
    return "".join(f'<li><b>{n}</b> &mdash; {d}</li>' for n, d in items)

HTML = f"""<!doctype html>
<html><head><meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,500;0,700;1,700&family=Poppins:wght@700&display=swap" rel="stylesheet">
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family:'Montserrat',sans-serif; -webkit-font-smoothing:antialiased; }}
  .page {{ width:210mm; height:297mm; position:relative; overflow:hidden; page-break-after:always; }}
  .page:last-child {{ page-break-after:auto; }}

  /* ---------- page 1 sidebar ---------- */
  .side {{ position:absolute; left:0; top:0; width:82.9mm; height:297mm; background:#fff; color:#111;
           padding:12mm 4.5mm 8mm 5.6mm; }}
  .photo {{ width:71.7mm; height:69.5mm; object-fit:cover; display:block; margin:0 auto 9mm; }}
  .s-h {{ font-family:'Poppins',sans-serif; font-size:18pt; font-weight:700; letter-spacing:.1pt;
          margin:0 0 3.2mm; }}
  .contact {{ list-style:none; font-size:8.7pt; line-height:1.45; }}
  .contact li {{ display:flex; gap:2.6mm; margin-bottom:2.6mm; }}
  .contact .ic {{ width:3.6mm; flex:none; }}
  .contact a {{ color:#111; text-decoration:none; }}
  .comp {{ list-style:none; font-size:8.9pt; line-height:1.42; margin-top:1mm; }}
  .comp li {{ position:relative; padding-left:3.6mm; margin-bottom:2.5mm; }}
  .comp li:before {{ content:""; position:absolute; left:0; top:1.55mm; width:1.3mm; height:1.3mm;
                     border-radius:50%; background:#111; }}
  .refs {{ font-size:8.4pt; line-height:1.45; margin-top:1mm; }}
  .refs .nm {{ font-weight:700; }}
  .refs .mail {{ font-size:7.6pt; white-space:nowrap; }}

  /* ---------- page 1 main ---------- */
  .main {{ position:absolute; left:82.9mm; top:0; width:127.1mm; height:297mm; background:#0c0c0c;
           color:#fff; padding:10.4mm 8.4mm 8.5mm 5.3mm; display:flex; flex-direction:column; }}
  .name {{ font-family:'Poppins',sans-serif; font-size:27pt; font-weight:700; letter-spacing:.6pt;
           text-align:center; line-height:1.05; }}
  .role {{ font-size:12.4pt; font-weight:700; font-style:italic; text-align:center; margin-top:1.2mm; }}
  .h {{ font-size:11.6pt; font-weight:700; font-style:italic; margin:8.4mm 0 1.4mm; }}
  .h.caps {{ font-style:normal; letter-spacing:.55pt; font-size:10.6pt; text-transform:uppercase; }}
  .body {{ font-size:8.6pt; line-height:12.6pt; text-align:justify; }}
  ul.b {{ list-style:none; margin-top:1.2mm; }}
  ul.b li {{ position:relative; padding-left:3.5mm; font-size:8.6pt; line-height:12.6pt;
             margin-bottom:.5mm; }}
  ul.b li:before {{ content:""; position:absolute; left:.4mm; top:2mm; width:1.1mm; height:1.1mm;
                    border-radius:50%; background:#fff; }}
  .jobh {{ font-size:9.6pt; margin-top:2.4mm; line-height:1.35; }}
  .jobh .dates {{ display:block; }}
  .edu-wrap {{ margin-top:auto; }}
  .edu-wrap .h {{ margin-top:0; }}
  .edu {{ margin-top:1.2mm; padding-top:2.6mm; border-top:.45pt solid rgba(255,255,255,.55); font-size:8.9pt; line-height:1.45; }}
  .edu .deg {{ font-weight:700; }}

  /* ---------- page 2 ---------- */
  .p2 {{ background:#fff; color:#111; padding:8.8mm 8.4mm 0 8.8mm; }}
  .p2 .h2 {{ font-family:'Poppins',sans-serif; font-size:17.5pt; font-weight:700; letter-spacing:.3pt;
             text-transform:uppercase; margin:0 0 2.6mm; }}
  .p2 ul {{ list-style:none; margin-bottom:5.4mm; }}
  .p2 li {{ position:relative; padding-left:5mm; font-size:12.1pt; line-height:17pt; }}
  .p2 li:before {{ content:""; position:absolute; left:1.2mm; top:2.9mm; width:1.5mm; height:1.5mm;
                   border-radius:50%; background:#111; }}
</style></head>
<body>

<!-- ============ PAGE 1 ============ -->
<div class="page">
  <div class="side">
    <img class="photo" src="photo-000.png" alt="">
    <div class="s-h">CONTACT</div>
    <ul class="contact">
      <li><span class="ic">&#9993;</span><a href="mailto:gelosantiago.dev@gmail.com">gelosantiago.dev@gmail.com</a></li>
      <li><span class="ic">&#128222;</span>09757051714</li>
      <li><span class="ic">&#128205;</span><span>Bacolor, Pampanga,<br>Philippines</span></li>
      <li><span class="ic">&#9679;</span><a href="https://aneaire.xyz">Aneaire</a></li>
      <li><span class="ic">&#127760;</span><a href="https://aneaire.xyz">aneaire.xyz</a></li>
    </ul>

    <div class="s-h" style="margin-top:9mm">CORE COMPETENCIES</div>
    <ul class="comp">
      <li>Full-Stack Development</li>
      <li>Frontend Engineering</li>
      <li>Backend &amp; APIs</li>
      <li>Database Design</li>
      <li>AI Engineering</li>
      <li>Agentic Workflows</li>
      <li>RAG Systems</li>
      <li>Workflow Automation</li>
      <li>System Integration</li>
    </ul>

    <div class="s-h" style="margin-top:11mm">REFERENCES</div>
    <div class="refs">
      <span class="nm">Danny B Cubacub</span> &ndash; Senior Operations Manager<br>
      Expert Solution Outsourcing<br>
      <span class="mail">support@expertsolutionoutsourcing.com</span><br>
      09973710953
    </div>
  </div>

  <div class="main">
    <div class="name">ANGELO SANTIAGO</div>
    <div class="role">Full Stack Developer | AI Workflow</div>

    <div class="h">Professional Summary</div>
    <div class="body">{SUMMARY}</div>

    <div class="h caps">Experience</div>
    <div class="jobh">Software Developer | Expert Solution Outsourcing |
      <span class="dates">2022 &ndash; Present</span></div>
    <ul class="b">{bullets(EXP)}</ul>

    <div class="edu-wrap">
    <div class="h caps">Education</div>
    <div class="edu">
      Don Honorio Ventura Technological University<br>
      <span class="deg">Bachelor of Information Technology</span><br>
      2018 &ndash; 2022
    </div>
    </div>
  </div>
</div>

<!-- ============ PAGE 2 ============ -->
<div class="page p2">
  <div class="h2">Selected Projects</div>
  <ul>{namebullets(PROJECTS)}</ul>

  <div class="h2">AI &amp; Automation</div>
  <ul>{namebullets(AIWORK)}</ul>

  <div class="h2">Tools &amp; Technologies</div>
  <ul>{toolrows(TOOLS)}</ul>

  <div class="h2">Additional Projects</div>
  <ul>{namebullets(EXTRA)}</ul>
</div>

</body></html>
"""

(OUT / "resume.html").write_text(HTML, encoding="utf-8")
print("wrote", OUT / "resume.html")
print("summary chars:", len(SUMMARY))

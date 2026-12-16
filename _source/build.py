#!/usr/bin/env python3
"""Builds the HBC website's pages into site/ from one shared shell."""
from pathlib import Path
from html import escape

OUT = Path(__file__).parent.parent
# a version from the assets' contents goes on every asset URL, so browsers fetch the new files after a rebuild
import hashlib as _hl
ASSET_V = _hl.sha1(b"".join(p.read_bytes() for p in sorted((OUT / "assets").glob("*.css")) + sorted((OUT / "assets").glob("*.js")) + sorted((OUT / "assets/js").glob("*.js")))).hexdigest()[:8]
EMAIL = "d.m.hall@tudelft.nl"
GRANT = "10.010.661"
YEAR = "2026"

MARK = '<img class="hbc-mark" src="assets/brand/hbc-symbol.png" alt="" width="233" height="256">'
ARROW = ('<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/>'
         '<path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>')

NAV = [("index.html", "Project"), ("team.html", "Team"), ("work-packages.html", "Research"),
       ("join.html", "Join us"), ("news.html", "News"), ("publications.html", "Publications"), ("contact.html", "Contact")]
FUNDERS = "Supported by the Dutch Research Council (NWO) and the Swiss National Science Foundation (SNSF)"

# ---------------------------------------------------------------- people
PEOPLE = {
    "schlueter": dict(name="Arno Schlueter", inst="ETH Zurich", role="Principal investigator · Full Professor",
                      lab="Architecture and Building Systems", wp=["WP4"],
                      focus="Integrated building systems, living labs and reinforcement-learning control in occupied buildings."),
    "hoelscher": dict(name="Christoph Hölscher", inst="ETH Zurich", role="Co-investigator · Full Professor",
                      lab="Chair of Cognitive Science", wp=["WP1"],
                      focus="Spatial cognition and how people perceive, interpret and act in complex buildings."),
    "chatzi": dict(name="Eleni Chatzi", inst="ETH Zurich", role="Co-investigator · Full Professor",
                   lab="Chair of Structural Mechanics and Monitoring", wp=["WP2"],
                   focus="Digital twins that fuse sensor data with physics, and structures that sense their own use."),
    "soman": dict(name="Ranjith Soman", inst="TU Delft", role="Co-investigator · Assistant Professor",
                  lab="Digital Construction Lab", wp=["WP2"],
                  focus="Cognitive digital twins and multi-agent systems that explain their reasoning to people."),
    "hall": dict(name="Daniel Hall", inst="TU Delft", role="Co-investigator · Associate Professor",
                 lab="Innovative and Industrialized Construction", wp=["WP3"],
                 focus="Decentralised coordination, commons governance and human–agent teaming in the built environment."),
    "sonta": dict(name="Andrew Sonta", inst="EPFL", role="Project partner · Assistant Professor",
                  lab="ETHOS Lab", wp=["WP1"],
                  focus="Inferring occupant behaviour and social networks in buildings from ambient sensing data."),
    "mavromatidis": dict(name="Georgios Mavromatidis", inst="Empa", role="Project partner · Head of laboratory",
                         lab="Urban Energy Systems Laboratory", wp=["WP3"],
                         focus="Decision-making for low-carbon, resilient urban energy systems, and data governance."),
    "hunhevicz": dict(name="Jens Hunhevicz", inst="Empa", role="Project partner · Scientist",
                      lab="Urban Energy Systems Laboratory", wp=["WP3"],
                      focus="Blockchain and decentralised data protocols for data governance, performance-based contracts and product passports."),
    "nott": dict(name="Benjamin Nott", inst="BLANCO", role="Project partner · Founder",
                 lab="Villa Oxford LivingLab, Acquarossa", wp=["WP5"],
                 focus="Runs the Villa Oxford LivingLab in Ticino, where the HBC system is installed in houses people live in."),
}
ORDER = ["schlueter", "hoelscher", "chatzi", "soman", "hall", "sonta", "mavromatidis", "hunhevicz", "nott"]
LOGO = {"ETH Zurich": "eth", "TU Delft": "tudelft", "EPFL": "epfl", "Empa": "empa", "BLANCO": "blanco"}
INSTITUTIONS = [
    ("ETH Zurich", "Zurich, Switzerland", ["schlueter", "hoelscher", "chatzi"]),
    ("TU Delft", "Delft, the Netherlands", ["soman", "hall"]),
    ("EPFL", "Lausanne, Switzerland", ["sonta"]),
    ("Empa", "Dübendorf, Switzerland", ["mavromatidis", "hunhevicz"]),
    ("BLANCO", "Acquarossa, Switzerland", ["nott"]),
]


def initials(n):
    return "".join(p[0] for p in n.split()[:2])


def portrait(key, cls=""):
    p = PEOPLE[key]
    if p.get("photo", True):
        return f'<img src="assets/people/{key}.jpg" alt="{escape(p["name"])}" width="320" height="400" loading="lazy">'
    return f'<span class="monogram" role="img" aria-label="{escape(p["name"])}">{initials(p["name"])}</span>'


# ---------------------------------------------------------------- work packages
WPS = [
    dict(id="wp1", n="WP1", name="Human Cognition", leads=["hoelscher", "sonta"],
         short="Interfaces that let occupants state goals and trade-offs, and see where the agents stand.",
         abstract=("WP1 captures preferences, constraints and context from occupants. We build conversational and "
                   "dashboard interfaces that turn natural language into structured goals, priorities and acceptable "
                   "trade-offs, and that show the positions of every agent so people can follow agreements and conflicts "
                   "as a decision forms."),
         tasks=[("T1.1", "HBC framework: a typology of interaction modes and their trade-offs in agency, cognitive load and privacy", 1, 12),
                ("T1.2", "Interface design, prototyping and evaluation", 13, 36),
                ("T1.3", "Integration into the ETH ZCBS platform", 25, 36),
                ("T1.4", "Testing in the context of space use and social interaction", 24, 48)],
         dels=[("D1.1", "HBC typology and theoretical framework", "M12"), ("D1.2", "Interface prototypes and evaluation report", "M24"),
               ("D1.3", "ZCBS platform integration and data schemas", "M30"), ("D1.4", "Empirical validation and HBC design guidelines", "M48")]),
    dict(id="wp2", n="WP2", name="Machine Cognition", leads=["soman", "chatzi"],
         short="The building as a federation of agents, each forming an opinion with its reasons.",
         abstract=("WP2 represents the building as a federation of specialised agents for thermal comfort, air quality, "
                   "daylight, energy and occupancy, instead of one monolithic model. Each agent reads the building's state "
                   "through a cognitive digital twin and gives a structured opinion with its rationale. The structure itself "
                   "becomes a privacy-preserving sensor: floor vibrations reveal how spaces are used."),
         tasks=[("T2.1", "Cognitive multi-agent architecture with a semantic knowledge graph", 1, 24),
                ("T2.2", "Structure-as-a-sensor (StaaS) and multi-modal sensing", 1, 36),
                ("T2.3", "Cognitive recommender and adaptive learning", 18, 36),
                ("T2.4", "Integration and validation in ZCBS and the LivingLab", 24, 48)],
         dels=[("D2.1", "Cognitive multi-agent architecture and knowledge framework", "M24"), ("D2.2", "StaaS method and sensing framework", "M36"),
               ("D2.3", "Recommender system for agent proposals", "M36"), ("D2.4", "Integrated twin for sensing, reasoning and action", "M48")]),
    dict(id="wp3", n="WP3", name="Decision Making", leads=["hall", "mavromatidis", "hunhevicz"],
         short="A deliberation engine where people and agents propose, object and agree, with a record of why.",
         abstract=("WP3 builds the engine that coordinates agents across operational, preference and governance decisions "
                   "without a centralised Building Management System. Every agent, human or machine, can submit proposals, objections, "
                   "confidence levels and justifications. We test negotiation protocols and incentive schemes, and add an "
                   "accountability layer so each decision can be traced and explained."),
         tasks=[("T3.1", "Sociotechnical map of actors, authority and conflicts, and governance requirements", 1, 12),
                ("T3.2", "Deliberation protocols and incentive design", 6, 24),
                ("T3.3", "Accountability design and prototype", 12, 24),
                ("T3.4", "Integration and validation in ZCBS and the LivingLab", 24, 48)],
         dels=[("D3.1", "Sociotechnical map and governance requirements", "M12"), ("D3.2", "Deliberation protocols and comparison", "M24"),
               ("D3.3", "Accountability infrastructure prototype", "M24"), ("D3.4", "Integrated deliberation engine and guidelines", "M42")]),
    dict(id="wp4", n="WP4", name="Integration", leads=["schlueter"],
         short="The ETH ZCBS test cell, where comfort agents meet people under controlled conditions.",
         abstract=("WP4 links the decision engine to a real room. In the modular test cell of the ETH ZCBS laboratory, "
                   "with radiant panels, local fans, dynamic shading and an artificial sun in a climate chamber, participants "
                   "experience three regimes: manual control, rule-based control and comfort agents that decide with them. "
                   "Wearable sensors and repeated surveys measure how each one feels and performs."),
         tasks=[("T4.1", "Lab test environment and control infrastructure", 1, 12),
                ("T4.2", "Comparative HBC experiments with participants", 12, 24),
                ("T4.3", "Agent implementation, online learning and transferability", 18, 48)],
         dels=[("D4.1", "Integrated laboratory testbed", "M12"), ("D4.2", "Experimental protocols and comparative dataset", "M24"),
               ("D4.3", "Trained comfort agents and transferability assessment", "M36")]),
    dict(id="wp5", n="WP5", name="Realization", leads=["nott"],
         short="The Villa Oxford LivingLab in Acquarossa, where people live with the system.",
         abstract=("WP5 takes the findings of WP1 to WP3 and the prototype of WP4 into a building people live in: the "
                   "Villa Oxford LivingLab in Acquarossa, Ticino. Environmental, interface and operational sensing, the "
                   "structure-as-a-sensor setup and the governance layer run together, so we can measure coordination, "
                   "energy, engagement and robustness in daily use."),
         tasks=[("T5.1", "Sensing and interface deployment", 1, 24),
                ("T5.2", "StaaS setup in the LivingLab", 1, 24),
                ("T5.3", "Systems integration and testing of the building management system", 18, 45),
                ("T5.4", "Observations, data collection and benchmarking", 24, 48)],
         dels=[("D5.1", "Sensing environment", "M24"), ("D5.2", "Privacy-preserving sensing system", "M24"),
               ("D5.3", "Integrated twin and governance system", "M30"), ("D5.4", "LivingLab integration and validation report", "M42")]),
]

WHAT = {
    "wp1": ["Map how occupants can take part: chat, dashboards and voice, or implicit sensing that asks nothing of them.",
            "Build interfaces that turn what people say into goals, priorities and acceptable trade-offs.",
            "Show every agent's position so people can follow agreements and conflicts as a decision forms.",
            "Test the interfaces in the ZCBS lab and, with EPFL, in how people share and use space."],
    "wp2": ["Give comfort, air quality, daylight, energy and occupancy each its own agent, with a shared knowledge graph as memory.",
            "Use the structure as a sensor: floor vibrations reveal how spaces are used without cameras.",
            "Let agents propose actions with their reasons, and learn from how occupants respond."],
    "wp3": ["Map who decides what in a building, where authority sits and where goals conflict.",
            "Design negotiation protocols and incentives so people and agents can propose, object and agree.",
            "Log every decision with its reasons, so anyone can trace why the building acted."],
    "wp4": ["Set up the ETH ZCBS test cell with radiant panels, local fans, dynamic shading and an artificial sun.",
            "Run participant studies that compare manual control, rule-based control and comfort agents.",
            "Train comfort agents that learn online and check that they carry over to other rooms."],
    "wp5": ["Install sensing, interfaces and the structure-as-a-sensor setup in the Villa Oxford LivingLab.",
            "Run the full system in daily life, with people living in the houses.",
            "Measure coordination, energy, engagement and robustness against today's building control."],
}

POSITIONS = [
    ("PhD position", "Human–Machine Coordination in Intelligent Buildings", "hall", "TU Delft", "https://careers.tudelft.nl/job/Delft-PhD-Position-Human-Machine-Coordination-in-Intelligent-Buildings-2628-CD/1379468957/",
     "How occupants and machine agents share decisions in a building, and which rules make that coordination fair and accountable."),
    ("PhD position", "Multi-Agent Systems for Human–Building Coordination", "soman", "TU Delft", "https://careers.tudelft.nl/job/Delft-PhD-Position-Multi-Agent-Systems-for-Human-Building-Coordination-2628-CD/1379623057/",
     "Cognitive building agents that read a digital twin, form opinions with reasons and negotiate with the people inside."),
    ("PhD position", "Human–Building Coordination and experimental validation", "schlueter", "ETH Zurich", "https://www.jobs.ethz.ch/job/view/JOPG_ethz_XhxHCHZbtiSU1t7aMX",
     "Experiments in the ETH ZCBS test cell that compare manual control, rule-based control and comfort agents with participants."),
    ("Postdoc", "Postdoctoral Researcher and Project Coordinator", "schlueter", "ETH Zurich", "https://www.jobs.ethz.ch/job/view/JOPG_ethz_q8Od9TRfcXasHnztUF",
     "Brings the results of the five work packages together in one system, and coordinates the Dutch and Swiss teams."),
]
DEADLINE = "15 January 2027"
# applications close at the end of the deadline day, Amsterdam time; the pages switch on their own (see JOBS_SWITCH),
# and a rebuild after that date bakes the closed state in
import datetime as _dt
DEADLINE_END = "2027-01-16T00:00:00+01:00"
DEADLINE_PASSED = _dt.datetime.now(_dt.timezone.utc) >= _dt.datetime.fromisoformat(DEADLINE_END)
JOBS_SWITCH = ("<script>if(" + ("true" if DEADLINE_PASSED else "Date.now()>=Date.parse('" + DEADLINE_END + "')")
               + ")document.documentElement.classList.add('jobs-closed')</script>")

# ---------------------------------------------------------------- shell


def head(title, desc, extra=""):
    return f"""<!doctype html>
<html lang="en" data-type="software" data-radius="soft" data-buttons="solid" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="claude:search" content="Website for the HBC research project on human-building coordination: buildings where occupants and machine agents decide together. A 3D animated building explains the idea, with pages for the team, work packages, news, publications and contact. Clean academic project site in blue tones.">
<meta name="description" content="{escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/brand/favicon.png" type="image/png">
<meta name="theme-color" content="#0b1626">
<meta name="site-kind" content="software">
<meta name="page-type" content="software">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400..700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/system.css?v={ASSET_V}">
<link rel="stylesheet" href="assets/ui/cards.css">
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/layout/layout.css">
<style>
:root {{
  --p-bg: #ffffff; --p-surface: #f1f4f8; --p-ink: #141b26; --p-muted: #5b6573;
  --p-accent: #215caf; --p-accent-ink: #ffffff; --p-action: #215caf; --p-action-ink: #ffffff;
  --p-inv-bg: #141b26; --p-inv-surface: #212833; --p-inv-ink: #ffffff; --p-inv-muted: #9ca0a5;
  --p-inv-accent: #ffffff; --p-inv-accent-ink: #141b26; --p-inv-action: #ffffff; --p-inv-action-ink: #141b26;
  --font-display: "Familjen Grotesk", system-ui, sans-serif;
  --font-text: "Familjen Grotesk", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
  --display-weight: 400;
  --display-tracking: -0.03em;
  --display-tracking-xl: -0.04em;
}}
</style>
<link rel="stylesheet" href="assets/hbc.css?v={ASSET_V}">
{JOBS_SWITCH}
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
{extra}
</head>
<body>
"""


def nav(current, tone=False):
    items = []
    for href, word in NAV[:-1]:
        cur = ' aria-current="page"' if href == current else ""
        items.append(f'<div class="nav__item"><a class="nav__link" href="{href}"{cur}>{word}</a></div>')
    return f"""<header class="nav">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Skip to content</a>
    <a class="nav__logo" href="index.html" aria-label="HBC, Human–Building Coordination, home">{MARK}HBC</a>
    <nav class="nav__links" aria-label="Main">
      {''.join(items)}
    </nav>
    <div class="nav__actions">
      <a class="nav__contact" href="contact.html">Contact</a>
      <a class="btn btn--primary" href="join.html" data-jobs="open">Open positions</a>
      <a class="btn btn--primary" href="contact.html" data-jobs="closed">Contact the team</a>
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu">
      <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
    </button>
  </div>
</header>
"""


def footer(close=True):
    cta = ""
    if close:
        cta = f"""    <div class="closing__cta close--type" data-jobs="open">
      <div class="section-head">
        <h2 id="close-h">Work with the HBC team</h2>
        <p>Three PhD positions and a postdoc are open at TU Delft and ETH Zurich. Apply by {DEADLINE}.</p>
      </div>
      <a class="btn btn--primary btn--xl btn--wide" href="join.html">See the open positions{ARROW}</a>
    </div>
"""
    cols = "".join(f'<li><a href="{h}">{w}</a></li>' for h, w in NAV)
    return f"""<footer class="footer closing{'' if close else ' closing--short'}" id="contact" aria-label="Footer">
  <div class="wrap">
{cta}    <div class="closing__links">
      <div class="grid">
        <div class="span-5 stack-4">
          <a class="nav__logo" href="index.html">{MARK}HBC</a>
          <p class="footer__lede">Human–Building Coordination: a research project by ETH Zurich, TU Delft, EPFL, Empa and BLANCO.</p>
          <p class="funding"><span>{FUNDERS}, grant no. {GRANT}.</span></p>
        </div>
        <div class="span-3 start-7 footer__col"><h3>Pages</h3><ul>{cols}</ul></div>
        <div class="span-3 start-10 footer__col"><h3>Contact</h3><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="team.html">Team and institutions</a></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>&copy; {YEAR} HBC project</span>
        <span class="credits">Portraits from the researchers' institutional profiles. Lab images from the HBC proposal.</span>
      </div>
    </div>
  </div>
</footer>
<script type="module" src="assets/system.js?v={ASSET_V}"></script>
<script type="module" src="assets/motion/motion.js"></script>
"""


def page_hero(hid, h1, lead, label, extra=""):
    return f"""  <section class="hero page-hero section flow" data-enter aria-labelledby="{hid}" style="--h:1">
    <div class="wrap">
      <div class="hero-copy">
        <p class="hero-notice">{label}</p>
        <h1 id="{hid}">{h1}</h1>
        <p class="t-lead">{lead}</p>
        {extra}
      </div>
    </div>
  </section>
"""


def write(name, html):
    (OUT / name).write_text(html, encoding="utf-8")
    print("wrote", name, len(html))


# ---------------------------------------------------------------- home
def level_svg(kind):
    """Small diagram for a decision level: nodes with pulses running along the wires."""
    if kind == "op":
        wires = [("M60 150 C 140 150, 160 70, 240 70", "m"), ("M240 70 C 300 70, 320 150, 380 150", "m"), ("M60 150 L 380 150", "h")]
        nodes = [(60, 150, "h", "You"), (240, 70, "m", "Thermal agent"), (380, 150, "m", "Room")]
    elif kind == "pref":
        wires = [("M80 160 C 140 60, 300 60, 360 120", "h"), ("M80 160 C 160 190, 280 190, 360 120", "m")]
        nodes = [(80, 160, "h", "You"), (360, 120, "m", "Agents' options")]
    else:
        wires = [("M80 70 L 220 160", "h"), ("M360 70 L 220 160", "m"), ("M80 220 L 220 160", "h"), ("M360 220 L 220 160", "m")]
        nodes = [(80, 70, "h", "Occupants"), (360, 70, "m", "Energy agent"), (80, 220, "h", "Facility team"), (360, 220, "m", "Comfort agent"), (220, 160, "c", "Rules")]
    w = "".join(f'<path id="w-{kind}-{i}" class="wire wire--{c}" d="{d}"/>' for i, (d, c) in enumerate(wires))
    p = ""
    for i, (d, c) in enumerate(wires):
        col = "#f2a33a" if c == "h" else "#00a6d6"
        for j in range(2):
            p += f'<circle class="pulse" r="4" fill="{col}" style="offset-path:path(\'{d}\');--dur:{2.6 + i * 0.4}s;--delay:{j * 1.3 + i * 0.2}s"/>'
    n = ""
    for x, y, c, label in nodes:
        col = {"h": "#f2a33a", "m": "#00a6d6", "c": "#215caf"}[c]
        n += (f'<circle cx="{x}" cy="{y}" r="11" fill="{col}"/><circle cx="{x}" cy="{y}" r="18" fill="none" stroke="{col}" stroke-opacity=".35"/>'
              f'<text x="{x}" y="{y + 38}" text-anchor="middle" font-size="13" fill="currentColor">{label}</text>')
    return f'<svg class="flow" viewBox="0 0 440 260" role="img" aria-hidden="true">{w}{p}{n}</svg>'


def wpmap():
    def node(wp, x, y, w=250, core=False):
        leads = " · ".join(PEOPLE[k]["name"].split()[-1] for k in wp["leads"])
        cls = "node node--core" if core else "node"
        return (f'<a href="work-packages.html#{wp["id"]}" aria-label="{wp["n"]} {wp["name"]}, led by {leads}"><g class="{cls}">'
                f'<rect x="{x}" y="{y}" width="{w}" height="96" rx="14"/>'
                f'<text class="wp-id" x="{x + 20}" y="{y + 30}">{wp["n"]}</text>'
                f'<text class="wp-name" x="{x + 20}" y="{y + 58}">{wp["name"]}</text>'
                f'<text class="wp-lead" x="{x + 20}" y="{y + 80}">{leads}</text></g></a>')
    w1, w2, w3, w4, w5 = WPS
    wires = [("M300 98 C 380 98, 380 220, 465 220", "h"), ("M900 98 C 820 98, 820 220, 735 220", "m"),
             ("M600 146 L 600 172", ""), ("M600 268 L 600 330", ""), ("M600 268 L 600 330", "")]
    paths = ("".join(f'<path class="wire wire--{c}" d="{d}"/>' if c else f'<path class="wire" d="{d}"/>' for d, c in wires[:4]))
    pulses = ""
    for d, c in wires[:4]:
        col = "#f2a33a" if c == "h" else "#00a6d6" if c == "m" else "#215caf"
        for j in range(3):
            pulses += f'<circle class="pulse" r="5" fill="{col}" style="offset-path:path(\'{d}\');--dur:3s;--delay:{j}s"/>'
    return (f'<div class="wpmap"><svg class="flow" viewBox="0 0 1200 440" role="img" aria-label="How the five work packages connect">'
            f'{paths}{pulses}'
            f'{node(w1, 50, 50)}{node(w2, 900, 50)}{node(w3, 475, 50)}'
            f'{node(w4, 465, 172, 270, core=True)}{node(w5, 475, 330)}'
            f'<text x="60" y="190" font-size="13" fill="currentColor" opacity=".6">Human input</text>'
            f'<text x="1140" y="190" font-size="13" text-anchor="end" fill="currentColor" opacity=".6">Machine opinions</text>'
            f'</svg></div>')


RQS = [
    ("RQ1", "How should occupants interact with the building and its agents when decisions are meant to be shared?", ["wp1"]),
    ("RQ2", "How can sensing and cognitive digital twin agents turn the building into a distributed machine that forms its own view on how to run it?", ["wp2"]),
    ("RQ3", "How should authority be split across operational, preference and governance decisions, so that each decision stays transparent, contestable and acceptable?", ["wp3"]),
    ("RQ4", "When does coordination improve comfort, energy use and acceptance compared with conventional control, in the lab and in daily life?", ["wp4", "wp5"]),
]


def questions():
    names = {w["id"]: w for w in WPS}
    rows = ""
    for i, (rid, q, wps_) in enumerate(RQS):
        chips = "".join(f'<a class="rq__wp" href="work-packages.html#{w}"><b>{names[w]["n"]}</b> {names[w]["name"]}</a>' for w in wps_)
        rows += (f'<li class="rq" style="--i:{i}"><div class="rq__ask"><span class="rq__id">{rid} · Question</span><p class="rq__q">{escape(q)}</p></div>'
                 f'<span class="rq__link" aria-hidden="true"><i></i></span><div class="rq__wps"><span class="rq__id">Answered in</span>{chips}</div></li>')
    return f"""  <section class="section" id="questions" aria-labelledby="rq-h">
    <div class="wrap">
      <div class="section-head"><h2 id="rq-h">From open questions to work packages</h2>
        <p>How can buildings become participatory systems where people and machine agents decide together, and what does that take in cognition, technology and governance? We split it into four questions. Each question sets the work of one package; the last is answered twice, once in the lab and once in a lived-in building.</p></div>
      <ol class="rqs" data-rqs>{rows}</ol>
    </div>
  </section>
"""


FLOW = [
    ("Sense", "WP2", "The building reports its state through the building management system and through its own structure: floor vibrations show how rooms are used, without cameras."),
    ("Propose", "WP2", "Agents for comfort, air quality, daylight, energy and occupancy read the digital twin. Each proposes an action and says why."),
    ("Speak up", "WP1", "Occupants state goals and limits by chat, dashboard or voice, and see where each agent stands."),
    ("Decide", "WP3", "Proposals and preferences meet under agreed rules. People and agents can object; the decision and its reasons are logged."),
    ("Act", "WP3", "The decision goes back to heating, cooling, shading and ventilation, and the loop starts again."),
]


def flow_steps():
    steps = "".join(f'<li data-step="{STEP_KEYS[i]}" data-step-wp="{wp.lower()}" tabindex="0"><span class="flow-steps__n">{i + 1:02d} · {wp}</span><b>{t}</b><p>{escape(d)}</p></li>' for i, (t, wp, d) in enumerate(FLOW))
    return f"""      <ol class="flow-steps">{steps}</ol>
      <div class="flow-where">
        <p><span class="flow-steps__n">WP4 · Integration</span>Steps 01 to 05 run as one loop in the ETH ZCBS test cell. Participants compare it with manual and rule-based control.</p>
        <p><span class="flow-steps__n">WP5 · Realization</span>The loop that works in the lab moves to the Villa Oxford LivingLab, where people live with it day to day.</p>
      </div>
"""



# ---------------------------------------------------------------- 2D diagram of how the work packages fit together
# One colour per kind of actor: people amber, machine agents cyan, building and sensors slate,
# deliberation violet. WP4 (ETH blue) and WP5 (green) are outlines only.
WPCOL = dict(wp1="#f2a33a", wp2="#00a6d6", wp3="#8b6fd6", wp4="#3d7ad6", wp5="#2fb39a")
COL = dict(human="#f2a33a", machine="#00a6d6", phys="#8fa3bf", delib="#8b6fd6", delib_l="#a993ef", eth="#215caf", calm="#2fb39a")
STEP_KEYS = ["sense", "propose", "speak", "decide", "act"]


def wpmap_svg(p):
    c = COL
    def flow(fid, d, color, n=3, dur=2.6, part="", width=2):
        dots = "".join(f'<circle r="4.5" fill="{color}"><animateMotion dur="{dur}s" repeatCount="indefinite" begin="-{dur * i / n:.2f}s"><mpath href="#{p}-{fid}"/></animateMotion></circle>' for i in range(n))
        return f'<path id="{p}-{fid}" d="{d}" fill="none" stroke="{color}" stroke-opacity=".45" stroke-width="{width}"/>{dots}'
    def person(y):
        return f'<circle cx="850" cy="{y - 24}" r="13" fill="{c["human"]}"/><rect x="834" y="{y - 7}" width="32" height="42" rx="15" fill="{c["human"]}"/>'
    def agent(x, y, r, label, below=True):
        t = (f'<text class="wpm-s" x="{x}" y="{y + r + 17}" text-anchor="middle">{label}</text>' if below
             else f'<text class="wpm-m" x="{x}" y="{y + 5}" text-anchor="middle" fill="#e6f7fd">{label}</text>')
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["machine"]}" fill-opacity=".22" stroke="{c["machine"]}" stroke-width="2.5"/>{t}'
    def house(x, y, s=1):
        return (f'<path d="M{x - 18 * s},{y} L{x},{y - 16 * s} L{x + 18 * s},{y} V{y + 22 * s} H{x - 18 * s} Z" fill="none" stroke="{c["calm"]}" stroke-width="2" stroke-linejoin="round"/>'
                f'<rect x="{x - 4 * s}" y="{y + 9 * s}" width="{8 * s}" height="{13 * s}" fill="#ffd89a" opacity=".8"/>')
    def bracket(x0, x1, label, wp):
        return (f'<g data-part="b-{wp}"><path d="M{x0},86 V78 H{x1} V86" fill="none" stroke="#9fb0c7" stroke-width="1.5"/>'
                f'<text class="wpm-wp" x="{(x0 + x1) / 2}" y="70" text-anchor="middle">{label}</text></g>')
    kg_pts = [(0, -20), (19, -6), (12, 16), (-12, 16), (-19, -6), (0, 0)]
    kg = "".join(f'<line x1="{360 + a[0]}" y1="{178 + a[1]}" x2="{360 + b[0]}" y2="{178 + b[1]}" stroke="{c["machine"]}" stroke-opacity=".6"/>'
                 for i, a in enumerate(kg_pts) for b in kg_pts[i + 1:] if (i + kg_pts.index(b)) % 2 == 1)
    kg += "".join(f'<circle cx="{360 + x}" cy="{178 + y}" r="4" fill="{c["machine"]}"/>' for x, y in kg_pts)
    lane = lambda x, t: f'<text class="wpm-lane" x="{x}" y="106" text-anchor="middle">{t}</text>'
    return f"""<svg class="wpmap__svg" viewBox="0 0 1200 580" role="img" aria-labelledby="{p}-title {p}-desc">
  <title id="{p}-title">How the five work packages fit together</title>
  <desc id="{p}-desc">Left to right: the physical building, sensing and actuation through the building management system and the structure as a sensor, the machine agents, the deliberation layer, the interfaces and the occupants. Sensor data flows to the agents, agents send proposals and occupants send preferences to deliberation, and the agreed decision flows back through the BMS to the building. WP2 covers sensing and agents, WP3 deliberation, WP1 interfaces and occupants. WP4 integrates all of this in the ETH ZCBS lab, and the result moves to WP5, the Villa Oxford LivingLab.</desc>
  <g data-part="frame">
    <rect x="16" y="40" width="904" height="520" rx="24" fill="{c["eth"]}" fill-opacity=".07" stroke="{c["eth"]}" stroke-width="3"/>
    <text class="wpm-frame" x="28" y="27">WP4 Integration · ETH ZCBS lab</text>
  </g>
  {bracket(172, 562, "WP2 Machine Cognition", "wp2")}{bracket(590, 640, "WP3", "wp3")}{bracket(684, 902, "WP1 Human Cognition", "wp1")}
  <g class="wpm-lanes">{lane(95, "Building")}{lane(240, "Sensing and actuation")}{lane(445, "Machine agents")}{lane(615, "Deliberation")}{lane(726, "Interfaces")}{lane(850, "Occupants")}</g>
  <g data-part="building">
    <path d="M50,200 L95,164 L140,200 Z" fill="{c["phys"]}" fill-opacity=".25" stroke="{c["phys"]}" stroke-width="2" stroke-linejoin="round"/>
    {"".join(f'<rect x="55" y="{y}" width="80" height="60" fill="{c["phys"]}" fill-opacity=".12" stroke="{c["phys"]}" stroke-width="2"/><rect x="68" y="{y + 20}" width="16" height="18" fill="{c["phys"]}" opacity=".5"/><rect x="106" y="{y + 20}" width="16" height="18" fill="{c["phys"]}" opacity=".5"/>' for y in (200, 260, 320))}
    <line x1="36" y1="380" x2="152" y2="380" stroke="{c["phys"]}" stroke-width="2"/>
    <text class="wpm-s" x="95" y="402" text-anchor="middle">Physical building</text>
  </g>
  <g data-part="sensing">
    <rect x="185" y="170" width="110" height="110" rx="12" fill="{c["phys"]}" fill-opacity=".14" stroke="{c["phys"]}" stroke-width="2.5"/>
    <text class="wpm-m" x="240" y="222" text-anchor="middle" fill="#e6edf7">BMS</text>
    <text class="wpm-s" x="240" y="244" text-anchor="middle">heat, cool, shade</text>
    <path d="M182,306 q10,-10 20,0 t20,0 t20,0 t20,0 t20,0 t20,0" fill="none" stroke="{c["phys"]}" stroke-width="1.8"/>
    <rect x="180" y="318" width="120" height="22" rx="4" fill="{c["phys"]}" fill-opacity=".4" stroke="{c["phys"]}" stroke-width="1.5"/>
    <text class="wpm-s" x="240" y="362" text-anchor="middle">Structure as a sensor</text>
  </g>
  <g data-part="agents">
    <g stroke="{c["machine"]}" stroke-opacity=".5" stroke-width="1.5"><line x1="385" y1="270" x2="455" y2="170"/><line x1="385" y1="270" x2="535" y2="240"/><line x1="385" y1="270" x2="535" y2="330"/><line x1="385" y1="270" x2="455" y2="400"/><line x1="385" y1="270" x2="360" y2="178"/></g>
    {kg}<text class="wpm-s" x="360" y="140" text-anchor="middle">Knowledge graph</text>
    {agent(385, 270, 32, "Space", below=False)}{agent(455, 170, 22, "Thermal")}{agent(535, 240, 22, "Lighting")}{agent(535, 330, 22, "Occupancy")}{agent(455, 400, 22, "Energy")}
  </g>
  <g data-part="delib">
    <rect x="596" y="122" width="38" height="340" rx="14" fill="{c["delib"]}" fill-opacity=".4" stroke="{c["delib_l"]}" stroke-width="2.5"/>
    <text class="wpm-s" x="615" y="292" text-anchor="middle" fill="#efeaff" transform="rotate(-90 615 292)">people and agents meet</text>
  </g>
  <g data-part="interfaces">
    <rect x="701" y="160" width="50" height="70" rx="7" fill="#0f1d33" stroke="{c["human"]}" stroke-width="2.5"/><text class="wpm-s" x="726" y="248" text-anchor="middle">Tablet</text>
    <rect x="703" y="258" width="46" height="34" rx="5" fill="#0f1d33" stroke="{c["human"]}" stroke-width="2.5"/><circle cx="726" cy="275" r="7" fill="none" stroke="{c["human"]}" stroke-width="2"/><text class="wpm-s" x="726" y="310" text-anchor="middle">Wall panel</text>
    <rect x="713" y="326" width="26" height="44" rx="13" fill="#0f1d33" stroke="{c["human"]}" stroke-width="2.5"/><path d="M706,360 q20,26 40,0 M726,386 v12 M714,398 h24" fill="none" stroke="{c["human"]}" stroke-width="2"/><text class="wpm-s" x="726" y="420" text-anchor="middle">Voice</text>
  </g>
  <g data-part="occupants">{person(195)}{person(285)}{person(375)}</g>
  <g data-part="f-sense">
    {flow("fs1", "M140,228 C160,226 168,226 185,226", c["phys"], 2, 1.6)}{flow("fs2", "M140,334 C158,332 166,330 180,329", c["phys"], 2, 1.6)}
    {flow("fs3", "M295,240 C325,248 338,258 354,264", c["phys"], 2, 1.8)}{flow("fs4", "M300,322 C326,312 340,300 358,288", c["phys"], 2, 1.8)}
  </g>
  <g data-part="f-propose">
    {flow("fp1", "M477,170 C530,170 560,190 596,196", c["machine"], 3, 2.4)}{flow("fp2", "M557,240 C570,240 582,242 596,244", c["machine"], 2, 1.4)}
    {flow("fp3", "M557,330 C570,330 582,328 596,326", c["machine"], 2, 1.4)}{flow("fp4", "M477,400 C530,400 560,392 596,386", c["machine"], 3, 2.4)}
  </g>
  <g data-part="f-speak">
    {flow("fk1", "M832,195 C800,195 780,195 752,195", c["human"], 2, 1.6)}{flow("fk2", "M832,280 C800,278 776,276 750,275", c["human"], 2, 1.6)}{flow("fk3", "M832,368 C800,364 770,356 740,350", c["human"], 2, 1.6)}
    {flow("fk4", "M701,195 C670,198 652,206 634,212", c["human"], 2, 1.6)}{flow("fk5", "M703,275 C670,276 652,278 634,280", c["human"], 2, 1.6)}{flow("fk6", "M713,348 C680,348 655,350 634,352", c["human"], 2, 1.6)}
  </g>
  <g data-part="f-act">
    {flow("fa1", "M615,462 V480 Q615,494 601,494 H332 Q318,494 318,480 V270 Q318,256 304,256 H295", c["delib_l"], 5, 6, width=2.5)}
    {flow("fa2", "M185,262 C165,264 155,264 140,264", c["delib_l"], 2, 1.4, width=2.5)}
    <text class="wpm-s" x="466" y="520" text-anchor="middle" fill="{c["delib_l"]}">The agreed decision goes back through the BMS to the building</text>
  </g>
  <g data-part="f-out">
    {flow("fo", "M920,300 H962", "#5b8fe0", 2, 1.4, width=4)}<path d="M960,290 L976,300 L960,310 Z" fill="#5b8fe0"/>
  </g>
  <g data-part="wp5">
    <rect x="978" y="190" width="204" height="230" rx="18" fill="{c["calm"]}" fill-opacity=".07" stroke="{c["calm"]}" stroke-width="3"/>
    <text class="wpm-frame wpm-frame--calm" x="1080" y="228" text-anchor="middle">WP5 Realization</text>
    {house(1035, 300, 1.1)}{house(1083, 290, 1.3)}{house(1130, 304, 1)}
    <text class="wpm-m" x="1080" y="368" text-anchor="middle" fill="#e6edf7">Villa Oxford</text>
    <text class="wpm-m" x="1080" y="390" text-anchor="middle" fill="#e6edf7">LivingLab</text>
  </g>
  <g class="wpmap__hits">
    <g class="wpmap__hit" data-wp="wp4" style="--c:{WPCOL["wp4"]}" tabindex="0" role="button" aria-label="WP4 Integration: the ETH ZCBS lab that holds the whole loop"><rect x="16" y="8" width="160" height="552" rx="20"/><rect x="176" y="480" width="740" height="80" rx="20"/></g>
    <g class="wpmap__hit" data-wp="wp2" style="--c:{WPCOL["wp2"]}" tabindex="0" role="button" aria-label="WP2 Machine Cognition: sensing and machine agents"><rect x="172" y="58" width="394" height="420" rx="14"/></g>
    <g class="wpmap__hit" data-wp="wp3" style="--c:{WPCOL["wp3"]}" tabindex="0" role="button" aria-label="WP3 Decision Making: deliberation"><rect x="582" y="58" width="66" height="420" rx="14"/></g>
    <g class="wpmap__hit" data-wp="wp1" style="--c:{WPCOL["wp1"]}" tabindex="0" role="button" aria-label="WP1 Human Cognition: interfaces and occupants"><rect x="680" y="58" width="226" height="420" rx="14"/></g>
    <g class="wpmap__hit" data-wp="wp5" style="--c:{WPCOL["wp5"]}" tabindex="0" role="button" aria-label="WP5 Realization: the Villa Oxford LivingLab"><rect x="972" y="184" width="216" height="242" rx="20"/></g>
  </g>
</svg>"""


def wp3d(title="How the work packages fit together", lead=None, sid="project"):
    chips = "".join(f'<button type="button" class="wpmap__chip" data-wp-btn="{w["id"]}" style="--c:{WPCOL[w["id"]]}" aria-pressed="false" aria-controls="{sid}-card"><b>{w["n"]}</b> {w["name"]}</button>' for w in WPS)
    def person(k):
        pic = (f'<img src="assets/people/{k}.jpg" alt="" width="36" height="36" loading="lazy">' if PEOPLE[k].get("photo", True)
               else f'<span class="mini-mono" aria-hidden="true">{initials(PEOPLE[k]["name"])}</span>')
        return f'<li><a href="team.html#{k}">{pic}<span><b>{escape(PEOPLE[k]["name"])}</b><br><span class="muted">{PEOPLE[k]["inst"]}</span></span></a></li>'
    panels = ""
    for w in WPS:
        team = [k for k in PEOPLE if w["n"] in PEOPLE[k].get("member", [])]
        panels += (f'<div class="wpmap__panel" data-wp-panel="{w["id"]}" hidden>'
                   f'<p class="wpmap__card-id" style="--c:{WPCOL[w["id"]]}"><b>{w["n"]}</b> {w["name"]}</p>'
                   f'<p class="wpmap__card-sum">{escape(w["short"])}</p>'
                   f'<p class="wpmap__card-h">Leads</p><ul class="wpmap__people">{"".join(person(k) for k in w["leads"])}</ul>'
                   + (f'<p class="wpmap__card-h">Team</p><ul class="wpmap__people">{"".join(person(k) for k in team)}</ul>' if team else "")
                   + f'<a class="link" href="work-packages.html#{w["id"]}">Read {w["n"]}</a></div>')
    lead = lead or ("WP1, WP2 and WP3 each build one part of a single decision loop. WP4 is the large block around them: it puts the parts together in the ETH lab. WP5 then runs the whole loop in a building people live in.")
    return f"""  <section class="section ground-navy" id="{sid}" aria-labelledby="{sid}-h">
    <div class="wrap">
      <div class="section-head"><h2 id="{sid}-h">{title}</h2><p>{lead}</p></div>
      <div class="wp3d loopmap" data-wpmap>
{flow_steps()}        <div class="wpmap__bar">
          <div class="wpmap__chips" role="group" aria-label="Work packages">{chips}</div>
          <p class="wpmap__tip">Click a work package to see who leads it.</p>
        </div>
        <div class="wpmap__stage">
          <div class="wpmap__scroll">{wpmap_svg(sid)}</div>
          <p class="wpmap__hint">Swipe sideways to see the whole loop.</p>
          <div class="wpmap__card" id="{sid}-card" role="dialog" aria-label="Work package" tabindex="-1" hidden>
            <button type="button" class="wpmap__close" aria-label="Close">×</button>
            {panels}
          </div>
        </div>
        <ul class="wp3d__legend" aria-label="Colour key">
          <li style="--c:{COL["human"]}">People</li><li style="--c:{COL["machine"]}">Machine agents</li><li style="--c:{COL["phys"]}">Building and sensors</li><li style="--c:{COL["delib"]}">Deliberation</li>
        </ul>
      </div>
    </div>
  </section>
"""

def join():
    cards = ""
    for kind, title, sup, inst, url, what in POSITIONS:
        cards += (f'<article class="job"><div class="job__top"><span class="badge">{kind}</span><span class="meta">{inst}</span></div>'
                  f'<h3>{escape(title)}</h3><p>{escape(what)}</p>'
                  f'<a class="job__sup" href="team.html#{sup}"><img src="assets/people/{sup}.jpg" alt="">'
                  f'<span><span class="muted">Supervisor</span><br>{escape(PEOPLE[sup]["name"])}</span></a>'
                  f'<a class="btn btn--primary" href="{url}" target="_blank" rel="noopener" data-jobs="open">Apply on the {"TU Delft" if "tudelft" in url else "ETH Zurich"} site{ARROW}<span class="sr-only"> (opens in a new tab)</span></a></article>')
    html = head("Join the team: HBC, Human–Building Coordination", "Four open positions in the HBC project: three PhDs and a postdoc at TU Delft and ETH Zurich. Apply by 15 January 2027.")
    html += nav("join.html")
    html += "<main id=\"top\">\n"
    html += page_hero("join-h", "Join the team",
        '<span data-jobs="open">Four positions are open</span><span data-jobs="closed">We recruited for four positions</span> in Human–Building Coordination, a Dutch–Swiss project funded by NWO and SNSF. '
        
        "You'll study how people and intelligent buildings decide together, with TU Delft, ETH Zurich, EPFL, Empa and BLANCO.",
        f'<span data-jobs="open">Apply by {DEADLINE} · start March 2027</span><span data-jobs="closed">Applications closed · start March 2027</span>')
    html += f"""  <section class="section flow" id="positions" aria-labelledby="pos-h">
    <div class="wrap">
      <h2 id="pos-h" class="sr-only">Open positions</h2>
      <p class="jobs__lede" data-jobs="open">Apply by <strong>{DEADLINE}</strong>. The project starts in March 2027.</p>
      <p class="jobs__lede" data-jobs="closed"><strong>Applications closed on {DEADLINE}.</strong> New positions will be posted here.</p>
      <div class="jobs">{cards}</div>
      <p class="muted" style="margin-top:32px">Questions about a position? Write to <a class="link" href="mailto:{EMAIL}?subject=HBC%20positions">{EMAIL}</a>.</p>
    </div>
  </section>
</main>
"""
    html += footer(close=False) + "</body>\n</html>\n"
    write("join.html", html)


def home():
    faces = "".join(
        f'<a class="face" href="team.html#{k}"><span class="face__img">{portrait(k)}</span>'
        f'<span class="face__name">{escape(PEOPLE[k]["name"])}</span><span class="face__org">{PEOPLE[k]["inst"]}</span></a>'
        for k in ORDER)
    html = head("HBC: Human–Building Coordination, an NWO and SNSF research project",
                "A research project by ETH Zurich, TU Delft, EPFL, Empa and BLANCO on buildings where occupants and machine agents make decisions together.")
    html += nav("index.html")
    html += f"""<main id="top">
  <section class="hero hero--scene ground-navy" data-enter data-hbc-hero data-scene-frame aria-labelledby="hero-h">
    <div class="scene-layer" aria-hidden="true"><canvas></canvas></div>
    <div class="wrap">
      <div class="hero-text">
        <div class="hero-copy">
          <p class="hero-notice"><span class="dot"></span>NWO and SNSF funded · starts March 2027<span data-jobs="open"> · <a href="join.html">four positions open</a></span></p>
          <h1 id="hero-h">Human–Building Coordination <span class="h1-sub">People and buildings, deciding together</span></h1>
          <p class="t-lead">Today, buildings guess what occupants want. HBC lets people and intelligent agents ask, explain and agree on how a building runs, closing the gap between how buildings perform and how people live in them. We test it in the lab, then in a home.</p>
          <div class="btn-row">
            <a class="btn btn--primary" href="join.html" data-jobs="open">Open positions · apply by 15 January{ARROW}</a>
            <a class="btn btn--secondary" href="#story" data-jobs="open">See how it works</a>
            <a class="btn btn--primary" href="#story" data-jobs="closed">See how it works{ARROW}</a>
            <a class="btn btn--secondary" href="team.html" data-jobs="closed">Meet the team</a>
          </div>
          <dl class="hero-facts">
            <div><dt>Start</dt><dd>March 2027</dd></div>
            <div><dt>Duration</dt><dd>48 months</dd></div>
            <div><dt>Work packages</dt><dd>5</dd></div>
          </dl>
        </div>
      </div>
    </div>
  </section>

  <section class="story ground-navy" id="story" data-hbc-story aria-labelledby="story-h">
    <div class="story__track">
      <div class="story__sticky" data-scene-frame>
        <div class="scene-layer" aria-hidden="true"><canvas></canvas></div>
        <div class="wrap">
          <div class="section-head"><h2 id="story-h">From central control to coordination</h2></div>
          <ol class="story__steps">
            <li class="story__step is-on" data-step="0">
              <span class="t-label">01 · Today</span>
              <h3>A central system decides for every room</h3>
              <p>Sensors collect data across the building, but a centralised Building Management System, set up by the facility manager, makes the decisions. Occupants appear only as data points.</p>
            </li>
            <li class="story__step" data-step="1">
              <span class="t-label">02 · The two-way gap</span>
              <h3>Buildings miss both targets</h3>
              <p>Energy use runs well above design, and most offices leave a large share of their occupants dissatisfied.</p>
              <div class="story__figs"><div><b>55%</b><span>average energy performance gap</span></div><div><b>11%</b><span>of offices satisfy over 80% of occupants</span></div></div>
            </li>
            <li class="story__step" data-step="2">
              <span class="t-label">03 · Human–Building Coordination</span>
              <h3>People and building agents negotiate</h3>
              <p>Each room and building system gets its own agent, and occupants take part through simple interfaces. Before the building acts, agents and people negotiate: one proposes, another objects, and the agreed decision is stored with the reasons behind it.</p>
              <ol class="nego" aria-label="Example negotiation">
                <li class="nego--agent"><span>Energy agent · proposes</span>Lower room 2.1 to 21 °C to cut the afternoon peak.</li>
                <li class="nego--human"><span>Occupant · objects</span>I am working here until 18:00 and already feel cool.</li>
                <li class="nego--agent"><span>Comfort agent · counter-proposes</span>Hold 21.5 °C now and lower it after 18:00.</li>
                <li class="nego--deal"><span>Agreed · logged</span>21.5 °C until 18:00. Both reasons are kept on record.</li>
              </ol>
            </li>
          </ol>
          <div>
            <ul class="legend"><li><i class="l-human"></i>Occupants</li><li><i class="l-machine"></i>Machine agents</li><li><i class="l-central"></i>Centralised Building Management System</li></ul>
            <div class="story__bar" aria-hidden="true" style="margin-top:16px"><i></i></div>
          </div>
        </div>
      </div>
    </div>
  </section>

{questions()}
{wp3d()}
  <section class="section" id="labs" aria-labelledby="labs-h">
    <div class="wrap">
      <div class="section-head"><h2 id="labs-h">Tested in a lab and in a lived-in building</h2></div>
      <div class="grid">
        <a class="tile span-6" href="work-packages.html#wp4" style="--tile-ratio: 16 / 10">
          <span class="tile__media"><img src="assets/img/zcbs-cell.jpg" alt="The ETH ZCBS test cell with its artificial sun lighting the window" loading="lazy"></span>
          <span class="t-card">ETH ZCBS laboratory, Zurich</span>
          <span class="muted">A test cell with radiant panels, dynamic shading and an artificial sun. Participants compare manual control, rule-based control and comfort agents.</span>
        </a>
        <a class="tile span-6" href="work-packages.html#wp5" style="--tile-ratio: 16 / 10">
          <span class="tile__media" style="background:#fff"><img src="assets/img/livinglab.jpg" alt="Section drawing of the Villa Oxford LivingLab houses on a slope in Acquarossa" loading="lazy" style="object-fit:contain"></span>
          <span class="t-card">Villa Oxford LivingLab, Acquarossa</span>
          <span class="muted">Houses in Ticino where people live with the system day to day, so coordination is measured in real use.</span>
        </a>
      </div>
    </div>
  </section>

  <section class="section ground-surface" id="team" aria-labelledby="team-h">
    <div class="wrap">
      <div class="section-head--row section-head">
        <div><h2 id="team-h">A team spanning five institutions</h2><p>Building systems, cognitive science, digital twins, structural monitoring, governance and living labs in one team.</p></div>
        <a class="btn btn--secondary" href="team.html">Meet the team</a>
      </div>
      <div class="faces">{faces}</div>
    </div>
  </section>
</main>
"""
    html += footer()
    html += f'<script type="module" src="assets/js/hbc.js?v={ASSET_V}"></script>\n</body>\n</html>\n'
    write("index.html", html)


# ---------------------------------------------------------------- team
def team():
    html = head("Team: HBC, Human–Building Coordination", "The nine researchers and five institutions behind the HBC project, and the work package each one leads.")
    html += nav("team.html")
    html += "<main id=\"top\">\n"
    html += page_hero("team-h", "Team", "Nine researchers from ETH Zurich, TU Delft, EPFL, Empa and BLANCO. Each work package has its own leads.", "People and institutions")
    blocks = ""
    for inst, place, keys in INSTITUTIONS:
        cards = ""
        for k in keys:
            p = PEOPLE[k]
            badges = "".join(f'<a class="badge" href="work-packages.html#{w.lower()}">Leads {w}</a>' for w in p["wp"])
            badges += "".join(f'<a class="badge" href="work-packages.html#{w.lower()}">{w} team</a>' for w in p.get("member", []))
            kind = "badge--partner" if "partner" in p["role"] else ""
            role_b = f'<span class="badge {kind}">{escape(p["role"].split(" · ")[0])}</span>'
            cards += (f'<article class="person-card" id="{k}"><div class="person-card__img">{portrait(k)}</div>'
                      f'<div><h4>{escape(p["name"])}</h4><p class="role">{escape(p["role"].split(" · ")[1])}, {escape(p["lab"])}</p>'
                      f'<p class="focus">{escape(p["focus"])}</p><div class="badges">{role_b}{badges}</div></div></article>')
        logo = next((f for f in sorted((OUT / "assets/logos").glob(LOGO[inst] + ".*"))), None) if (OUT / "assets/logos").exists() else None
        mark = f'<img class="inst__logo inst__logo--{LOGO[inst]}" src="assets/logos/{logo.name}" alt="{inst} logo">' if logo else ""
        blocks += (f'<div class="inst"><div class="inst__head">{mark}<h3{" class=\"sr-only\"" if mark else ""}>{inst}</h3><p>{place}</p></div>'
                   f'<div class="inst__people">{cards}</div></div>')
    html += f"""  <section class="section flow" id="people" aria-labelledby="people-h">
    <div class="wrap">
      <div class="section-head"><h2 id="people-h">Institutions and leads</h2></div>
      {blocks}
    </div>
  </section>
</main>
"""
    html += footer()
    html += "</body>\n</html>\n"
    write("team.html", html)


# ---------------------------------------------------------------- work packages
def wps():
    html = head("Research: HBC, Human–Building Coordination", "The five work packages of the HBC project: human cognition, machine cognition, decision making, integration and realization.")
    html += nav("work-packages.html")
    html += "<main id=\"top\">\n"
    html += page_hero("wp-h", "Explore the research",
        "How can buildings become participatory systems where people and machine agents decide together? Each work package below starts from the question it answers.",
        "Research · 48 months · March 2027 to February 2031")
    html += wp3d("Five work packages, one system",
                 "The diagram runs from the building on the left to the occupants on the right. WP2 builds the sensing and the agents, WP3 the deliberation, WP1 the interfaces. WP4 is the frame around them, where the parts are put together in the ETH lab, and WP5 takes the result to the LivingLab. Click a step or a work package to see its part of the loop and who leads it, or scroll to its section.", "model")
    def person(k):
        pic = (f'<img src="assets/people/{k}.jpg" alt="">' if PEOPLE[k].get("photo", True)
               else f'<span class="mini-mono" aria-hidden="true">{initials(PEOPLE[k]["name"])}</span>')
        return f'<a class="wp-lead" href="team.html#{k}">{pic}<span><b style="font-weight:500">{escape(PEOPLE[k]["name"])}</b><br><span class="muted">{PEOPLE[k]["inst"]}</span></span></a>'
    tabs, cards = "", ""
    for i, wp in enumerate(WPS):
        wid = wp["id"]
        rid, q, _ = next(r for r in RQS if wid in r[2])
        where = {"wp4": " · in the lab", "wp5": " · in daily life"}.get(wid, "")
        members = [k for k in PEOPLE if wp["n"] in PEOPLE[k].get("member", [])]
        what = "".join(f'<li>{escape(w)}</li>' for w in WHAT[wid])
        tabs += (f'<button type="button" class="wpx__tab" role="tab" id="tab-{wid}" aria-controls="{wid}" aria-selected="false" tabindex="-1" data-wpx-tab="{wid}" style="--c:{WPCOL[wid]}">'
                 f'<span class="wpx__tab-n">{wp["n"]}</span><span class="wpx__tab-name">{wp["name"]}</span><span class="wpx__tab-rq">{rid}</span></button>')
        cards += f"""        <article class="wpx__card" id="{wid}" role="tabpanel" aria-labelledby="{wid}-h" tabindex="-1" data-wpx-panel="{wid}" style="--c:{WPCOL[wid]}">
          <div class="wp-q"><span class="wp-q__id">{rid}{where} · The question</span><p class="wp-q__text">{escape(q)}</p></div>
          <div class="wpx__body">
            <p class="wpx__num">{wp['n']} · How we answer it</p>
            <h3 class="wpx__title" id="{wid}-h">{wp['name']}</h3>
            <p class="wpx__sum">{escape(wp['short'])}</p>
            <p class="wpx__abs">{escape(wp['abstract'])}</p>
            <p class="t-label muted">What happens</p>
            <ul class="tasks tasks--what">{what}</ul>
            <div class="wpx__people">
              <div><p class="t-label muted">Leads</p><div class="wp-leads">{"".join(person(k) for k in wp["leads"])}</div></div>
              {f'<div><p class="t-label muted">Team</p><div class="wp-leads">{"".join(person(k) for k in members)}</div></div>' if members else ""}
            </div>
          </div>
        </article>
"""
    html += f"""  <section class="section flow" id="packages" aria-labelledby="packages-h">
    <div class="wrap">
      <div class="section-head"><h2 id="packages-h">Each work package and the question it answers</h2><p>Pick a work package to read its research question, what we will do and who leads it.</p></div>
      <div class="wpx" data-wpx>
        <div class="wpx__tabs" role="tablist" aria-label="Work packages" aria-orientation="vertical">{tabs}</div>
        <div class="wpx__cards">
{cards}        </div>
      </div>
    </div>
  </section>
"""
    html += "</main>\n" + footer() + f'<script type="module" src="assets/js/hbc.js?v={ASSET_V}"></script>\n</body>\n</html>\n'
    write("work-packages.html", html)


# ---------------------------------------------------------------- news
NEWS = [
    ("2026-12-16", "December 2026", "Four research positions open",
     "We are hiring three PhD candidates and a postdoctoral researcher and project coordinator at TU Delft and ETH Zurich. Apply by 15 January 2027 on the Join us page."),
    ("2026-12", "December 2026", "NWO and SNSF fund Human–Building Coordination",
     "The Dutch Research Council (NWO) and the Swiss National Science Foundation (SNSF) support HBC, a Dutch–Swiss project of ETH Zurich, TU Delft, EPFL, Empa and BLANCO (grant no. 10.010.661)."),
    ("2027-03", "March 2027", "Project start",
     "Work begins on all five work packages, starting with the HBC framework (WP1), the agent architecture (WP2), the governance map (WP3) and the ZCBS testbed (WP4)."),
]


def news():
    items = "".join(f'<li><time datetime="{d}">{label}</time><div><h3>{escape(t)}</h3><p>{escape(b)}</p></div></li>' for d, label, t, b in NEWS)
    html = head("News: HBC, Human–Building Coordination", "News, events and milestones from the HBC project.")
    html += nav("news.html")
    html += "<main id=\"top\">\n"
    html += page_hero("news-h", "News", "Milestones, workshops, talks and results from the project, newest first.", "Updates")
    html += f"""  <section class="section flow" id="updates" aria-labelledby="upd-h">
    <div class="wrap">
      <div class="section-head"><h2 id="upd-h">Latest updates</h2></div>
      <ul class="entries">{items}</ul>
    </div>
  </section>
</main>
"""
    html += footer() + "</body>\n</html>\n"
    write("news.html", html)


# ---------------------------------------------------------------- publications
PUBS = [
    ("Soman RK, Farghaly K, Mills G, Whyte J", "Digital twin construction with a focus on human twin interfaces", "Automation in Construction 170, 105924", "2025", "10.1016/j.autcon.2024.105924"),
    ("de Groot E, Hall DM, Soman R", "Text2Structures: communicative agents for early stage structural design", "EC3 Conference 2025", "2025", "10.35490/EC3.2025.402"),
    ("Wang H, Hunhevicz JJ, Hall DM", "From automation to agency: prototype for self-owning intelligent buildings enabled by blockchain", "Automation in Construction 177, 106309", "2025", "10.1016/j.autcon.2025.106309"),
    ("Silvestri A, Coraci D, Brandi S, Capozzoli A, Schlueter A", "Practical deployment of reinforcement learning for building controls using an imitation learning approach", "Energy and Buildings 335, 115511", "2025", "10.1016/j.enbuild.2025.115511"),
    ("Liang H, Moya B, … Chatzi E", "Harnessing hybrid digital twinning for decision-support in smart infrastructures", "Data-Centric Engineering 6, e43", "2025", "10.1017/dce.2025.10015"),
    ("Koirala B, … Mavromatidis G", "Ten questions concerning the design of urban energy systems", "Building and Environment, 113348", "2025", "10.1016/j.buildenv.2025.113348"),
    ("Aguilar L, Gath-Morad M, … Hölscher C", "Experiments as Code and its application to VR studies in human-building interaction", "Scientific Reports 14, 9883", "2024", "10.1038/s41598-024-60791-3"),
    ("Silvestri A, … Schlueter A", "Real building implementation of a deep reinforcement learning controller to enhance energy efficiency and indoor temperature control", "Applied Energy 368, 123447", "2024", "10.1016/j.apenergy.2024.123447"),
    ("Zhang Y, Sonta A", "OccuEMBED: occupancy extraction merged with building energy disaggregation for occupant-responsive operation at scale", "Energy and Buildings 350, 116610", "2026", "10.1016/j.enbuild.2025.116610"),
    ("Becerik-Gerber B, … Höelscher C, …", "Ten questions concerning human-building interaction research for improving the quality of life", "Building and Environment 226, 109681", "2022", "10.1016/j.buildenv.2022.109681"),
]


def pubs():
    items = "".join(
        f'<li><span class="meta">{y}</span><div><h3>{escape(t)}</h3><p>{escape(a)}. {escape(v)}. '
        f'<a class="link" href="https://doi.org/{d}">doi.org/{d}</a></p></div></li>'
        for a, t, v, y, d in sorted(PUBS, key=lambda p: p[3], reverse=True))
    html = head("Publications: HBC, Human–Building Coordination", "Papers from the HBC project and the team's earlier work it builds on.")
    html += nav("publications.html")
    html += "<main id=\"top\">\n"
    html += page_hero("pub-h", "Publications", "Project papers, datasets and code will be listed here as they appear. Until then, the team's earlier work that HBC builds on.", "Papers and outputs")
    html += f"""  <section class="section flow" id="project-pubs" aria-labelledby="pp-h">
    <div class="wrap">
      <div class="section-head"><h2 id="pp-h">Project publications</h2><p>The first outputs are planned for 2028, starting with the HBC typology and the governance map.</p></div>
    </div>
  </section>
  <section class="section ground-surface flow" id="background" aria-labelledby="bg-h">
    <div class="wrap">
      <div class="section-head"><h2 id="bg-h">Background work by the team</h2></div>
      <ul class="entries">{items}</ul>
    </div>
  </section>
</main>
"""
    html += footer() + "</body>\n</html>\n"
    write("publications.html", html)


# ---------------------------------------------------------------- contact
def contact():
    rows = "".join(
        f'<li><span class="meta">{inst}</span><div><h3>{", ".join(escape(PEOPLE[k]["name"]) for k in keys)}</h3><p>{place}</p></div></li>'
        for inst, place, keys in INSTITUTIONS)
    html = head("Contact: HBC, Human–Building Coordination", "How to reach the HBC project team.")
    html += nav("contact.html")
    html += "<main id=\"top\">\n"
    html += f"""  <section class="hero page-hero section flow" data-enter aria-labelledby="c-h">
    <div class="wrap">
      <div class="grid">
        <div class="hero-copy span-6">
          <p class="hero-notice">Contact</p>
          <h1 id="c-h">Contact the HBC team</h1>
          <p class="t-lead">For questions about the project, collaborations, participant studies or thesis projects, email Daniel M. Hall at TU Delft. Your message is passed to the right work package lead.</p>
          <div class="btn-row"><a class="btn btn--primary" href="mailto:{EMAIL}?subject=HBC%20project">Email the team{ARROW}</a></div>
        </div>
        <div class="span-5 start-8">
          <div class="contact-card">
            <p class="t-label muted">Project contact</p>
            <a class="big" href="mailto:{EMAIL}">{EMAIL}</a>
            <p class="muted" style="margin:0">Dr. Daniel M. Hall, Innovative and Industrialized Construction, TU Delft</p>
            <p class="funding" style="margin:0"><span>{FUNDERS}, grant no. {GRANT}. Runs March 2027 to February 2031.</span></p>
          </div>
        </div>
      </div>
    </div>
  </section>
  <section class="section ground-surface flow" id="institutions" aria-labelledby="i-h">
    <div class="wrap">
      <div class="section-head"><h2 id="i-h">Partner institutions</h2></div>
      <ul class="entries">{rows}</ul>
    </div>
  </section>
</main>
"""
    html += footer(close=False) + "</body>\n</html>\n"
    write("contact.html", html)



if __name__ == "__main__":
    home(); team(); wps(); join(); news(); pubs(); contact()

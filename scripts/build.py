"""Build original, dependency-free educational HTML from reviewed topic records."""
import json,re,html,hashlib,subprocess
from pathlib import Path
P=Path(__file__).resolve().parents[1]
T=json.loads((P/'curriculum/topics.json').read_text())
E=lambda v:html.escape(str(v),quote=True)
slugs={t['id']:f"{t['id']:02d}-"+re.sub('[^a-z0-9]+','-',t['title'].lower()).strip('-') for t in T}
GROUPS=['Infrastructure','Security','Operations','Practical AI','Capstone']
REPO='https://github.com/jdmc-services/technology-fluency-30-days'
OPEN='https://jdmc-services.github.io/open-technology-learning-lab/demo/'
BREW='https://jdmc-services.github.io/brewbyte-risk-management-lab/'
legacy=[('DNS','day-01-dns',2),('MFA','day-02-mfa',11),('AI hallucination','day-03-ai-hallucination',27),('Data vs information','day-04-data-vs-information',25),('API','day-05-api',14),('Encryption','day-06-encryption',15),('Help desk ticket','day-07-help-desk-ticket',21),('IP address','day-08-ip-address',2),('Firewall','day-09-firewall',13),('Cloud computing','day-10-cloud-computing',8)]
def url(n,prefix=''):return prefix+'topics/'+slugs[n]+'.html'
def links(items):return '<ul class="references">'+''.join(f'<li><a href="{E(u)}">{E(label)}</a></li>' for label,u in items)+'</ul>'
def layout(title,body,prefix='',description='Practical technology learning with synthetic exercises and original portfolio evidence.'):
 return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)} · Technology Fluency</title><meta name="description" content="{E(description)}"><meta name="referrer" content="strict-origin-when-cross-origin"><link rel="stylesheet" href="{prefix}assets/style.css"><script defer src="{prefix}assets/app.js"></script></head>
<body><a class="skip" href="#main">Skip to content</a><header class="site-header"><a class="brand" href="{prefix}index.html">JD McClain<span>Technology Fluency</span></a><nav aria-label="Main"><a href="{prefix}index.html#topics">30 topics</a><a href="{prefix}guides/portfolio.html">Build your portfolio</a><a href="{prefix}guides/resources.html">Resources</a><a href="{OPEN}">Open Technology Lab</a></nav></header><main id="main" tabindex="-1">{body}</main><footer><strong>Built by JD McClain.</strong><p>Independent educational work. Northstar Learning Services and all lab records are fictional. No employer, client or student records. Practice evidence is not certification or employment experience.</p><p><a href="{BREW}">BrewByte applied learning</a> · <a href="{REPO}">Source repository</a> · <a href="{prefix}guides/resources.html#verification">Verification and limitations</a></p></footer></body></html>'''
def diagram(t):
 nodes=t['nodes']; s=f'<svg viewBox="0 0 1040 150" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="dtitle ddesc"><title id="dtitle">{E(t["title"])} conceptual walkthrough</title><desc id="ddesc">'+E('Conceptual sequence, not a packet trace: '+', then '.join(nodes))+ '</desc><path d="M105 65 H935" stroke="#4a9e99" stroke-width="3"/>'
 for i,n in enumerate(nodes):
  x=10+i*208
  words=n.split();lines=[''];
  for w in words:
   if len(lines[-1]+' '+w)>20:lines.append(w)
   else:lines[-1]=(lines[-1]+' '+w).strip()
  s+=f'<rect x="{x}" y="25" width="190" height="85" rx="8" fill="#102c3d" stroke="#73d6c5"/><text x="{x+95}" y="{61-8*(len(lines)-1)}" fill="white" font-family="sans-serif" font-size="16" text-anchor="middle">'+''.join(f'<tspan x="{x+95}" dy="{0 if j==0 else 22}">{E(line)}</tspan>' for j,line in enumerate(lines))+'</text>'
 return s+'</svg>'
for t in T:
 n=t['id']; slug=slugs[n]; (P/'assets'/f'{slug}.svg').write_text(diagram(t))
 (P/'labs'/f'{slug}.csv').write_text(t['data']+'\n')
 # Individual readable source lesson and worksheet preserve website-independent use.
 md=f"# Topic {n:02d}: {t['title']}\n\n**Fictional Northstar case · self-paced · 45–90 minutes plus optional setup**\n\n## Opening question\n{t['question']}\n\n## Explain\n{t['explain']}\n\n## Supporting technologies\n"+'\n'.join(f'- **{a}:** {b}' for a,b in t['concepts'])+'\n\n## Scenario\n'+t['scenario']+'\n\n```text\n'+t['data']+'\n```\n\n## Hands-on procedure\n'+'\n'.join(f'{i+1}. {v}' for i,v in enumerate(t['steps']))+'\n\n## Expected reasoning and limits\n'+t['expected']+'\n\n## Best practices\n'+'\n'.join('- '+v for v in t['practices'])+'\n\n## Vendors, projects and learning\n'+'\n'.join(f'- [{a}]({c}): {b}' for a,b,c in t['vendors'])+'\n\n## Optional technical extension\n'+t['extension']+'\n\n## Career practice\nRelevant role families to investigate: '+', '.join(t['roles'])+'. No current vacancy or hiring requirement is asserted.\n\nInterview: '+t['interview']+'\n\n## Sources\n'+'\n'.join(f'- [{a}]({b})' for a,b in t['sources'])+'\n\n## Portfolio evidence\nUse the [portfolio guide](../guides/portfolio.md). Submit original input, decisions, tests, actual results, limitations and source attribution. Clearly label modeled, planned and performed work.\n'
 (P/'topics'/f'{slug}.md').write_text(md)
 (P/'labs'/f'{slug}-worksheet.md').write_text(f'# Topic {n:02d} worksheet: {t["title"]}\n\nSynthetic-only exercise. Do not insert secrets or real records.\n\n'+''.join(f'## {h}\n\nWrite your own response.\n\n' for h in ['Problem and business impact','Environment, tool version and scope','Steps and decisions','Tests: expected versus observed','Failure investigation and correction','Limitations and next experiment','Sources, attribution and AI assistance'])+f'## Interview prompt\n\n{t["interview"]}\n')
 concepts='<dl class="concepts">'+''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a,b in t['concepts'])+'</dl>'
 vendors='<div class="table-wrap"><table><caption>Representative examples, not a market ranking or endorsement</caption><thead><tr><th>Vendor / project</th><th>What to investigate</th><th>Official reference</th></tr></thead><tbody>'+''.join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td><a href="{E(c)}">Documentation / product site</a></td></tr>' for a,b,c in t['vendors'])+'</tbody></table></div>'
 old=[(a,b) for a,b,k in legacy if k==n]; previous='' if n==1 else f'<a href="{slugs[n-1]}.html">Previous: {E(T[n-2]["title"])}</a>';following=f'<a href="{slugs[n+1]}.html">Next: {E(T[n]["title"])}</a>' if n<30 else '<a href="../guides/portfolio.html">Prepare your portfolio</a>'
 q,choices=t['quiz']; quiz='<form class="quiz" data-answer="'+str(t['answer'])+'"><fieldset><legend>'+E(q)+'</legend>'+''.join(f'<label><input type="radio" name="answer" value="{j}" required> {E(v)}</label>' for j,v in enumerate(choices))+'</fieldset><button type="submit">Check reasoning</button><p class="quiz-result" role="status"></p><details><summary>Read the explanation</summary><p>'+E(t['feedback'])+'</p></details></form>'
 body=f'''<div class="topic-head"><div class="eyebrow">{E(t['group'])} / Topic {n:02d} of 30</div><h1>{E(t['title'])}</h1><p class="lede">{E(t['question'])}</p><p>Core exercise: 45–90 minutes · Self-paced · Synthetic data</p><a href="../index.html#topics">All topics</a> · <a href="{slug}.md">Read Markdown source</a></div>
<div class="lesson-layout"><aside class="lesson-nav"><nav aria-label="This topic"><a href="#explain">Understand</a><a href="#architecture">See the connections</a><a href="#lab">Practice</a><a href="#practices">Best practices</a><a href="#vendors">Vendors and tools</a><a href="#check">Check reasoning</a><a href="#career">Career evidence</a><a href="#sources">Sources</a></nav><p class="small">Practice completion is self-reported, stored in this browser and not an authenticated grade.</p><label><input type="checkbox" class="complete" data-topic="{n}"> Mark this topic practiced</label><p class="storage-status" role="status"></p></aside><article>
<section id="explain"><h2>Understand the technology</h2><p>{E(t['explain'])}</p><h3>By the end, you should be able to</h3><ul><li>Explain how the components below support the business need.</li><li>Complete the scoped exercise and compare expected with observed results.</li><li>Defend a decision using your own evidence and state its limitations.</li></ul>{concepts}</section>
<section id="architecture"><h2>See the connections</h2><figure><img src="../assets/{slug}.svg" alt="Conceptual sequence: {E(', '.join(t['nodes']))}"><figcaption>A conceptual dependency sequence, not a literal network path. Explain each transition and identify the evidence needed.</figcaption></figure><div class="walkthrough">'''+''.join(f'<details><summary>{i+1}. {E(node)}</summary><p>{E("Locate "+node+" in the scenario. Explain how it depends on the other stages, using the supporting technologies above. State what you would test before trusting its result.")}</p><p>In your diagram, label the owner, input, output and a possible failure at this stage.</p></details>' for i,node in enumerate(t['nodes']))+f'''</div></section>
<section id="lab"><h2>Practice: {E(t['question'])}</h2><div class="notice"><strong>Choose your depth.</strong> Core: analyze the supplied synthetic material in a browser, text editor or spreadsheet; no paid cloud account is required. Technical extension: optional external tool, installation or account as stated below. Review tool requirements and current licensing first. No production changes are authorized.</div><p>{E(t['scenario'])}</p><h3>Supplied synthetic input</h3><pre><code>{E(t['data'])}</code></pre><p><a download href="../labs/{slug}.csv">Download synthetic input</a> · <a download href="../labs/{slug}-worksheet.md">Download worksheet</a></p><h3>Procedure</h3><ol class="steps">'''+''.join(f'<li>{E(v)}</li>' for v in t['steps'])+f'''</ol><details class="expected"><summary>Compare your reasoning and expected results</summary><p>{E(t['expected'])}</p></details><h3>Optional technical extension</h3><p>{E(t['extension'])}</p><p class="small">External-tool procedures are reviewed instructions, not claims of execution in every listed environment. Record your actual tool version, observations and deviations. See the verification record.</p></section>
<section id="practices"><h2>Best practices to verify</h2><ul>'''+''.join('<li>'+E(v)+'</li>' for v in t['practices'])+f'''</ul><p>For each practice, specify an owner, a verification test and the evidence that would show failure.</p></section><section id="vendors"><h2>Vendors, projects and tools</h2>{vendors}<p>Selection criteria: fit to the requirement, support lifecycle, integration, security controls, learning access, licensing and total cost. Examples are not exhaustive. Commercial products may require paid licenses; community editions and free learning access do not imply free production use. No purchase is required for the core exercise.</p></section><section id="check"><h2>Check your reasoning</h2>{quiz}</section>
<section id="career"><h2>Turn practice into career evidence</h2><p>Role families to investigate: <strong>{E(', '.join(t['roles']))}</strong>. These are search suggestions, not verified vacancies or a promise of job readiness. Requirements vary by employer.</p><ol><li>Search for these titles plus the supporting technologies in this lesson. Compare three current job descriptions and record repeated requirements.</li><li>Map requirements to evidence you personally produced. Mark gaps honestly and plan one additional lab or supervised experience.</li><li>Publish your original diagram, sanitized inputs, decisions and test record in your own repository after checking reuse rights. Link the relevant project in an application.</li><li>Rehearse the interview question below, explaining what you did, what failed and how you verified the result.</li></ol><blockquote>{E(t['interview'])}</blockquote><p>Resume pattern: “Independent lab project: investigated {E(t['title'].lower())}, documented [your specific action], verified [your actual result], and identified [a limitation].” Replace placeholders truthfully; do not imply employment or production implementation.</p><p><a href="../guides/portfolio.html">Start here: build your GitHub portfolio</a></p><form class="reflection" data-topic="{n}"><h3>Your learning record</h3><label for="r-{n}">Write your decision, evidence, limitations and next step. Use synthetic information only.</label><textarea id="r-{n}" rows="7" placeholder="I observed… I tested… The result was… I cannot yet conclude…"></textarea><button type="submit">Save in this browser</button> <button type="button" class="download-reflection" data-title="{E(t['title'])}">Download my learning record</button><p class="save-status" role="status"></p></form><p class="small">This form sends nothing to a server. Browser storage can be cleared, blocked or shared with other users of this browser. Download a copy you want to keep. Do not enter sensitive information.</p></section>
<section id="sources"><h2>Continue with primary sources</h2>{links(t['sources'])}<p>Reference review date: December 1, 2026. Follow current vendor instructions and verify licensing before optional tool use. Product links establish context, not independent performance rankings.</p>'''+(f'<h3>Preserved earlier lessons</h3>'+links([(a,REPO+'/tree/main/'+b) for a,b in old]) if old else '')+f'''</section><nav class="topic-pagination" aria-label="Topic sequence">{previous}{following}</nav></article></div>'''
 if n==2:
  osi=[('7 — Application','DNS, DHCP, HTTP','Resolve a fictional name and test the service.'),('6 — Presentation','Encoding, serialization, encryption concepts','Explain why encoding does not create secrecy.'),('5 — Session','Session establishment and management concepts','Distinguish application session state from a transport connection.'),('4 — Transport','TCP, UDP, ports','Observe a simulated TCP handshake and compare UDP.'),('3 — Network','IPv4/IPv6, routing, ICMP','Test a gateway and a route to another subnet.'),('2 — Data Link','Ethernet, MAC addresses, VLANs','Inspect frame forwarding and local address resolution.'),('1 — Physical','Copper, fiber, radio','Identify a disconnected simulated cable or link.')]
  table='<h3>OSI and TCP/IP: use models to investigate</h3><div class="table-wrap"><table><thead><tr><th>OSI layer</th><th>Concepts</th><th>Practice suggestion</th></tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+E(v)+'</td>' for v in row)+'</tr>' for row in osi)+'</tbody></table></div><p>The four-layer TCP/IP model groups Link (OSI 1–2), Internet (3), Transport (4), and Application (5–7). These are teaching correspondences, not rigid boundaries for every protocol. TLS, for example, should not be forced into a universal single OSI layer. Trace symptoms through dependencies instead of memorizing a one-to-one product mapping.</p>'
  body=body.replace('<section id="architecture">',table+'<section id="architecture">')
 (P/'topics'/f'{slug}.html').write_text(layout(t['title'],body,'../',t['question']))
# Topic directory includes all content without JS, grouped and filterable.
cards=''
for group in GROUPS:
 cards+=f'<section class="topic-group" data-group="{E(group)}"><h2>{E(group)}</h2><div class="topic-list">'
 for t in T:
  if t['group']!=group:continue
  cards+=f'<a class="topic-row" href="{url(t["id"])}" data-search="{E((t["title"]+" "+" ".join(" ".join(x) for x in t["concepts"])).lower())}"><span class="topic-no">{t["id"]:02d}</span><span><strong>{E(t["title"])}</strong><span class="topic-question">{E(t["question"])}</span></span><span class="practice-indicator" data-topic="{t["id"]}">Explore</span></a>'
 cards+='</div></section>'
hero='''<section class="hero"><div><div class="eyebrow">Open Technology Learning Lab / Self-paced pathway</div><h1>Understand the stack.<br>Show what you can do.</h1><p class="lede">Thirty connected topics in infrastructure, cybersecurity and practical AI. Follow a fictional organization, build something useful, and explain the evidence.</p><div class="actions"><a class="button" href="topics/01-provider-connectivity-and-the-enterprise-edge.html">Start with connectivity</a><a class="button secondary" href="guides/portfolio.html">Build your portfolio</a></div><p class="small">Built by JD McClain · Synthetic examples · No sign-in to read</p></div><div class="hero-map" aria-label="Connected learning areas"><p class="eyebrow">One fictional environment</p><h2>Northstar Learning Services</h2><ol><li><strong>Connect</strong><span>Provider handoff, premises and cloud</span></li><li><strong>Protect</strong><span>Identity, controls and security operations</span></li><li><strong>Operate</strong><span>Support, automation and software delivery</span></li><li><strong>Apply AI</strong><span>Evaluate answers, actions and business value</span></li></ol><p>Every topic ends with evidence you can explain.</p></div></section>'''
body=hero+'''<section class="intro"><h2>A learning path, not a 30-day deadline.</h2><p>Start from Topic 1 or choose a relevant area. Each lesson combines an explanation, a conceptual diagram, supporting technologies, synthetic inputs, a scoped exercise, expected reasoning, vendor references and a career evidence task. Optional technical labs have separate setup requirements.</p><div class="journey"><div><strong>Understand</strong><p>Explain the business need and the components that serve it.</p></div><div><strong>Practice</strong><p>Make a decision, run an isolated test where appropriate, and record what happened.</p></div><div><strong>Demonstrate</strong><p>Create your own evidence. Distinguish modeled work from performed work.</p></div></div><p><a href="guides/resources.html#paths">Choose a focused track</a> · <a href="guides/resources.html#legacy">Find the original ten lessons and resources</a></p></section><section id="topics" class="directory"><div class="section-title"><div><div class="eyebrow">The complete pathway</div><h2>30 essential technology topics</h2></div><p id="progress" aria-live="polite">Progress is optional and stored only in your browser.</p></div><div class="filters"><label for="topic-search">Find a topic or supporting technology</label><input id="topic-search" type="search" placeholder="Try DNS, identity, storage or AI"><label for="group-filter">Learning area</label><select id="group-filter"><option value="">All areas</option>'''+''.join(f'<option>{g}</option>' for g in GROUPS)+'''</select><p id="filter-status" role="status"></p></div>'''+cards+'''<p id="no-results" hidden>No topics match. Clear the search or choose another area.</p></section><section class="integration"><h2>Use what is already connected.</h2><p>Open Technology is the learning entrance. Technology Fluency provides the foundation. BrewByte offers additional fictional business activities. Your own GitHub repository holds your original practice evidence.</p>'''+links([('Open Technology Learning Lab',OPEN),('BrewByte applied learning',BREW),('Portfolio guide','guides/portfolio.html'),('Preserved lessons and worksheets','guides/resources.html#legacy')])+'''</section>'''
(P/'index.html').write_text(layout('From Infrastructure to AI',body))
# Learning resources and legacy map.
resources='''<div class="page-head"><div class="eyebrow">Learning support</div><h1>Resources, pathways and verification</h1><p class="lede">Choose a route, understand the boundaries and find the material already in place.</p></div><article class="guide"><section id="paths"><h2>Suggested routes</h2><ul><li><strong>IT support:</strong> 2, 3, 5, 6, 11, 12, 21, then 23.</li><li><strong>Infrastructure:</strong> 1–10, 13, 21–24, then 30.</li><li><strong>Security:</strong> 2, 6, 11–20, 23, 29, then 30.</li><li><strong>Practical AI:</strong> 5, 8, 11, 15, 22, 23, 25–30.</li></ul><p>These are learning suggestions, not job qualification or certification requirements. Beginners can take the numbered sequence; technical extensions may require earlier concepts and setup.</p></section><section id="legacy"><h2>Original ten lessons: preserved</h2><p>The day-based folders and worksheets remain at their original paths. Their concepts now sit inside broader topic lessons. Earlier content is retained for continuity; new topic pages provide the expanded pathway.</p><table><thead><tr><th>Earlier lesson</th><th>New topic</th><th>Worksheet</th></tr></thead><tbody>'''
for label,folder,n in legacy:resources+=f'<tr><td><a href="{REPO}/tree/main/{folder}">{E(label)}</a></td><td><a href="{url(n,"../")}">{n:02d}: {E(T[n-1]["title"])}</a></td><td><a href="{REPO}/blob/main/worksheets/{folder}-worksheet.md">Original worksheet</a></td></tr>'
resources+='</tbody></table><h3>Existing audience resources</h3>'+links([(label,REPO+'/tree/main/'+folder) for label,folder in [('Students','student-resources'),('Career changers','career-changer-resources'),('Recruiters','recruiter-resources'),('Consultants','consultant-resources'),('Executives','executive-resources'),('Templates','templates'),('Worksheets','worksheets')]])+'''<p><a href="../legacy/README-original.md">Original repository introduction, preserved verbatim</a></p></section><section><h2>Tools, costs and safe practice</h2><p>The browser-based analysis path requires no paid cloud services. Optional simulation, local runtime or vendor training can require installation, account registration, compatible hardware or licensed software. Check official requirements and terms. Do not assume a free trial prevents charges.</p><p>Only practice on owned or explicitly authorized isolated lab systems. No scanning, exploitation, account changes, emergency calls, production configuration changes or remote device actions are authorized by these lessons. Never publish real logs, device inventories, secrets, patient, student or customer records.</p></section><section><h2>Glossary</h2><dl class="concepts">'''
glossary={}
for t in T:
 for a,b in t['concepts']:glossary.setdefault(a,b)
resources+=''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a,b in sorted(glossary.items()))+'''</dl></section><section id="verification"><h2>Verification and limitations</h2><p>The core synthetic exercises have explicit expected reasoning. Website checks cover topic coverage, preserved legacy files, local paths and anchors, supplied data, safe rendering and learning interactions where tested. See the repository validation record for actual results.</p><p>External Packet Tracer, Windows, Linux, cloud, container, identity and SIEM labs are reviewed instructions and optional extensions. They have not all been executed in those environments. UI versions, availability and licensing can change. Record your own environment and results; never label a proposed or modeled test as performed.</p><p>Knowledge checks are practice with visible explanations. Browser-local completion and reflections are editable and are not authenticated grades. No learner tracking, analytics, remote AI calls or accounts are built into this website.</p><p>Publisher PowerPoints, screenshots, assessment banks and answer keys are not included. No exact slide alignment is claimed without reviewing the relevant deck. Educators can map topic objectives to their authorized slides privately.</p><p><a href="../VALIDATION.md">Validation record</a> · <a href="../curriculum/MAPPING.md">Legacy and teaching map</a></p></section></article>'''
(P/'guides/resources.html').write_text(layout('Resources',resources,'../'))
print('Built 30 HTML lessons, Markdown companions, worksheets, synthetic inputs and diagrams')
# Render the original portfolio guide without runtime dependencies.
def inline(s):
 s=E(s)
 s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:f'<a href="{m[2]}">{m[1]}</a>',s)
 s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
 s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
 return s
parts=[];inlist=False
for line in (P/'guides/portfolio.md').read_text().splitlines():
 if line.startswith('- '):
  if not inlist:parts.append('<ul>');inlist=True
  parts.append('<li>'+inline(line[2:])+'</li>');continue
 if inlist:parts.append('</ul>');inlist=False
 if line.startswith('# '):continue
 if line.startswith('## '):parts.append('<h2>'+inline(line[3:])+'</h2>')
 elif line.strip():parts.append('<p>'+inline(line)+'</p>')
if inlist:parts.append('</ul>')
portfolio=''.join(parts)
for folder in ['student-resources','career-changer-resources','recruiter-resources','executive-resources','consultant-resources','templates']:
 portfolio=portfolio.replace('href="../'+folder+'/"','href="'+REPO+'/tree/main/'+folder+'"')
portfolio='<div class="page-head"><div class="eyebrow">From practice to evidence</div><h1>Build a portfolio you can explain.</h1><p class="lede">Your own work, a clear decision, and evidence a reviewer can inspect.</p></div><article class="guide">'+portfolio+'<h2>Download your starting templates</h2>'+links([('Project evidence template','../templates/portfolio-evidence-template.md'),('Job evidence matrix','../templates/job-evidence-matrix.csv')])+'<h2>Quality rubric</h2><p>Score each dimension 0 (missing), 1 (partial) or 2 (clear): scope; original contribution; reproducible procedure; actual test evidence; limitations; attribution. A score supports feedback, not a credential or hiring decision.</p></article>'
(P/'guides/portfolio.html').write_text(layout('Build your portfolio',portfolio,'../'))
# Legacy and teaching mapping: exact slides require a separate private deck review.
maptext='# Content and teaching map\n\nAll original day folders and worksheets remain unchanged. New topics expand their concepts. Exact slide numbers are not asserted: no publisher deck is included in this release. Educators should map learning objectives to their authorized slides privately.\n\n| Existing concept | Preserved path | New topic |\n|---|---|---|\n'
for label,folder,n in legacy:maptext+=f'| {label} | [{folder}](../{folder}/) | [{n:02d}: {T[n-1]["title"]}](../topics/{slugs[n]}.md) |\n'
maptext+='\n## Full curriculum\n\n| Topic | Area | Main learning outcome |\n|---|---|---|\n'
for t in T:maptext+=f'| [{t["id"]:02d}: {t["title"]}](../topics/{slugs[t["id"]]}.md) | {t["group"]} | {t["question"]} |\n'
(P/'curriculum/MAPPING.md').write_text(maptext)
# Current README points to both HTML and Markdown, preserving the original intro separately.
readme='''# Technology Fluency: From Infrastructure to AI

**Thirty essential topics. Learn it. Explain it. Apply it.**

Built by JD McClain. A self-paced foundation in infrastructure, cybersecurity, operations and practical AI, using the fictional Northstar Learning Services environment.

## Start here

- [Open the HTML learning pathway](https://jdmc-services.github.io/technology-fluency-30-days/)
- [Build your GitHub portfolio](guides/portfolio.md)
- [Topic and legacy-content map](curriculum/MAPPING.md)
- [Validation record and limits](VALIDATION.md)
- [Original introduction preserved verbatim](legacy/README-original.md)

The repository address stays `technology-fluency-30-days` to preserve existing references. Topic labels replace the deadline-based presentation. All ten original day folders, worksheets and audience-resource files remain available at their original paths.

## All 30 topics

'''
for t in T:readme+=f'{t["id"]}. [{t["title"]}](topics/{slugs[t["id"]]}.md)\n'
readme+='''
## What each topic includes

A business problem, original explanation, conceptual visual, supporting technologies, synthetic input, six-step exercise, expected reasoning, best practices, representative vendors/projects, official sources, optional technical extension, knowledge check, portfolio worksheet and career guidance. OSI and TCP/IP are explicit in Topic 2 and applied across the pathway. Vendor examples are not rankings or endorsements.

## Connected learning

- [Open Technology Learning Lab](https://jdmc-services.github.io/open-technology-learning-lab/demo/): main learning entrance.
- [BrewByte](https://jdmc-services.github.io/brewbyte-risk-management-lab/): applied fictional business activities.
- [Student resources](student-resources/), [career-changer resources](career-changer-resources/), [recruiter resources](recruiter-resources/), [consultant resources](consultant-resources/) and [executive resources](executive-resources/).
- [Original worksheets](worksheets/) and [templates](templates/).

## Run and maintain

The website is buildless HTML/CSS/JavaScript with no runtime dependencies, tracking, backend or live AI calls. Read without an account. Optional technical exercises may require external software or vendor registration. The core synthetic analysis can be completed without paid cloud resources.

Source records are in `curriculum/topics.json`. Run `python scripts/build.py` after changing records or the generator, then `python scripts/validate.py`. `node --check assets/app.js` checks JavaScript syntax. Test reports distinguish actual automated checks from external-tool labs that were not executed.

The Pages workflow validates pull requests and publishes main after checks. Repository Pages settings must use GitHub Actions. No credentials belong in source files. See `PUBLISHING.md` for deployment and rollback.

## Boundaries and reuse

All new case organizations, identifiers, offers, prices, outcomes and log records are synthetic. No confidential employer, client, patient or student records, publisher slides, assessment banks or answer keys are included. The project is independent and does not represent an employer or institution.

Learners should create original evidence, disclose assistance and distinguish lab work from employment. No certification, placement or production readiness is promised. Check existing licenses and obtain appropriate permission before redistributing material; public availability is not a blanket reuse license.
'''
(P/'README.md').write_text(readme)

---
title: Web3 Learning Wiki
description: MIA_Ether's Web3 × AI notebook. Field notes from events, a topic-based knowledge base and growth guides, written for a group chat of friends who are learning too.
template: landing.html
hide:
  - navigation
  - toc
---

<section class="lp-hero" aria-labelledby="lp-title">
  <div class="lp-wrap lp-hero__grid">
    <div class="lp-hero__text">
      <p class="lp-hello">Hi, I’m MIA_Ether <svg viewBox="0 0 36 29" aria-hidden="true"><path d="M15 25C8 19-2 8 4 5c4-3 9 4 11 9C16 6 25-2 29 3c5 5-7 19-15 23"/></svg></p>
      <h1 id="lp-title">Web3 <span>×</span> AI <em>notebook<svg viewBox="0 0 202 20" preserveAspectRatio="none" aria-hidden="true"><path d="M4 15Q78 -2 197 7M32 18Q91 8 151 12"/></svg></em></h1>
      <p class="lp-hero__sub">I study information systems, go to hackathons and build with AI. These are the notes I share with friends, mostly in Chinese.</p>
      <div class="lp-actions">
        <a class="lp-btn" href="start/"><svg class="lp-icon" aria-hidden="true"><use href="#i-book"/></svg>Start reading</a>
        <button class="lp-btn lp-btn--light" type="button" data-lp-random hidden><svg class="lp-icon" aria-hidden="true"><use href="#i-dice"/></svg>Surprise me</button>
      </div>
    </div>
    <img class="lp-cover" src="../assets/notebook-cat.webp" width="1536" height="1024" alt="A kitten in red headphones naps on a notebook beside a tiny red race car" fetchpriority="high">
  </div>
</section>

<div class="lp-wrap lp-columns">
  <section class="lp-latest" aria-labelledby="lp-latest">
    <header class="lp-heading">
      <h2 id="lp-latest"><svg class="lp-icon" aria-hidden="true"><use href="#i-notes"/></svg>Latest notes</h2>
      <a class="lp-link" href="changelog/">December releases<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
    </header>
    <div class="lp-filters" role="group" aria-label="Filter latest notes" data-lp-filters hidden>
      <button type="button" value="all" aria-pressed="true">All</button>
      <button type="button" value="field" aria-pressed="false">Field notes</button>
      <button type="button" value="guide" aria-pressed="false">Career</button>
      <time datetime="2026-12-31">2026.12.31 · v3.5.0</time>
    </div>
    <ol class="lp-reports" aria-live="polite">
      <li data-type="field"><a href="../field-notes/bittensor-federation-china/#community-onboarding">
        <span class="lp-mark lp-mark--network"><svg class="lp-icon" aria-hidden="true"><use href="#i-network"/></svg></span>
        <span><strong>Bittensor community and mentoring</strong><small>First onboarding call, two study tracks and setup support</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
      <li data-type="field"><a href="../field-notes/reactive-network/#demo-day">
        <span class="lp-mark lp-mark--bolt"><svg class="lp-icon" aria-hidden="true"><use href="#i-bolt"/></svg></span>
        <span><strong>Reactive Demo Day</strong><small>Seven demos, callback evidence and judge feedback</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
      <li data-type="field"><a href="../field-notes/monad-hackathon/#project-demos">
        <span class="lp-mark lp-mark--cube"><svg class="lp-icon" aria-hidden="true"><use href="#i-cube"/></svg></span>
        <span><strong>Monad project demos</strong><small>Agent spec review, budgets, on-chain games and gas costs</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
      <li data-type="guide"><a href="../handbook/internship/#campus-career">
        <span class="lp-mark lp-mark--bag"><svg class="lp-icon" aria-hidden="true"><use href="#i-bag"/></svg></span>
        <span><strong>Campus pathways and internships</strong><small>Turn career exploration into a portfolio sample</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
      <li data-type="guide"><a href="../handbook/interview/#practice-map">
        <span class="lp-mark lp-mark--chat"><svg class="lp-icon" aria-hidden="true"><use href="#i-chat"/></svg></span>
        <span><strong>Interview practice by role</strong><small>Practice for contract, frontend and backend roles</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
    </ol>
  </section>

  <aside class="lp-topics" aria-labelledby="lp-topics">
    <h2 id="lp-topics"><svg class="lp-icon" aria-hidden="true"><use href="#i-book"/></svg>By topic</h2>
    <ul>
      <li><a href="fundamentals/" title="Forty-odd concepts in plain words, from wallets and gas to L2"><svg class="lp-icon" aria-hidden="true"><use href="#i-cube"/></svg>Blockchain basics</a></li>
      <li><a href="smart-contracts/" title="Where to start with Solidity, Foundry and contract security"><svg class="lp-icon" aria-hidden="true"><use href="#i-contract"/></svg>Smart contracts</a></li>
      <li><a href="onchain-data/" title="Where data comes from, how to query it, how far to trust it"><svg class="lp-icon" aria-hidden="true"><use href="#i-chart"/></svg>On-chain data</a></li>
      <li><a href="ai-web3/" title="Agent payments, on-chain agents, AI trading and data assets"><svg class="lp-icon" aria-hidden="true"><use href="#i-spark"/></svg>AI × Web3</a></li>
      <li><a href="ai-web3/mcp-agents/" title="How agents call tools, pay, and get kept in check"><svg class="lp-icon" aria-hidden="true"><use href="#i-bot"/></svg>MCP and AI agents</a></li>
      <li><a href="devtools/ai-coding/" title="Five weaknesses of LLMs, agents and harnesses, an AGENTS.md you can copy"><svg class="lp-icon" aria-hidden="true"><use href="#i-code"/></svg>AI-assisted development</a></li>
      <li><a href="security/" title="Where to keep a wallet, cryptography in the AI era, four layers of on-chain privacy"><svg class="lp-icon" aria-hidden="true"><use href="#i-shield"/></svg>Security and privacy</a></li>
    </ul>
    <a class="lp-link" href="knowledge/">All topics<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
  </aside>
</div>

<section class="lp-wrap lp-archive" aria-labelledby="lp-season">
  <header class="lp-heading">
    <h2 id="lp-season"><svg class="lp-icon" aria-hidden="true"><use href="#i-calendar"/></svg>2026 events</h2>
    <a class="lp-link" href="field-notes/">All field notes<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
  </header>
  <ol class="lp-calendar">
      <li><a href="../field-notes/bittensor-federation-china/"><span class="lp-calendar__r w3-num">R07</span><span class="lp-calendar__name">Federation Connect Shenzhen</span><span class="lp-calendar__type">Shenzhen · meetup</span><span class="lp-calendar__date w3-num">11.28</span><span class="lp-calendar__n">1 note</span></a></li>
      <li><a href="../field-notes/reactive-network/"><span class="lp-calendar__r w3-num">R06</span><span class="lp-calendar__name">Reactive Builder Camp</span><span class="lp-calendar__type">Online study camp</span><span class="lp-calendar__date w3-num">11.16 – 29</span><span class="lp-calendar__n">1 note</span></a></li>
      <li><a href="../field-notes/bittensor-study-camp/"><span class="lp-calendar__r w3-num">R05</span><span class="lp-calendar__name">Bittensor Study Camp #2</span><span class="lp-calendar__type">Online · completed</span><span class="lp-calendar__date w3-num">11.10 – 23</span><span class="lp-calendar__n">1 note</span></a></li>
      <li><a href="field-notes/ethshenzhen-2026/"><span class="lp-calendar__r w3-num">R04</span><span class="lp-calendar__name">ETHShenzhen 2026</span><span class="lp-calendar__type">Conference · hackathon</span><span class="lp-calendar__date w3-num">10.24 – 25</span><span class="lp-calendar__n">5 notes</span></a></li>
      <li><a href="field-notes/rustchinaconf-2026/"><span class="lp-calendar__r w3-num">R03</span><span class="lp-calendar__name">RustChinaConf 2026</span><span class="lp-calendar__type">Conference · volunteer</span><span class="lp-calendar__date w3-num">10.15 – 17</span><span class="lp-calendar__n">1 note</span></a></li>
      <li><a href="field-notes/#r02"><span class="lp-calendar__r w3-num">R02</span><span class="lp-calendar__name">Monad Metropolis Shenzhen</span><span class="lp-calendar__type">Hackathon talks · demos</span><span class="lp-calendar__date w3-num">09.26</span><span class="lp-calendar__n">2 notes</span></a></li>
      <li><a href="field-notes/ai-web3-meetup/"><span class="lp-calendar__r w3-num">R01</span><span class="lp-calendar__name">AI × Web3 Industry Meetup</span><span class="lp-calendar__type">Meetup</span><span class="lp-calendar__date w3-num">09.19</span><span class="lp-calendar__n">1 note</span></a></li>
    </ol>
</section>

<section class="lp-personal" aria-labelledby="lp-bio">
  <div class="lp-wrap lp-pair">
    <div>
      <h2 id="lp-bio">About MIA_Ether</h2>
      <p>I was born in August 2008 and study information systems in Guangdong. I’m exploring computer science and blockchain, and looking at graduate programs in Hong Kong and Singapore.</p>
      <p>I’m planning a winter study visit to Hong Kong and a trip to Consensus Hong Kong 2027.</p>
      <a href="about/" class="lp-link">More about me<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
    </div>
    <figure class="lp-postcard">
      <img src="../assets/f1/leclerc-singapore-2025.jpg" alt="Ferrari car number 16 on track during night practice at the 2025 Singapore Grand Prix" width="1200" height="675" decoding="async">
      <figcaption>
        <span><b class="w3-num lp-red">No.16</b>　Leclerc · Singapore GP 2025</span>
        <a href="https://commons.wikimedia.org/wiki/File:2025_Singapore_GP_-_Ferrari_-_Charles_Leclerc_-_FP2.jpg">Photo: Liauzh · CC BY-SA 4.0</a>
      </figcaption>
      <img class="lp-sticker" src="../assets/fcb/fc-bayern-munchen-logo.svg" alt="FC Bayern München crest" width="96" height="96" decoding="async">
    </figure>
  </div>
</section>

<section class="lp-wrap lp-pair lp-join" aria-labelledby="lp-edit">
  <div>
    <h2 id="lp-edit">Write with me</h2>
    <p>Found a mistake or attended the same event? Click the pencil on an article to suggest an edit on GitHub, or send me a note and I’ll update it.</p>
    <a class="lp-link" href="contributing/">Contributing guide<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
    <a class="lp-link" href="https://github.com/mia03ther/web3-learning-wiki">GitHub repository<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
  </div>
  <aside class="lp-qr" aria-labelledby="lp-qr-title">
      <img src="../assets/contact/wechat-qr.png" alt="WeChat QR code to add MIA_Ether as a friend" width="512" height="512" loading="lazy">
      <p class="lp-qr__title" id="lp-qr-title">A free study group</p>
      <p class="lp-qr__text">Wiki updates land in the group first, and we talk about events and what we are learning (in Chinese). Scan to add me on WeChat, mention “Wiki”, and I will add you.</p>
    </aside>
</section>

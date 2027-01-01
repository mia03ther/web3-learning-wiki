---
title: Web3 Learning Wiki
description: MIA_Ether 的 Web3 × AI 学习笔记本。活动现场笔记、按主题整理的知识库和成长路线，先写给群友，也欢迎每一个正在入门的人。
template: landing.html
hide:
  - navigation
  - toc
---

<section class="lp-hero" aria-labelledby="lp-title">
  <div class="lp-wrap lp-hero__grid">
    <div class="lp-hero__text">
      <p class="lp-hello">Hi, I’m MIA_Ether <svg viewBox="0 0 36 29" aria-hidden="true"><path d="M15 25C8 19-2 8 4 5c4-3 9 4 11 9C16 6 25-2 29 3c5 5-7 19-15 23"/></svg></p>
      <h1 id="lp-title">Web3 <span>×</span> AI <em>笔记本<svg viewBox="0 0 202 20" preserveAspectRatio="none" aria-hidden="true"><path d="M4 15Q78 -2 197 7M32 18Q91 8 151 12"/></svg></em></h1>
      <p class="lp-hero__sub">读信管，跑技术大会，打黑客松，折腾 AI。<br>记下踩过的坑，写给自己，也写给群友。</p>
      <div class="lp-actions">
        <a class="lp-btn" href="start/"><svg class="lp-icon" aria-hidden="true"><use href="#i-book"/></svg>开始阅读</a>
        <button class="lp-btn lp-btn--light" type="button" data-lp-random hidden><svg class="lp-icon" aria-hidden="true"><use href="#i-dice"/></svg>随机翻一篇</button>
      </div>
    </div>
    <img class="lp-cover" src="assets/notebook-cat.webp" width="1536" height="1024" alt="戴着红耳机的小猫趴在画着以太坊的笔记本上睡着了，旁边停着红色小赛车" fetchpriority="high">
  </div>
</section>

<div class="lp-wrap lp-columns">
  <section class="lp-latest" aria-labelledby="lp-latest">
    <header class="lp-heading">
      <h2 id="lp-latest"><svg class="lp-icon" aria-hidden="true"><use href="#i-notes"/></svg>最近更新</h2>
      <a class="lp-link" href="changelog/">12 月更新日志<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
    </header>
    <div class="lp-filters" role="group" aria-label="筛选最近更新" data-lp-filters hidden>
      <button type="button" value="all" aria-pressed="true">全部</button>
      <button type="button" value="field" aria-pressed="false">现场笔记</button>
      <button type="button" value="guide" aria-pressed="false">成长手册</button>
      <time datetime="2026-12-31">2026.12.31 · v3.5.0</time>
    </div>
    <ol class="lp-reports" aria-live="polite">
      <li data-type="field"><a href="field-notes/bittensor-federation-china/#community-onboarding">
        <span class="lp-mark lp-mark--network"><svg class="lp-icon" aria-hidden="true"><use href="#i-network"/></svg></span>
        <span><strong>Bittensor 社区与助教补记</strong><small>首次见面、双轨共学与环境答疑</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
      <li data-type="field"><a href="field-notes/reactive-network/#demo-day">
        <span class="lp-mark lp-mark--bolt"><svg class="lp-icon" aria-hidden="true"><use href="#i-bolt"/></svg></span>
        <span><strong>Reactive Demo Day</strong><small>七个项目、回调证据和评委反馈</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
      <li data-type="field"><a href="field-notes/monad-hackathon/#project-demos">
        <span class="lp-mark lp-mark--cube"><svg class="lp-icon" aria-hidden="true"><use href="#i-cube"/></svg></span>
        <span><strong>Monad 路演案例</strong><small>Agent 规格审查、预算管理、链上游戏与 Gas 开销</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
      <li data-type="guide"><a href="handbook/internship/#campus-career">
        <span class="lp-mark lp-mark--bag"><svg class="lp-icon" aria-hidden="true"><use href="#i-bag"/></svg></span>
        <span><strong>校园入行与实习</strong><small>把岗位兴趣做成能展示的作品</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
      <li data-type="guide"><a href="handbook/interview/#practice-map">
        <span class="lp-mark lp-mark--chat"><svg class="lp-icon" aria-hidden="true"><use href="#i-chat"/></svg></span>
        <span><strong>按岗位准备面试</strong><small>合约、前端和后端的练习路线</small></span>
        <svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg>
      </a></li>
    </ol>
  </section>

  <aside class="lp-topics" aria-labelledby="lp-topics">
    <h2 id="lp-topics"><svg class="lp-icon" aria-hidden="true"><use href="#i-book"/></svg>主题索引</h2>
    <ul>
      <li><a href="fundamentals/" title="40 多个概念的人话解释，从钱包、Gas 到 L2"><svg class="lp-icon" aria-hidden="true"><use href="#i-cube"/></svg>区块链基础</a></li>
      <li><a href="smart-contracts/" title="Solidity、Foundry 和合约安全的入口"><svg class="lp-icon" aria-hidden="true"><use href="#i-contract"/></svg>智能合约</a></li>
      <li><a href="onchain-data/" title="数据从哪来、怎么查、怎么判断它靠不靠谱"><svg class="lp-icon" aria-hidden="true"><use href="#i-chart"/></svg>链上数据</a></li>
      <li><a href="ai-web3/" title="Agent 支付，链上 Agent，AI 交易与数据资产"><svg class="lp-icon" aria-hidden="true"><use href="#i-spark"/></svg>AI × Web3</a></li>
      <li><a href="ai-web3/mcp-agents/" title="Agent 怎么调用工具、怎么付钱、怎么被管住"><svg class="lp-icon" aria-hidden="true"><use href="#i-bot"/></svg>MCP 与 AI Agents</a></li>
      <li><a href="devtools/ai-coding/" title="大模型的五个缺陷，Agent 与 Harness，可以直接抄的 AGENTS.md"><svg class="lp-icon" aria-hidden="true"><use href="#i-code"/></svg>AI 辅助开发</a></li>
      <li><a href="security/" title="钱包怎么放，AI 时代的密码学，链上隐私的四个层次"><svg class="lp-icon" aria-hidden="true"><use href="#i-shield"/></svg>安全与隐私</a></li>
    </ul>
    <a class="lp-link" href="knowledge/">知识库总览<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
  </aside>
</div>

<section class="lp-wrap lp-archive" aria-labelledby="lp-season">
  <header class="lp-heading">
    <h2 id="lp-season"><svg class="lp-icon" aria-hidden="true"><use href="#i-calendar"/></svg>2026 活动回顾</h2>
    <a class="lp-link" href="field-notes/">全部现场笔记<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
  </header>
  <ol class="lp-calendar">
      <li><a href="field-notes/bittensor-federation-china/"><span class="lp-calendar__r w3-num">R07</span><span class="lp-calendar__name">Bittensor 中文社区深圳见面会</span><span class="lp-calendar__type">深圳 · 见面会</span><span class="lp-calendar__date w3-num">11.28</span><span class="lp-calendar__n">1 篇</span></a></li>
      <li><a href="field-notes/reactive-network/"><span class="lp-calendar__r w3-num">R06</span><span class="lp-calendar__name">Reactive Builder Camp</span><span class="lp-calendar__type">线上共学</span><span class="lp-calendar__date w3-num">11.16 – 29</span><span class="lp-calendar__n">1 篇</span></a></li>
      <li><a href="field-notes/bittensor-study-camp/"><span class="lp-calendar__r w3-num">R05</span><span class="lp-calendar__name">Bittensor 第二期共学营</span><span class="lp-calendar__type">线上共学 · 已结营</span><span class="lp-calendar__date w3-num">11.10 – 23</span><span class="lp-calendar__n">1 篇</span></a></li>
      <li><a href="field-notes/ethshenzhen-2026/"><span class="lp-calendar__r w3-num">R04</span><span class="lp-calendar__name">ETHShenzhen 2026</span><span class="lp-calendar__type">大会 · 黑客松</span><span class="lp-calendar__date w3-num">10.24 – 25</span><span class="lp-calendar__n">5 篇</span></a></li>
      <li><a href="field-notes/rustchinaconf-2026/"><span class="lp-calendar__r w3-num">R03</span><span class="lp-calendar__name">RustChinaConf 2026</span><span class="lp-calendar__type">大会 · 志愿者</span><span class="lp-calendar__date w3-num">10.15 – 17</span><span class="lp-calendar__n">1 篇</span></a></li>
      <li><a href="field-notes/#r02"><span class="lp-calendar__r w3-num">R02</span><span class="lp-calendar__name">Monad Metropolis 深圳</span><span class="lp-calendar__type">黑客松宣讲 · 路演</span><span class="lp-calendar__date w3-num">09.26</span><span class="lp-calendar__n">2 篇</span></a></li>
      <li><a href="field-notes/ai-web3-meetup/"><span class="lp-calendar__r w3-num">R01</span><span class="lp-calendar__name">AI × Web3 产业创新交流会</span><span class="lp-calendar__type">交流会</span><span class="lp-calendar__date w3-num">09.19</span><span class="lp-calendar__n">1 篇</span></a></li>
    </ol>
</section>

<section class="lp-personal" aria-labelledby="lp-bio">
  <div class="lp-wrap lp-pair">
    <div>
      <h2 id="lp-bio">关于 MIA_Ether</h2>
      <p>08 年 8 月生，在广东读信管，最近在琢磨往 CS 和区块链方向走，也在做港三新二的升学功课。这个本子主要写给自己，能帮到群友就是意外之喜。生活嘛，图一乐 ovo。</p>
      <p>最近在筹划寒假的香港访学，还有 Consensus Hong Kong 2027。</p>
      <a href="about/" class="lp-link">更多关于我<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
    </div>
    <figure class="lp-postcard">
      <img src="assets/f1/leclerc-singapore-2025.jpg" alt="法拉利 16 号赛车在 2025 年新加坡大奖赛夜间练习赛中驶过赛道" width="1200" height="675" decoding="async">
      <figcaption>
        <span><b class="w3-num lp-red">No.16</b>　Leclerc · Singapore GP 2025</span>
        <a href="https://commons.wikimedia.org/wiki/File:2025_Singapore_GP_-_Ferrari_-_Charles_Leclerc_-_FP2.jpg">Photo: Liauzh · CC BY-SA 4.0</a>
      </figcaption>
      <img class="lp-sticker" src="assets/fcb/fc-bayern-munchen-logo.svg" alt="拜仁慕尼黑队徽" width="96" height="96" decoding="async">
    </figure>
  </div>
</section>

<section class="lp-wrap lp-pair lp-join" aria-labelledby="lp-edit">
  <div>
    <h2 id="lp-edit">这个本子谁都能改</h2>
    <p>发现哪里写错了，或是同一场活动你也在，想补上自己的见闻？点文章右上角的铅笔，在 GitHub 上提交修改就好。不会用 GitHub 也没关系，跟我说一声，我来改。</p>
    <a class="lp-link" href="contributing/">贡献指南<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
    <a class="lp-link" href="https://github.com/mia03ther/web3-learning-wiki">GitHub 仓库<svg class="lp-icon" aria-hidden="true"><use href="#i-arrow"/></svg></a>
  </div>
  <aside class="lp-qr" aria-labelledby="lp-qr-title">
      <img src="assets/contact/wechat-qr.png" alt="MIA_Ether 的微信二维码，扫码加好友" width="512" height="512" loading="lazy">
      <p class="lp-qr__title" id="lp-qr-title">免费学习小群</p>
      <p class="lp-qr__text">Wiki 更新会第一时间发在群里，其实是吹水群来的。扫码加我微信，拉你进群喵。</p>
    </aside>
</section>

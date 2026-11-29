---
title: 现场笔记 · Field Notes
description: 行业活动与线上共学的「嚼碎版」笔记：Bittensor、Reactive、ETHShenzhen 2026、RustChinaConf 2026、Monad Metropolis 深圳、AI × Web3 产业创新交流会，按时间线和主题索引。
---

# 现场笔记

<p class="w3-lead">
我去听的活动和参加的线上共学，都会整理成「嚼碎版」笔记。每篇按同一个结构写：<b>这场讲了什么 → 逐个拆解 → 小白能学到什么 → 现在能做什么</b>。
每场活动算一站（R01、R02……），按时间倒序排在下面，也可以拉到底按主题找。
</p>

## 时间线

<div class="w3-timeline">

  <div class="w3-timeline__group" id="r07">
    <div class="w3-timeline__date"><b class="w3-round w3-num">R07</b>11.28<small>深圳 · 见面会</small></div>
    <div class="w3-timeline__items">
      <a class="w3-note" href="bittensor-federation-china/">
        <p class="w3-note__title">Bittensor 中文社区深圳见面会</p>
        <p class="w3-note__desc">社区启动、Axonry 权重编辑、OpenRoboto，以及 Agent 的结果怎么验收。</p>
      </a>
    </div>
  </div>

  <div class="w3-timeline__group" id="r06">
    <div class="w3-timeline__date"><b class="w3-round w3-num">R06</b>11.16–29<small>Reactive · 线上共学中</small></div>
    <div class="w3-timeline__items">
      <a class="w3-note" href="reactive-network/">
        <div class="w3-note__meta"><span class="w3-chip w3-chip--accent">11.17 更新</span><span>跨链自动化 · 实践</span></div>
        <p class="w3-note__title">Reactive 共学：从链上事件到自动回调</p>
        <p class="w3-note__desc">Omni 更新、订阅与回调、两边怎么付费、重复事件与失败怎么查。另记环境准备、D1 大额转账告警卡和 D2 Lasna 费用参数实测。</p>
        <div class="w3-tags"><span>#Reactive</span><span>#Solidity</span><span>#跨链</span><span>#Foundry</span></div>
      </a>
    </div>
  </div>

  <div class="w3-timeline__group" id="r05">
    <div class="w3-timeline__date"><b class="w3-round w3-num">R05</b>11.10–23<small>Bittensor · 已结营</small></div>
    <div class="w3-timeline__items">
      <a class="w3-note" href="bittensor-study-camp/">
        <div class="w3-note__meta"><span class="w3-chip">11.25 更新</span><span>去中心化 AI · 结营复盘</span></div>
        <p class="w3-note__title">Bittensor 共学：从子网规则到本地 Miner</p>
        <p class="w3-note__desc">Owner、Miner、Validator 与 Yuma 怎样接起来；TAO 和 alpha 怎么区分；从概念题、钱包与工具，一路到 Docker、WSL 和本地教学链。</p>
        <div class="w3-tags"><span>#Bittensor</span><span>#Subnet</span><span>#Miner</span><span>#Docker</span></div>
      </a>
    </div>
  </div>

  <div class="w3-timeline__group" id="r04">
    <div class="w3-timeline__date"><b class="w3-round w3-num">R04</b>10.24–25<small>ETHShenzhen · 深圳</small></div>
    <div class="w3-timeline__items">
      <a class="w3-note" href="ethshenzhen-2026/">
        <div class="w3-note__meta"><span class="w3-chip w3-chip--accent">系列专题</span><span>ETHShenzhen 2026 · 5 篇</span></div>
        <p class="w3-note__title">ETHShenzhen 2026：当 AI 遇上 Ethereum</p>
        <p class="w3-note__desc">两天、500+ 人、28 个黑客松项目。专题总览里有日程、嘉宾速查和获奖项目，另有四篇场次笔记和一篇 Vitalik 安全专篇。</p>
      </a>
      <a class="w3-note" href="ethshenzhen-2026/vitalik-ai-security/">
        <div class="w3-note__meta"><span class="w3-chip">11.04 更新</span><span>Vitalik · 安全详解</span></div>
        <p class="w3-note__title">以太坊如何在 AI 网络安全危机中幸存</p>
        <p class="w3-note__desc">结合投影片内容，串起密码学假设、客户端代码与用户安全。哈希签名怎样工作，形式化验证证明什么，多签怎样真正分散风险。</p>
      </a>
      <a class="w3-note" href="ethshenzhen-2026/day2-morning/">
        <div class="w3-note__meta"><span class="w3-chip">Day 2 · 上午</span><span>安全 · 隐私 · 路线图</span></div>
        <p class="w3-note__title">Vitalik：AI 会不会成为密码学的新威胁？</p>
        <p class="w3-note__desc">哪些密码学最怕 AI、为什么偏爱哈希、你的钱包该怎么放；Winderica 讲读 / 写 / 证明三层隐私；Nym Mixnet；Strawmap 路线图与去中心化之争。</p>
        <div class="w3-tags"><span>#密码学</span><span>#钱包安全</span><span>#隐私</span><span>#ePBS</span></div>
      </a>
      <a class="w3-note" href="ethshenzhen-2026/day2-afternoon/">
        <div class="w3-note__meta"><span class="w3-chip">Day 2 · 下午</span><span>AI 开发 · Agent 边界</span></div>
        <p class="w3-note__title">AI 几分钟写完的代码，为什么要审几周？</p>
        <p class="w3-note__desc">Qi Zhou 的 AI Coding 规矩、数据上链与确权、企业 AI 先做一件小事、Agent 的信任边界、华语 Builder 走向全球、三个获奖项目。</p>
        <div class="w3-tags"><span>#AICoding</span><span>#数据资产</span><span>#Agent权限</span><span>#获奖项目</span></div>
      </a>
      <a class="w3-note" href="ethshenzhen-2026/day1-workshops/">
        <div class="w3-note__meta"><span class="w3-chip">Day 1 · 工作坊</span><span>硬件钱包 · Vibecoding</span></div>
        <p class="w3-note__title">一块开发板的硬件钱包，和 AI 写代码的底层逻辑</p>
        <p class="w3-note__desc">OSKey 开源硬件钱包现场 DIY；Tiny 熊从 LLM 训练讲到 Agent、Harness、AGENTS.md 与 Skills；FluxA 谈 x402 之后的 Agent 支付。</p>
        <div class="w3-tags"><span>#硬件钱包</span><span>#LLM原理</span><span>#Agent</span><span>#Skills</span></div>
      </a>
      <a class="w3-note" href="ethshenzhen-2026/day1-demos/">
        <div class="w3-note__meta"><span class="w3-chip">Day 1 · 黑客松</span><span>项目展示速记</span></div>
        <p class="w3-note__title">黑客松现场展示 + LP 工具 Demo</p>
        <p class="w3-note__desc">支付的「消费语义」、可复现的 AI 漏洞验证、Agent 打榜与旅行凭证；另补三组相关路演，拆解任务预算和执行凭证。</p>
        <div class="w3-tags"><span>#黑客松</span><span>#Agent支付</span><span>#安全</span><span>#DeFi</span></div>
      </a>
    </div>
  </div>

  <div class="w3-timeline__group" id="r03">
    <div class="w3-timeline__date"><b class="w3-round w3-num">R03</b>10.15–17<small>RustChinaConf · 深圳</small></div>
    <div class="w3-timeline__items">
      <a class="w3-note" href="rustchinaconf-2026/">
        <div class="w3-note__meta"><span class="w3-chip">大会 · 志愿者</span><span>10.17 现场</span></div>
        <p class="w3-note__title">RustChinaConf 2026：Rust × AI，和一次展位上的求职课</p>
        <p class="w3-note__desc">展区里谁在生产环境用 Rust、招聘墙上的 12 家公司，以及在 Kimi 展位听到的：AI 公司的两类岗位、比「熟悉某某大模型」更有用的简历、让 AI 点鼠标到底高不高效。</p>
        <div class="w3-tags"><span>#Rust</span><span>#求职</span><span>#AI岗位</span><span>#开源</span></div>
      </a>
    </div>
  </div>

  <div class="w3-timeline__group" id="r02">
    <div class="w3-timeline__date"><b class="w3-round w3-num">R02</b>09.26<small>Monad Metropolis · 深圳</small></div>
    <div class="w3-timeline__items">
      <a class="w3-note" href="monad-hackathon/">
        <div class="w3-note__meta"><span class="w3-chip">黑客松宣讲</span><span>宣讲 · 圆桌 · Demo</span></div>
        <p class="w3-note__title">Monad 黑客松宣讲与 Agent 金融圆桌</p>
        <p class="w3-note__desc">Monad 为什么快的四个技术创新、全球黑客松参赛指南、SignalPlus 的 AI 交易系统、VC 圆桌谈 Agent 如何改变金融、三个 Demo。</p>
        <div class="w3-tags"><span>#Monad</span><span>#并行执行</span><span>#AI交易</span><span>#VC</span></div>
      </a>
      <a class="w3-note" href="pitch-night/">
        <div class="w3-note__meta"><span class="w3-chip">路演夜</span><span>四个项目 Demo</span></div>
        <p class="w3-note__title">路演夜：四个 AI × Web3 项目</p>
        <p class="w3-note__desc">给 AI 发「零花钱」的钱包、浏览器里的果蝇数字员工、多 Agent 预算控制 Text Permit、完全去中心化的扑克协议。</p>
        <div class="w3-tags"><span>#Agent支付</span><span>#MCP</span><span>#预算控制</span><span>#ZK</span></div>
      </a>
    </div>
  </div>

  <div class="w3-timeline__group" id="r01">
    <div class="w3-timeline__date"><b class="w3-round w3-num">R01</b>09.19<small>交流会 · 深圳</small></div>
    <div class="w3-timeline__items">
      <a class="w3-note" href="ai-web3-meetup/">
        <div class="w3-note__meta"><span class="w3-chip">交流会</span><span>AI 工具 · Web3 中间件 · 求职</span></div>
        <p class="w3-note__title">AI × Web3 产业创新交流会：工具、落地与培训避坑</p>
        <p class="w3-note__desc">AI 让生产力平权、一句话发小红书 / 公众号的演示、MPC 动态委员会、Rollup 组件图、RWA 两条路径，外加付费培训避坑清单。</p>
        <div class="w3-tags"><span>#AI工具</span><span>#MPC</span><span>#Rollup</span><span>#避坑</span></div>
      </a>
    </div>
  </div>

</div>

## 按主题找

| 我想了解…… | 去这几篇 |
|---|---|
| **Agent 怎么花钱、怎么被管住** | [路演夜 · Text Permit](pitch-night.md) · [Day 2 下午 · 信任边界圆桌](ethshenzhen-2026/day2-afternoon.md#part-5) · [Day 1 · FluxA](ethshenzhen-2026/day1-workshops.md#part-3) |
| **钱包和资产安全** | [Vitalik 专篇 · 多签与设备隔离](ethshenzhen-2026/vitalik-ai-security.md#wallets) · [Day 1 · OSKey](ethshenzhen-2026/day1-workshops.md#part-1) · [获奖项目 Nokia Wallet](ethshenzhen-2026/day2-afternoon.md#part-7) |
| **去中心化 AI 与子网** | [Bittensor 共学笔记](bittensor-study-camp.md) · [结营复盘](bittensor-study-camp.md#camp-review) |
| **事件驱动的链上自动化** | [Reactive 共学笔记](reactive-network.md) · [合约费用与欠款](reactive-network.md#fees) |
| **Windows 上搭开发环境** | [Bittensor · 环境排错](bittensor-study-camp.md#environment) · [Reactive · Foundry 练习](reactive-network.md#my-progress) |
| **链上隐私** | [Day 2 上午 · Winderica & Nym](ethshenzhen-2026/day2-morning.md#part-2) |
| **用 AI 写代码** | [Day 1 · Tiny 熊](ethshenzhen-2026/day1-workshops.md#part-2) · [Day 2 下午 · Qi Zhou](ethshenzhen-2026/day2-afternoon.md#part-2) |
| **公链性能与路线图** | [Monad 黑客松](monad-hackathon.md) · [Day 2 上午 · 路线图圆桌](ethshenzhen-2026/day2-morning.md#part-4) |
| **项目长什么样、怎么参赛** | [黑客松现场展示](ethshenzhen-2026/day1-demos.md) · [获奖项目](ethshenzhen-2026/day2-afternoon.md#part-7) · [路演夜](pitch-night.md) |
| **Rust、开源和 AI 公司求职** | [RustChinaConf 2026](rustchinaconf-2026.md) · [Kimi 展位聊天](rustchinaconf-2026.md#part-3) |
| **求职和避坑** | [交流会 · 培训避坑清单](ai-web3-meetup.md#training-checklist) · [RustChinaConf · 比「熟悉某某大模型」更有用的东西](rustchinaconf-2026.md#part-3) |

## 阅读提示

- 笔记里的概念，大多能在 [核心概念词典](../fundamentals/core-concepts.md) 和 [安全与隐私](../security/index.md) 里查到人话解释；
- 人名、项目名和专有名词都按官方资料查证过；
- 讲者提到的产品、论文、事件都尽量查证过并附了链接；发现错误欢迎在群里说，或者点右上角 ✏️ 直接改。
- **关于图片**：活动海报和照片的来源见各图图注；官方图片版权归主办方和摄影师所有，个人现场摄影署名 MIA_Ether，投影片内容归演讲者所有，只用于学习记录和非商业分享，不适用本站的 CC BY-NC-SA 协议；照片里人物的肖像权归本人所有。如果你是版权方或照片里的人，不希望出现在这里，在群里说一声或在 GitHub 提 Issue，我会尽快删除或打码。

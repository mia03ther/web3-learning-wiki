---
title: Federation Connect · Bittensor 中文社区深圳见面会
description: 2026 年 11 月 28 日深圳活动笔记，记录 Bittensor 中文社区启动、Axonry 权重编辑竞赛、OpenRoboto 与产业圆桌。
---

# Federation Connect：Bittensor 中文社区深圳见面会

<div class="w3-meta">
  <div><span class="k">活动</span><span class="v">Federation Connect · R07</span></div>
  <div><span class="k">时间</span><span class="v">2026.11.28 · 14:00–18:00</span></div>
  <div><span class="k">地点</span><span class="v">深圳南山区</span></div>
  <div><span class="k">组织</span><span class="v">Federation China · HackQuest</span></div>
</div>

<figure markdown>
![Federation Connect 深圳见面会官方海报](../assets/posters/r07-bittensor-federation.jpg)
<figcaption>图源：Federation China 官方活动页</figcaption>
</figure>

前几天刚整理完[第二期 Bittensor 共学营](bittensor-study-camp.md#camp-review)，在本地教学链上摸过注册、端点和评分流程。这次深圳见面会换了个角度：真实子网会把什么当作贡献？拿到一份模型改进方案之后，又怎么判断它真的有效？

## 中文社区正式启动

Bittensor Federation China 由 Opentensor Foundation 与 HackQuest 联合发起，深圳这场是启动后的首场线下见面会。活动介绍里提到的方向包括高校巡回、城市沙龙、技术共学、黑客松与生态资源对接。具体的下一场活动时间可以看主办方的活动日历。[官方活动页](https://luma.com/hackquest-mi1t)

现场用「开源 AI 的激励层」帮助大家理解 Bittensor。落到一个子网，先问谁定义任务，谁提供结果，谁评估结果，以及评估怎样影响权重和激励。每个子网的工作可以很不一样，比如提交模型改进方法、训练机器人模型或提供算力。[Bittensor 子网说明](https://guides.learnbittensor.org/subnets/understanding-subnets)

## SN99 Axonry：提交一个改进模型的方法

Axonry 的比赛围绕模型权重展开。参与者通过 Pull Request 提交方法，内容可以是文字说明和代码，并用链上承诺绑定方法摘要。评审检查后，Agent 在 GPU 环境执行方法，产出模型权重修改。子网重建模型，再用基准测评与当前冠军比较。[Axonry 项目说明](https://github.com/AxOrganization/axonry/blob/main/README.md)

```mermaid
flowchart TB
    A["参与者提交方法 PR，并在链上记录摘要"]
    A --> B["评审检查方案"]
    B --> C["Agent 在 GPU 环境执行，产出权重修改"]
    C --> D["重建模型，与当前冠军做同题评测"]
    D --> E["根据规则确定结果，验证者提交权重"]
```

我在这里分清了两种「权重」：**模型权重**是参数，决定模型怎么表现。**子网权重**是验证者对参与者的评分信号，影响激励分配。链上承诺可以核对哪份方法被提交，实验有没有跑对、测试集能不能衡量改进，还要看链下执行与评测规则。Axonry 仓库也说明了验证者读取由项目方签名发布的权重这一环。[项目仓库](https://github.com/AxOrganization/axonry)

现场还分享了两条探索方向：用基准测评检验小模型改进，以及在端侧把模型、推理引擎和 Agent 接起来。前者要看测试覆盖和能力回退，后者要看本地运行时的数据流、外部调用与权限。这些是团队分享的方向，具体进度看项目公开材料。[Axonry 官网](https://axonry.ai/)

## SN80 OpenRoboto：用机器人任务评估模型

同场介绍的另一个案例是 OpenRoboto。项目公开资料把机器人视觉、语言与动作模型的改进放进比赛里，用机器人任务的表现比较提交结果。把两个案例放在一起看，SN99 的输入是权重编辑方法，SN80 的输入是机器人模型，两者都需要先规定怎样算一次有效提升。[OpenRoboto 子网说明](https://github.com/openroboto-ai/openroboto-subnet/blob/main/docs/SUBNET_OVERVIEW.md)

## 圆桌：怎么知道 Agent 把活干对了

有嘉宾谈到，企业更容易评估一个能嵌进业务流程、结果可验收的工具。写代码有编译与测试，机器人成不成功要看动作有没有完成，进到制造业还可能需要传感器、模拟环境或人工质检。场景越具体，越能找到反馈来自哪里，也越容易说清什么情况需要人接手。

圆桌里也有人分享走访制造企业时看到的 Agent 应用。这些案例可以当作找场景的线索：先问工序中哪一步重复、做错的成本多大、现有人员怎么验收，再决定模型要做哪一段。

## 现在能做什么

- [ ] 打开 Axonry 的项目说明，找出提交、审核、执行和评分各由谁负责。
- [ ] 给一个小模型任务写三条验收标准，至少包括正常输入、边界输入和一项不能退步的能力。
- [ ] 回看[共学营的本地实操](bittensor-study-camp.md#camp-review)，对比端点、评分和已生效权重分别需要怎样的证据。

## 补记：从第一次 Onboarding 到新一期共学 {#community-onboarding}

第一次线上 Onboarding 介绍了社区日常参与方式。除了高校分享和城市聚会，也可以从整理教程、翻译资料、读源码、提交 PR 这些小任务开始。做完留一个能打开的链接，方便别人复查，也能积累自己的作品。

新一期共学把入口拆成两条。体验路线先认识钱包、子网和基本角色。开发者路线先熟悉 CLI 和元图，再在本地教学链上体验矿工和验证者，最后接触 Docker 和进程守护。作业改为先整理到外部页面，再提交链接，学习笔记积分走单独入口。这些是当期说明。

这次我也参与助教答疑。上一期最费时间的是把 Windows、WSL、Docker 和链上状态分开查。答疑时先问命令在哪个终端执行、连的是哪条链、日志第一处报错是什么，再决定查环境、服务还是注册状态。[第二期实操复盘](bittensor-study-camp.md#camp-review)

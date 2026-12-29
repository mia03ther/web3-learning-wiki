# 面经题库

> 区块链 / Web3 方向的面试题库与本地资料索引。技术岗（合约 / 前端 / Go 后端）
> 与综合认知都覆盖，建议配合 [实习与求职指南](./internship.md) 使用。

## 怎么刷

1. **先建框架**：通读 [核心概念词典](../fundamentals/core-concepts.md)，能讲清每个术语；
2. **按目标岗位刷**：合约岗刷 Solidity/EVM，前端岗刷 dapp 前端，后端刷 Go；
3. **动手验证**：每道题自己写一遍答案 / 跑一段代码，不要只看不练；
4. **沉淀到知识库**：把高频题整理成自己的问答笔记。

## 在线题库（免费，持续更新）

### 区块链综合

| 资源 | 内容 |
|---|---|
| [ChainEye 区块链面试仓库](https://github.com/the-web3/chaineye-blockchain-interview) | the-web3 整理的区块链综合面试题，覆盖广、社区维护 |
| [牛客 · 区块链面经](https://www.nowcoder.com/discuss/353154773744558080) | 真实候选人的面经汇总，了解实际提问风格 |

### Solidity / EVM

| 资源 | 内容 |
|---|---|
| [Solidity 面试题系列（登链）](https://learnblockchain.cn/article/7257) | 系列共 5 篇（7257 / 7260 / 7264 / 7268 / 7275），合约高频问答 |
| [EVM 原理详解](https://learnblockchain.cn/article/4800) | 以太坊虚拟机、交易执行与存储原理 |
| [RareSkills Gas 优化（中文）](https://decert.me/tutorial/rareskills-gas-optimization/) | Solidity Gas 优化技巧，进阶与面试高频 |
| [Professional Solidity · Gas](https://github.com/anbang/professional-solidity/blob/main/docs/forever/21.gas.md) | Gas 与 EVM 机制深入 |

### Go 后端

| 资源 | 内容 |
|---|---|
| [Go 程序员面试笔试宝典](https://golang.design/go-questions/) | Go 语言核心知识体系，面试速查 |
| [Go 面试题合集](https://github.com/mao888/golang-guide/blob/main/golang/go-Interview/GOALNG_INTERVIEW_COLLECTION.md) | 大量 Go 面试题分类汇总 |
| [高性能 Go · 逃逸分析](https://geektutu.com/post/hpg-escape-analysis.html) | 内存分配与逃逸，性能高频题 |
| [Go 高并发](https://github.com/IBBD/IBBD.github.io/blob/master/golang/golang-high-concurrence.md) | goroutine / channel / 并发模式 |

## 本地资料主题索引

> 以下为个人收集的资料（PDF），这里只列**覆盖主题**作为复习清单；请通过正规渠道
> 获取，复习时对照主题逐个攻克。

| 资料 | 覆盖主题 |
|---|---|
| CEX 面经整理 | 中心化交易所业务、产品与岗位题 |
| dapp 前端面试题 | Web3 前端、Ethers.js、钱包连接、链上交互 |
| EasySwap 合约方案设计 | DEX 合约设计、撮合 / 兑换逻辑 |
| NFT Market 项目面试指南 | NFT 市场全栈、合约与前端 |
| NFT Marketplace 架构分享 | NFT 市场架构设计 |
| Solidity 面试题答案 | 合约核心概念问答 |
| 合约面试题 | 合约编写与常见问题 |
| 钱包相关面试题 + 答案 | 钱包原理、签名、账户抽象 |
| Golang 面试题（两份） | Go 后端基础与进阶 |
| 区块链行业特点及要求 | 行业认知与岗位要求 |
| 简历模板 A–I（合约 / Java） | 合约方向简历范例与排版 |

## 简历要点

- **一页、英文**，结构：教育 / 技能 / 项目（黑客松）/ 实习 / 开源链接；
- 每条经历用「**做了什么 + 结果 / 数据**」描述，例如「用 Foundry 写测试，覆盖 X 个分支」；
- 每个 GitHub 项目都要有 README、能运行、最好有 Demo；
- 统一「个人名片」：GitHub、个人网站、X、LinkedIn 互相链接。

---

> 系统课程见 [精选课程中心](../roadmap/courses.md)；更多手册与资料见
> [资料与手册](./resources.md)。

## 按岗位整理练习 {#practice-map}

结合 Moledao 的准备材料，可以按目标岗位挑题。合约方向先练钱包签名、权限、交易失败与测试，再用 NFT 市场案例讲挂单、成交和取消。前端方向用一个小型 DApp 讲清钱包连接、网络不匹配、交易等待和失败提示。后端方向用 Go 或 Java 项目说明交易状态、重试、幂等和对账。

练习时先用自己的项目举例，再补原理。每个案例留一条能核对的证据，例如测试结果、代码位置或可运行的演示。

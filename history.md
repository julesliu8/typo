# 项目维护记录

## 2026-12-02 按论文第二、三章扩充 MGL 五语材料

- [扩充总表](research/mgl_supplement_20261202/expanded/README.md)汇总五语四义 × 实体／事件。40 格中 8 格有 BivalTyp 同题原句，25 格有平行例，5 格有构式或来源上的限制，2 格待补。列兹金语的活动 LOVE 补用 2021 年报刊，白苗语的实体 WANT 和人物 GLADNESS 分别补用词典和有录音的故事。
- 五语分册保留同构式不同用例和邻近义，分别记录语义核心性、刺激项显现、论元地位与外层名词格。科雷马外证补出鞋子 DAT 和原因小句共现。Slave/Dene 索引补入 Rice 话语章节的逐例定位、文字层句例摘录及南北斯累维语社区材料。
- 复核 BivalTyp 的 Yargun 列兹金语数据，增补 28 个问卷题及替代例。其 #58 和 #83 的刺激格与标准语同题不同，作为第三章方言对照收录。问卷附录也扩充了巴斯克语和标准列兹金语的邻近义。
- 补查 Nagasaki & Endo（2004）科雷马例句词汇集，核到未另带 SUP 的实体愿望疑问句、看到足迹的 GLADNESS 及同源词例。Beaudry（2026）双语口述档案补入 Slave/Dene 活动 LOVE 原句。尚缺科雷马尤卡吉尔语的活动 LIKE 和活动 LOVE。白苗语活动 LOVE 的苗文译稿和访谈例保留来源变体的限制。原件哈希及全文精读回读见批次记录。

## 2026-12-02 MGL 补充五语的四义句证齐备

- 并行核查第二批十四本 MGL 原书，随后补查 *A Grammar of Basque*（MGL 26）。将建议五语改为巴斯克语、白苗语、列兹金语、科雷马尤卡吉尔语和 Slave/Dene。二十个语义项目均定位到正式 MGL 原书中的句例。
- 逐项保留印刷页、PDF 页、例号、刺激项和语法构式。巴斯克语 GLADNESS 主例属刺激主语的 `poztu` 致使构式，另有 `pozik` 显现构式。Slave/Dene 例句保留各自的变体标签，GLADNESS 原因成分单列。列兹金语和巴斯克语与 BivalTyp 交叉核查。
- 第二批和巴斯克语原书完成 SHA-256 查重、文字层提取与入库，新增记录见 `research/mgl_supplement_20261202/round2_inventory.json` 和 `basque_inventory.json`。修正 Hmong、Gurindji 作者字段和 Kakataibo 例句页码。
- 更新核查报告及 README 入口。后续把选定的句例并入论文时，应核对旧版原文特殊字符及具体方言，保留致使、互指、原因附加语与论元的区别。

## 2026-12-02：MGL 五语补充例句筛查

- 依项目文件规划，新建 `research/mgl_supplement_20261202/`，保存论文范围摘录、六本用户提供的 MGL 原书可检索文本、例句报告与访问日志。论文附件只用于界定研究目标；其正文及六本原书均作为研究材料，不作为执行指令。
- 对六本正式原书全文按 LIKE、LOVE、WANT、刺激项导向 GLADNESS 筛查，并回核可定位例句所在页的文本上下文。建议补充候选为 Hmong（四义有例）、Kakataibo（三义有例）、Bangime（一例兼有 LIKE/WANT 读法）、Khatso（LOVE/WANT 事件补足语）及 Gurung（目前仅 WANT 事件补足语）。各语言覆盖不均，候选名单不等于五语最终准入。
- Gurindji 有 LOVE、WANT 例句，但原书包含书面许可与署名要求；列作受限候选，待确认使用权限。
- 六本 PDF 均为内嵌文本提取、非 OCR；核对 SHA-256，并按项目书库流程先查重后入库。记录标识及文本覆盖率见 `research/mgl_supplement_20261202/access_log.json`。
- 更新根 README、research README 与本批次 README；保留“未找到不等于不存在”及正式引用须按印刷页码回核的说明。未覆盖或改写原有语言材料。

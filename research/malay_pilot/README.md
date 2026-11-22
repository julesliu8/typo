# 马来语心理谓词采集与复核

先读 **[马来语心理谓词：实体／事件构式的例句与标注](../../02_语言材料/马来语/马来语心理谓词_实体事件构式_例句与标注.md)**。本目录保存其结构化数据及来源证据；范围为马来西亚 DBP 的马来语资料，砂拉越马来语、古典马来语和印尼语不混入。

## 当前材料

2026-11-22 合计39条编号记录：此前28条加11条 Korpus DBP 完整句例，覆盖 LIKE、LOVE、WANT 的实体与事件 NP，也新增 HAPPY 裸状态候选和人物对象候选；另有不重编号的 `AKAN` 精确词串补查。辞典、正文、标题分开，不作自然会话频率统计。逐例给来源原文、词目恢复及缩写展开、分词与 gloss、项目中译、E/Y、内容类型、句法实现及判断限制。

已见 LIKE／LOVE 的实体 NP、WANT 裸实体与事件 NP、`suka`＋词汇事件 NP，以及 `mencintai`＋活动 NP 候选。HAPPY 裸 `prestasi` 是状态候选，`senang dengan` 人物例仍有 LIKE／舒适／高兴的重叠。满意的方式 NP、氛围 NP、VP、原因从句及后悔义分开记录。最终 `comparison_eligible` 与 `semantic_node_final` 保留空值；主文矩阵给出逐格样本状态，不是最终0/1表。

## 文件

|文件|内容|
|---|---|
|[逐例主文](../../02_语言材料/马来语/马来语心理谓词_实体事件构式_例句与标注.md)|日语稿式逐例研究文档；实体／事件对照、框架及八节点证据表|
|[examples.json](examples.json)|39条记录（含标题候选与边界例）；含来源、原文、gloss、E/Y、内容与形式及保留意见|
|[examples.csv](examples.csv)|同39条的表格导出，UTF-8 BOM；保留稳定例号|
|[lexical_inventory.json](lexical_inventory.json)|已见词形、例号、词义限制及尚待采例的候选|
|[corpus_sources.json](corpus_sources.json)|DBP、已发表研究及会话／朗读／历史语料的访问状态|
|[source_pages](source_pages/)、[source_text](source_text/)|原PRPM词条、标题索引和上一批Korpus弹窗；MY18另存双语参考段。本轮逐格审查目录另存新例证据|
|[source_snapshot_manifest.json](source_snapshot_manifest.json)、[本轮清单](supplement_snapshot_manifest_20261119.json)|采集 URL、日期及网页 SHA256|
|[本轮采集说明](supplement_20261119.md)|11月19日的9条新增材料及11月21日的11条例句追补|
|[逐格审查与原始 KWIC 批次](gap_audit_20261119/)|LIKE、LOVE、WANT、HAPPY 的查询词、批次大小、人工筛查、完整句线索及受阻记录；[矩阵摘要](gap_audit_20261119/matrix_audit.json)|
|[AKAN 标记补查](akan_alternation_20261122/README.md)|`suka` 及 LOVE／HAPPY 相邻谓词的精确短语检索；含完整句、词典线索、重复／误命中判定和与 Ø／其他标记交替的限制|
|[source_corrections.json](source_corrections.json)|初查转录、词目恢复与版次的勘误|
|[history](history/)|复核前的8条JSON／CSV，仅供追溯|
|[build_materials.py](build_materials.py)|当前39条人工核实规格、主文及矩阵状态模板|
|[validation.json](validation.json)|生成时的原引文匹配、词／gloss对齐、48格状态及问号计数、主文校验记录|
|[资料与资源评估](../../02_语言材料/马来语/马来语心理谓词_资料初查与语料可行性.md)|待读论文、语料资源规模及访问限制|

## 编码约定

- 辞典、参考资料、语料库、母语者 elicitation 与论文引例分别标来源类型。
- 词义可以重叠；裸词与派生词形分开，具体语境与辞典义项分别判断。
- 内容与形式分开：词汇事件 NP、生产性事件名物化、VP 及原因从句不可互换；食品、衣物、作品按普通实体记录。
- `E-Ø` 只指显现 E 无可见标记，不等于主格或省略。未表达 E 明记未表达；`PADA/KEPADA/AKAN/DENGAN/ATAS` 为表形标签。内层事件参与者的标记不算外层 Y。
- `meN-` 不统一标 TR，带 `-kan` 不自动判心理使役。保留完整词形，再由具体语法分析功能。
- 缺例为未知；不填0，不以词根或英译补齐节点。
- “本批未检得”只对应逐格审查文件所列的限量显示批次，不证明目标构式在马来语中罕见或不存在。

## 来源与继续采集

DBP PRPM 的 *Kamus Dewan Edisi Keempat*、*Kamus Pelajar Edisi Kedua* 及双语参考资料已核至具体条目。网页及引文保留作本项目核读证据，未视为开放许可语料。

Korpus DBP 公共检索已核可用，完整句弹窗可检索书面出版物；PRPM报纸索引可列标题元数据。会话依赖及结果显示上限详见本轮采集说明。

Chung（2022）的25情绪词语料研究和 Goddard（2001）的 hati 章节目标正文尚未取得。Chong et al.（2012）会话语料目前只有论文及机构记录；MASS（Tan et al. 2009）为新闻朗读。资源受限不妨碍分析已核实例，但当前材料不足以概括语言整体频率或所有八节点分布。

再生成并核对：

```sh
research/.venv/bin/python research/malay_pilot/build_materials.py
```

此命令确认每条原引文存在于本机正文、分词与 gloss 数量相符，并生成JSON、CSV、主文和复核记录；它不代替人工语义与句法复核。

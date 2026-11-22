# 藏语心理谓词采集

**后续拉萨来源扩展：**[TSC公开摘引与语料评估](lhasa_corpus/README.md)。除现有25条教材记录（其中19条属Bartee拉萨子库）外，新增6条例句、7个分句，来自明确采于拉萨的自然会话论文；全量转写和录音因参与者保护而保密。NICT-Tib1、XBMU-bo-Lhasa31是配有转写的新闻朗读语料包，但本轮未能单独取回可检索文本。现有材料过少且语体不平衡，不足以系统研究拉萨藏语心理谓词；藏语暂作探索性材料，不纳入核心跨语言结论。

**本机最新入口：[第二轮逐词标注与实体／事件补例](../../02_语言材料/藏语/藏语心理谓词_逐词标注与实体事件补例_第二轮.md)。** 2026-11-18从Windows导入两教材PDF、逐页文本、核页图及首轮19条数据；PDF哈希已核。第二轮为25条逐词标注记录（新增6条）、18条NP形式候选及7条背景。LIKE事件名物化NP已补齐；TB17据原页补回nga，E由旧版省略改为显现ZERO。首轮文件作为历史记录保留，下面原分组只描述首轮。

- [第二轮合并主表](round2/all_examples_with_gloss.json)、[新增例](round2/examples.json)、[实体事件表](round2/entity_event_table.json)、[NP候选](round2/current_np_form_candidates.json)、[背景](round2/background_examples.json)。
- [勘误](round2/source_corrections.json)、[本机导入记录](round2/local_import.json)、[第二轮校验](round2/validation.json)。旧的gloss审核建议也留档；TB17以本轮勘误为准。
- [逐例CSV](round2/藏语逐例语料表.csv)、[对照CSV](round2/实体事件对照表.csv)、[Excel](../../outputs/01a1de2d-43be-7951-ba62-602845f1c9cf/藏语心理谓词_实体事件对照与逐例gloss.xlsx)。
- `round2/build_round2.py`从首轮与补例输入重建本轮数据／报告，保留原首轮文件；在项目根目录运行。`round2/build_workbook.mjs`创建Excel，需使用已配置的artifact-tool运行环境。

本机没有复制`download_parts/`与`manual_download_parts/`；`maintenance.json`及下载链是源端历史记录，不表示本机存在这两目录。不要重复下载或清理Windows源端。

首轮阅读从[分来源整理稿](../../02_语言材料/藏语/藏语心理谓词_首轮语料与标记核查.md)进入。全库19条句例，分为Bartee拉萨教材15条和Tournadre标准口语补充4条；6个词项／表达有句例，另有3个仅词表条目。两种来源变体分开，不合并成同方言自由格交替证据。

## 首轮语料怎么分

|阅读用途|条数|例号|
|---|---:|---|
|普通实体NP记录（形式候选）|9|TB01、03–06、08–11|
|疑问NP，内容未定|2|TB02、07|
|义项或体验者实现需另核的NP记录|3|TB12、17、18|
|VP或未显现Y的背景|5|TB13–16、19|

前三类合计14条外层NP形式候选，尚未完成语义与题元验收；全部句例的`comparison_eligible`及最终语义节点仍为`null`。普通实体9条也不等于已经验收。VP是实现类型，不是格；省略E与显现但零标记的E分开。

## 数据职责与入口

|文件|职责|
|---|---|
|[examples.json](examples.json)|19条主记录，保留原例号、转录、来源译文、页码、表形和分析备注|
|[current_comparison_examples.json](current_comparison_examples.json)|主表中14条外层NP形式候选的筛选视图；文件名沿用，不表示已验收|
|[background_and_boundary_examples.json](background_and_boundary_examples.json)|其余5条背景，与14条候选互斥并覆盖主表|
|[corpus_index.json](corpus_index.json)|只按例号关联来源子库、阅读分类和复核提示，不重复保存原句|
|[lexemes.json](lexemes.json)|6个有句例表达与3个纯词汇条目；满意目前没有完整句|
|[sources.json](sources.json)|2本实际采例教材与2个尚未核读的Mouton目标来源，使用状态分别记|
|[frame_analysis_evidence.json](frame_analysis_evidence.json)|来源作者的格／名物化分析，与项目独立语法关系诊断分开|
|[coverage.json](coverage.json)、[validation.json](validation.json)|分来源覆盖、分类计数、PDF完整性及数据对应核查；不是最终语义地图输入|

藏文为项目据页图手工转录；Wylie、gloss、中译与E/Y分析为项目提供，英语保留来源译文。尚无第二人转录复核。主表是本轮整理的依据，筛选表和阅读分类不能另行改写为互相冲突的版本。

## 原始证据留在原批次

|文件|状态与定位|
|---|---|
|[bartee_lhasa.pdf](bartee_lhasa.pdf)|Bartee & Nyima Droma 2000，274 PDF页；正文印刷页＋2＝PDF页；标题／版权／前言及所引页已有核读记录；非Mouton|
|[tournadre2003.pdf](tournadre2003.pdf)|Tournadre & Sangda Dorje 2003，543 PDF页；印刷页与PDF页非固定偏移，逐例定位；标准口语不等同严格拉萨城市方言；非Mouton|
|`page_images/`、`manual_page_images/`|两本教材核页图，阅读稿逐例链接；词汇／语法说明的核页记录也保留|
|`pages/`、`manual_pages/`|逐PDF页抽取文本；藏文OCR不可用，不能据乱码重构原句|
|[bartee_small_ranges_source.json](bartee_small_ranges_source.json)、[tournadre_small_ranges_source.json](tournadre_small_ranges_source.json)|成功下载链、Range请求和SHA256；不保证原出版扫描无缺页|
|其他`*_source.json`、目录HTML及检索JSON|包含失败、书目、目录或访问记录，文件存在不等于正文已经核读|
|[maintenance.json](maintenance.json)|下载维护记录；两个分片目录保留原位并已忽略，不运行下载器重复取回|

## 重建与维护

文件规划：阅读稿和阅读入口放`02_语言材料/藏语/`；数据、原始证据与脚本放本目录，整理备份放根目录隐藏的`.project_backups/`。

`organize_corpus.py`只从现有JSON重建阅读稿、阅读分类索引、覆盖统计和整理校验，不改逐例主表、词项或来源。也可运行`build_pilot.py --organize-only`完成同一操作；它会先核对候选／背景分区、例号、页图和PDF哈希，再写整理输出。

完整采集重建仍由`build_manual_supplement.py`与`build_pilot.py`完成，会使用脚本内保存的旧转录和人工核页输入，重写主数据。运行前必须比对现有人工修改。`manual_*_verified.json`、`manual_report_addendum.md`保留补充批次输入和当时说明；当前阅读稿不再把补记重复追加到正文。`download_*ranges.py`仅为取回工具，本轮不运行。

首轮结束时满意完整句、拉萨子库事件NP等仍待补证；本轮已补LIKE事件NP，其余缺口以第二轮表为准。Zeisler2004、Yukawa2017的Mouton目标正文未读，课程来源要求保持未完成。未知不编码成不存在；联网失败沿用7897重试规则。

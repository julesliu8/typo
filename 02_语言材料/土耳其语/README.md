# 土耳其语心理谓词材料

当前阅读稿：[实体／事件构式与逐例标注](土耳其语心理谓词_实体事件构式_例句与标注.md)。原始31例来自BivalTyp、Routledge参考语法、教学网站和一篇大学采访；本轮新增T32为 `hoşuna gitmek` 的事件名物化主语候选，来源仍是教学网页。逐例保留原句、形态切分、Leipzig gloss、项目译文、E/Y、目标内容类型、表面格与句法实现。

土耳其语依据2026-11-17选样复核恢复为优先候选，当前例句仍未按最终NP范围、意义和文献来源要求完成验收。普通名词宾语无格尾记 `ZERO_OBJECT`，事件名物化记 `NMLZ_NP` 并保留事件内容；嵌入事件内部的格不计作外层心理谓词的Y标记。

## 当前整理结果

|文件|用途|
|---|---|
|[examples.json](../../research/turkish_pilot/examples.json)、[examples.csv](../../research/turkish_pilot/examples.csv)|32条逐例数据；T01–T31为原记录，T32为未验收候选|
|[sources.json](../../research/turkish_pilot/sources.json)|出处、来源类型与本地证据文件；K20是未核正文的书目候选|
|[frame_groups.json](../../research/turkish_pilot/frame_groups.json)、[frame_content_audit.json](../../research/turkish_pilot/frame_content_audit.json)|按外层框架和暂定实体／事件标签检索；不是最终八节点表|
|[gap_audit.json](../../research/turkish_pilot/gap_audit.json)|缺例、描述性依据及有限检索范围|
|[validation.json](../../research/turkish_pilot/validation.json)|例数、逐词 gloss 对齐及尚未赋最终准入／语义节点的状态|
|[采集目录说明](../../research/turkish_pilot/README.md)|原始网页、PDF、文本摘录、来源与脚本索引|
|[Windows重选书目快照](../../research/turkish_pilot/reselection_20261117/)|Kornfilt章节及检索记录的本机副本；Windows原目录保留未动|
|[历史版阅读稿](../已移出样本/土耳其语/土耳其语心理谓词_实体事件构式_例句与标注.md)|11月12日原稿快照，保留旧链接和当时判断|
|[NSM检索补记](../已移出样本/土耳其语/NSM心理谓词研究_土耳其语_检索补记.md)|土耳其语情感词NSM研究的检索范围与限制|

## 来源状态

- Göksel & Kerslake 2005、Kornfilt 1997均为Routledge参考语法；可支持语法分析和原句，但不满足项目另行要求的Mouton来源条件。
- Kornfilt 2020 “DOM and DSM in Turkish”与土耳其语差异标记相关，书目信息已核；Crossref只列De Gruyter，Mouton品牌、全文内容及是否覆盖目标心理谓词均未核，暂不计为已满足来源。
- “Naked Partitive Phrases in Turkish”（Kornfilt，DOI [10.1515/9783110908985.107](https://doi.org/10.1515/9783110908985.107)）只见于标题检索结果，显示Mouton出版；正文、章节范围及心理谓词相关性待核。
- Mouton是品牌层面的来源要求，不能从De Gruyter DOI或检索结果自动推定；书目检索与正文实际使用分开记录。

## 优先补核

- T32的 `vakit geçirmek` 含派生形式 `geçir-`。心理谓词 `hoşuna gitmek` 本身是主动形式，但若项目排除规则也排除嵌入事件内部的派生／CAUS形式，该例不能进入严格比较表。
- Göksel & Kerslake 2005 p.366确实把 `beğen-` 列为可取 `-mA` 宾语的态度动词；该处完整例句使用 `affet-`，目前没有 `beğenmek` 选择事件补语的合格完整例。
- `âşık olmak` 目前仅有BivalTyp人物DAT例；本轮未取得事件对象例。两项缺例均不说明构式罕见或不合语法。
- 对T01–T32逐条确认当前NP范围、语义读法及来源等级，再落实并实际使用Mouton描写／分析章节；八节点归类与跨语言准入暂不自动赋值。

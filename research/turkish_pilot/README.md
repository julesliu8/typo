# 土耳其语采集材料

阅读入口：[当前整理稿与状态](../../02_语言材料/土耳其语/README.md)。本目录保留31条初始例句及其来源原件；生成器现另加T32 `hoşuna gitmek` 的事件名物化主语候选。新稿写入 `02_语言材料/土耳其语/`，旧目录中的11月12日版本保留为历史快照。

## 文件索引

|文件|内容|
|---|---|
|[examples.json](examples.json)、[examples.csv](examples.csv)|32条逐例数据，含来源、形态切分、gloss、内容类型、实现和外层框架|
|[sources.json](sources.json)|BivalTyp、Routledge语法、教学网页、大学访谈及未读书目候选的出处和本地文件|
|[frame_groups.json](frame_groups.json)、[frame_content_audit.json](frame_content_audit.json)|暂定外层格组及其与ENTITY／EVENT标签的交叉；不是最终语义节点|
|[gap_audit.json](gap_audit.json)|beğenmek、âşık olmak事件侧缺口，以及T32候选的限制|
|[validation.json](validation.json)|记录数、来源引文匹配及逐词切分/gloss对齐检查|
|[bivaltyp_selected.json](bivaltyp_selected.json)|BivalTyp选择性页面摘录；不等同随机语料样本|
|[goksel_kerslake2005.pdf](goksel_kerslake2005.pdf)、[kornfilt1997.pdf](kornfilt1997.pdf)|两部Routledge参考语法；属于补充来源，不满足Mouton出版要求|
|`page_*.txt`|Kornfilt 1997相关页的抽取文本；引用按扫描原页与印刷页码核对|
|[reselection_20261117](reselection_20261117/)|Windows重选时取得的土耳其语书目/检索响应的本机副本|
|`*.html`、`*.txt`、`*_source.json`、`*_links.json`、`search*.json`|网页响应、抽取文本、来源状态、链接及检索原始记录|

## 运行生成器

在项目根目录运行：

```sh
research/.venv/bin/python research/turkish_pilot/build_pilot.py
```

生成器先核验BivalTyp和网页来源原句、检查切分与gloss词数一致，然后输出阅读稿、JSON/CSV、框架和缺口审计。它不赋值 `comparison_eligible` 或最终语义节点；T32保留候选身份。

## 来源边界

Göksel & Kerslake 2005 和 Kornfilt 1997 为Routledge语法。Kornfilt 2020 “DOM and DSM in Turkish”目前只有元数据和访问状态，Crossref的出版者字段为De Gruyter；Mouton品牌、正文内容及目标心理谓词覆盖均未确认。“Naked Partitive Phrases in Turkish”虽在标题检索结果中显示Mouton，仍只有标题/书目线索，不算已读或已使用章节。DOI平台和检索命中均不能代替实际核读。

土耳其语目前是优先复核候选，不是已经验收的正式比较样本。原始例句数量不等于当前NP范围完成度；公开页面中的教学例也不作为自然语料频率证据。

# 马来语补充采集：2026-11-19

本轮新增9条编号记录，主稿与 JSON／CSV 合计28条。优先补 HAPPY 名词框架与 LIKE 事件名词：MY20–24 是 Korpus DBP 已核正文句或句内片段；MY25–26 是 PRPM 报纸标题索引片段；MY27–28 是辞典补例。表格不把这些来源类型混为同一种证据。

## 本轮实际增益

|例号|已核形式|研究用途与限制|
|---|---|---|
|MY20|Aslan begitu gembira dengan kehadiran Encik Farid|HAPPY＋DENGAN＋到来／在场名词；事件／状态读法可重叠。|
|MY21|gembira atas kejayaan Hang Tuah menyelamatkan kuda tersebut|HAPPY＋ATAS＋成功事件／结果NP；来源全句的前段，后接赠礼事件。|
|MY22|Saya gembira dengan keadaan itu|HAPPY＋状态NP；不填普通实体或事件。|
|MY23|Prof Ungku Maimunah yang gembira dengan pelantikannya|关系从句内 HAPPY＋DENGAN＋任命事件NP；关系化E只关联先行词，不直接当显现E-Ø。|
|MY24|jika kamu tidak menyukai perbuatan orang yang memfitnah itu|LIKE／不赞成行为；直接事件NP，与日常偏好义的可比性仍待核。|
|MY25|Gembira dengan sijil khidmat cemerlang|证书实体候选；仅标题索引，E未表达，正文未得。|
|MY26|“Saya seronok keputusan Samad”|高兴／愉快＋决定／内容／结果NP候选；标题表面无Y介词，完整句省略待核，不填主矩阵。|
|MY27|saya lebih menyenangi teater|裸NP可确认；戏剧艺术／活动／场所内容未定。|
|MY28|rakyat berasa puas dengan apa yang dilaksanakan oleh kerajaan|满意义＋free relative；指称类型未定，尚非本项目已确证的事件名物化。|

## Korpus DBP 复核路径

公共检索入口为 [Search2.aspx](https://sbmb.dbp.gov.my/korpusdbp/Search2.aspx)。网站允许单个词的检索，结果列作者、题名、类别、年份；点击命中词可在“Keseluruhan Ayat”模式查看完整句。弹窗格式为 `Popups/KataView2.aspx?loc=docid-hitnum-F`。它依赖已建立的会话，未确认稳定永久链接或导出功能。

本轮分别用 `gembira`、`menyukai` 检索；具体定位码及元数据在逐例记录。门户结果次序会改变，每次显示的100条是界面范围，不视为所有命中数或可统计总频次。部分新会话带 `AspxAutoDetectCookieSupport=1` 时循环重定向；从不带参数的 Search2.aspx 开始并维持cookies后可检索。11月18日的访问失败结论因此已更正。

只保存核对目标例句所需的短句弹窗和元数据；DBP版权声明不作为开放许可。六个弹窗快照中五个进入本轮编号记录；另一个 `57300-0-F`（`SAYA bersyukur dan gembira atas kesepakatan...`）有并列谓词与事件／状态歧义，暂存作线索，不追加计数。各短句与网页哈希见[补充快照清单](supplement_snapshot_manifest_20261119.json)。

## 其他已查线索

- PRPM `gembira/seronok` 的 `d=274052` 实际返回 `MainContent_panelsubdomain` 下的报纸索引表；词条面板本身不包含它。已更正“报纸类别不可查”的旧判断，但没有据索引推称全文已经取得。
- `sangat disayangkan kejadian itu berlaku` 属遗憾义，且为被动／从句形式，不补 LOVE事件。
- `cinta kepada keamanan` 指抽象和平状态；`bercinta untuk pergi ke bank` 在词典是勉强／不情愿义；`gemar berenang` 是VP，均不能直接补 LOVE事件NP。
- 马来语维基百科搜索曾找到 `menyukai aktiviti berbasikal`、`gembira dengan turunnya.../kejayaan...` 及 `seronok dengan pembacaan...`。已找到更可追溯的 DBP 正文例，因此这些百科线索本轮不计入正式记录；不能以来源语言标签证明其为马来西亚母语语料。

## 后续追补：2026-11-21

随后新增MY29–39共11条Korpus DBP完整句例：`menggemari`＋比赛NP、`gemar akan`＋十四行诗形式、`gemar dengan`＋赌博活动／鸦片并列、`mencintai`＋羽毛球活动、`mengasihi akan`＋人物、`mengingini/menginginkan`＋战争／领导变化／工作室／孩子，以及`gembira`裸prestasi状态和`senang dengan`人物对象候选。逐例原文、gloss、译文和来源限度见[主文](../../02_语言材料/马来语/马来语心理谓词_实体事件构式_例句与标注.md)；格位检索范围、条数和未命中说明见[逐格审查摘要](gap_audit_20261119/matrix_audit.json)。

LOVE 活动对象已有完整句例，但与人际爱情义的关系仍须由统一语义标准判定；WANT 裸实体及事件 NP 已补。HAPPY 普通实体在400条词形 KWIC 审查中仍未得到可无保留分类的例子，`senang dengan Jef` 留为重叠候选。限量 DBP 书面语批次不能证明实际罕见度；尚未取得 Chung 2022、Goddard 2001 目标正文及 Mouton 使用要求。

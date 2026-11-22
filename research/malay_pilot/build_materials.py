"""Rebuild the reviewed Malay data and Japanese-style reading document.

The curated specifications below are the source for the generated JSON, CSV,
and Markdown. Initial eight-record data remain in history/. PRPM captures are
local reading evidence, not openly licensed corpus data.
"""

import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DOC = ROOT / "02_语言材料/马来语/马来语心理谓词_实体事件构式_例句与标注.md"
KD = "Kamus Dewan Edisi Keempat"
KP = "Kamus Pelajar Edisi Kedua"
RECORDS = []


def add(n, entry, dictionary, sense, original, restored, pairs, translation,
        e, y, content, realization, marking, semantic, note,
        restoration="将原例的 ~ 恢复为本条词目；其余词序保留。",
        headword=None, source_text=None, full_context=None, record_id=None,
        source_id="dbp_prpm", url=None, source_type="dictionary illustration",
        access_date="2026-11-18", source_local_html=None):
    tokens = [dict(zip(("form", "gloss"), item.split("|"))) for item in pairs.split()]
    r = {
        "id": record_id or f"MY-PRPM-{n:02d}", "display_id": f"MY{n:02d}",
        "source_id": source_id, "entry": entry,
        "dictionary": dictionary, "sense": sense,
        "url": url or f"https://prpm.dbp.gov.my/Cari1?keyword={entry}",
        "source_type": source_type,
        "access_date": access_date, "source_excerpt": original,
        "malay": restored, "segmented": " ".join(t["form"] for t in tokens),
        "gloss": " ".join(t["gloss"] for t in tokens), "tokens": tokens,
        "translation_zh_project": translation, "experiencer": e, "target": y,
        "content_type": content, "realization": realization,
        "flagging": marking, "semantic_assessment": semantic,
        "analysis_note": note, "restoration_note": restoration,
        "comparison_eligible": None, "semantic_node_final": None,
        "source_local_html": source_local_html or f"source_pages/prpm_{entry}.html",
        "source_local_text": source_text or f"source_text/prpm_{entry}.txt",
    }
    if headword:
        r["restored_headword"] = headword
    if full_context:
        r["source_full_context"] = full_context
    RECORDS.append(r)
    return r


add(1, "suka", KD, "词目义4：gemar akan",
    "orang di sini tidak ~ memakan daging",
    "orang di sini tidak suka memakan daging",
    "orang|person di|LOC sini|here tidak|NEG suka|like memakan|eat daging|meat",
    "这里的人不喜欢吃肉。", "orang di sini；显现，无显性标记",
    "memakan daging；动词补语；daging 是吃的对象", "EVENT", "VP", "E-Ø；Y-VP",
    "LIKE–事件；语义可判，形式不在当前 NP 比较内。",
    "memakan 是动词形式，不能因为译成‘吃肉这件事’就把原句改记事件 NP。该例保留作形式边界；meN- 不在本稿一概标作 TR。")

add(2, "suka", KD, "词目义7：menaruh kasih / cinta / sayang",
    "dia tidak ~ pd budak-budak", "dia tidak suka pada budak-budak",
    "dia|3SG tidak|NEG suka|like pada|PADA budak-budak|child-REDUP",
    "他／她不喜欢孩子。", "dia；显现，无显性标记", "budak-budak；人物实体",
    "ENTITY", "NP", "E-Ø；Y-PADA",
    "人物情感可确认；LIKE／LOVE 覆盖重叠，具体节点暂定 B。",
    "本例的词典义项明说亲爱／关心。它可与普通偏好重叠，不由词典分义推出两个概念互斥，也不机械给 LIKE、LOVE 各填一个独立正例。",
    "~ 恢复为 suka；pd 展开为 pada；词序不改。")

add(3, "sayang", KD, "词目义1：mengasihi, mencintai",
    "~ benar Zalina kpd suaminya", "sayang benar Zalina kepada suaminya",
    "sayang|love benar|very Zalina|Zalina kepada|KEPADA suami-nya|husband-3SG.POSS",
    "Zalina 很爱她的丈夫。", "Zalina；显现，无显性标记，位于谓词之后",
    "suaminya；人物实体", "ENTITY", "NP", "E-Ø；Y-KEPADA",
    "LOVE–实体，A；人物亲爱，具体情境由辞典给定。",
    "保留来源的谓词前置及程度词 benar。旧稿曾删去 benar 并将 Zalina 移到句首，已更正；中文正常语序不等于调整马来语证据。",
    "~ 恢复为 sayang；kpd 展开为 kepada；保留 sayang benar Zalina 的原词序。")

add(4, "cinta", KD, "词目义2：两人间的恋爱情感",
    "barangkali kau masih ~ pd tunanganmu", "barangkali kau masih cinta pada tunanganmu",
    "barangkali|perhaps kau|2SG masih|still cinta|love pada|PADA tunangan-mu|fiance-2SG.POSS",
    "也许你仍然爱着你的未婚夫／妻。", "kau；显现，无显性标记",
    "tunanganmu；人物实体", "ENTITY", "NP", "E-Ø；Y-PADA", "LOVE–实体，A。",
    "此处支持恋爱义 cinta 的人物对象。cinta 词条另有渴望、古语忧愁等义，不能据一个人物例把所有同形用法归入 LOVE。",
    "~ 恢复为 cinta；pd 展开为 pada；-mu 为第二人称领有者。")

r = add(5, "ingin", KD, "词目基本义，未编号",
    "~ akan sate", "ingin akan sate", "ingin|want akan|AKAN sate|satay",
    "想要沙爹。", "未表达；不是显现的零标记 E", "sate；食品实体",
    "ENTITY", "NP", "E 未表达；Y-AKAN", "WANT–实体片段，A；完整 E/Y 框架不足。",
    "原文只是短语，不补造主语。沙爹按普通食品实体编码，不凭‘想吃’的中文习惯将其改成吃的事件。",
    "~ 恢复为 ingin；保留来源片段，没有添加体验者或动词 makan。")
r["source_type"] = "dictionary illustration fragment"

r = add(6, "ingin", KD, "派生条 mengingini, menginginkan，义1",
    "semua manusia ~ kesenangan hidup",
    "semua manusia mengingini/menginginkan kesenangan hidup",
    "semua|all manusia|person mengingini/menginginkan|desire kesenangan|comfort hidup|life",
    "所有人都渴望生活安适。", "semua manusia；显现，无显性标记",
    "kesenangan hidup；安适的生活状态，抽象名词短语",
    "STATE_CANDIDATE", "NP", "E-Ø；Y-NP-Ø",
    "WANT–状态候选，B；不是普通具体实体，也不是已验明的生产性事件名物化。",
    "Dewan 同列 mengingini、menginginkan 两个派生词，共用一个 ~ 引例。斜线表示本稿保留两种词目恢复选项，不是来源调查出的两句同义最小对照，也不证明两词形自由互换。旧稿仅恢复 mengingini，现保留来源的不确定性。",
    "~ 所属派生条同时列 mengingini、menginginkan，故列两种恢复选项；不能只选其一当唯一原句。")
r["restored_options"] = ["semua manusia mengingini kesenangan hidup", "semua manusia menginginkan kesenangan hidup"]

add(7, "ingin", KD, "词目基本义，未编号",
    "saya ~ bertemu dengannya apabila ia datang nanti",
    "saya ingin bertemu dengannya apabila ia datang nanti",
    "saya|1SG ingin|want bertemu|meet dengan-nya|DENGAN-3SG apabila|when ia|3SG datang|come nanti|later",
    "我想在他／她之后到来时与他／她见面。", "saya；显现，无显性标记",
    "bertemu dengannya；动词补语", "EVENT", "VP", "E-Ø；Y-VP",
    "WANT–事件；语义可判，形式不在当前 NP 比较内。",
    "dengan-nya 属于内层 bertemu ‘见面’的参与者关系，不是外层 ingin 的 Y 标记。来源为 Dewan 第四版，旧稿误标 Pelajar 第二版，现已更正。")

add(8, "gembira", KP, "词目基本义，未编号",
    "Dia sungguh ~ kerana anaknya akan pulang tidak lama lagi.",
    "Dia sungguh gembira kerana anaknya akan pulang tidak lama lagi.",
    "Dia|3SG sungguh|very gembira|happy kerana|because anak-nya|child-3SG.POSS akan|PROSP pulang|return tidak|not lama|long lagi|still",
    "孩子很快就要回来了，他／她非常高兴。", "Dia；显现，无显性标记",
    "kerana anaknya akan pulang tidak lama lagi；原因从句",
    "EVENT", "REASON_CLAUSE", "E-Ø；kerana 原因从句；没有外层 Y-NP",
    "HAPPY 的高兴读法，A；不据原因从句填 HAPPY–事件 NP。",
    "anak-nya 是回家事件的参与者，不是 gembira 的体验者。此例也不能用来证明 HAPPY–实体。akan 在这里是前瞻成分，与 MY05 的介词形式 akan 分开。")

add(9, "menyukai", KP, "义1：suka akan; menggemari; meminati",
    "Kanak-kanak sangat ~ filem kartun.", "Kanak-kanak sangat menyukai filem kartun.",
    "Kanak-kanak|child-REDUP sangat|very menyukai|like filem|film kartun|cartoon",
    "孩子们很喜欢动画片。", "Kanak-kanak；显现，无显性标记",
    "filem kartun；作品类别实体", "ENTITY", "NP", "E-Ø；Y-NP-Ø", "LIKE–实体，A。",
    "动画片按作品对象编码，不追溯为观看动画的事件。menyukai 为独立记录的派生词形，不能据此把裸 suka 的所有对象都改记无介词。")

add(10, "menyukai", KD, "义2：gemar akan (makanan), menggemari",
    "Minah tidak ~ kuih yg berbau minyak sapi atau mentega",
    "Minah tidak menyukai kuih yang berbau minyak sapi atau mentega",
    "Minah|Minah tidak|NEG menyukai|like kuih|cake yang|REL berbau|smell.of minyak|oil sapi|cow atau|or mentega|butter",
    "Minah 不喜欢带酥油或黄油气味的糕点。", "Minah；显现，无显性标记",
    "kuih yang berbau minyak sapi atau mentega；糕点实体及其关系从句修饰",
    "ENTITY", "NP", "E-Ø；Y-NP-Ø", "LIKE–实体，A。",
    "Y 是整个糕点 NP；yang 后面描述糕点的气味，不使外层 Y 变成事件。minyak sapi 是酥油的词组，gloss 按其组成词分列。",
    "~ 恢复为 menyukai；yg 展开为 yang；其余词序保留。")

add(11, "hendak", KP, "词目义1：想拥有／获得某物",
    "Budak itu ~ akan baju baru.", "Budak itu hendak akan baju baru.",
    "Budak|child itu|DEM hendak|want akan|AKAN baju|shirt baru|new",
    "那个孩子想要一件新衣服。", "Budak itu；显现，无显性标记",
    "baju baru；衣物实体", "ENTITY", "NP", "E-Ø；Y-AKAN", "WANT–实体，A。",
    "完整展示显现 E 与 akan 引出的实体 Y，可补充 MY05 的体验者缺失。它仍是辞典例，尚无语体与使用频率结论；不从该形式排除裸 NP 等其他实现。")

add(12, "ingin", KP, "词目基本义，未编号",
    "Kakak saya yg sedang hamil sangat ~ akan kedondong.",
    "Kakak saya yang sedang hamil sangat ingin akan kedondong.",
    "Kakak|elder.sister saya|1SG yang|REL sedang|PROG hamil|pregnant sangat|very ingin|want akan|AKAN kedondong|ambarella",
    "我那位正在怀孕的姐姐很想要 kedondong（一种热带水果）。",
    "Kakak saya yang sedang hamil；显现，无显性标记", "kedondong；水果实体",
    "ENTITY", "NP", "E-Ø；Y-AKAN", "WANT–实体，A；具体语境为渴望食品。",
    "怀孕是 E 的修饰信息，不是所欲事件。这个完整句支持 ingin＋实体 akan，和 MY05 同词项，但不证明想要与渴求等细分用法处处相同。",
    "~ 恢复为 ingin；yg 展开为 yang。")

add(13, "puas", KP, "派生条 berpuas：berasa puas",
    "Mereka tidak ~ hati dgn cara pelantikan itu.",
    "Mereka tidak berpuas hati dengan cara pelantikan itu.",
    "Mereka|3PL tidak|NEG berpuas|be.satisfied hati|heart dengan|DENGAN cara|way pelantikan|appointment itu|DEM",
    "他们对那种任命方式不满意。", "Mereka；显现，无显性标记",
    "cara pelantikan itu；任命方式 NP，包含事件名词 pelantikan",
    "EVENT_RELATED_MANNER", "NP", "E-Ø；Y-DENGAN",
    "SATISFACTION–事件相关方式 NP；相邻意义，是否并入 HAPPY 待判。",
    "hati 是 berpuas hati 表达内部成分，不是另一个体验者。Y 的中心语是 cara ‘方式’，不能省去它写成直接以任命事件为对象，也不能把满意无条件等同高兴。",
    "~ 恢复为本段派生词 berpuas，保留后续 hati；dgn 展开为 dengan。", headword="berpuas")

add(14, "mencintai", KP, "词目基本义：menaruh kasih sayang pd; mengasihi",
    "Dia sangat ~ isterinya.", "Dia sangat mencintai isterinya.",
    "Dia|3SG sangat|very mencintai|love isteri-nya|wife-3SG.POSS",
    "他／她很爱自己的妻子。", "Dia；显现，无显性标记", "isterinya；人物实体",
    "ENTITY", "NP", "E-Ø；Y-NP-Ø", "LOVE–实体，A。",
    "同裸 cinta 的 pada 例 MY04 保留词形区别。派生词 mencintai 的裸 NP 不构成 cinta+pada 可以自由删介词的证据。")

add(15, "menyayangi", KP, "词目义1：berasa sayang akan; mengasihi; mencintai",
    "Dia sangat ~ anak dan isterinya.", "Dia sangat menyayangi anak dan isterinya.",
    "Dia|3SG sangat|very menyayangi|love anak|child dan|and isteri-nya|wife-3SG.POSS",
    "他／她很爱自己的孩子和妻子。", "Dia；显现，无显性标记",
    "anak dan isterinya；并列人物 NP", "ENTITY", "NP", "E-Ø；Y-NP-Ø", "LOVE–实体，A。",
    "与 MY03 的 sayang kepada 分别记录；这是派生词形、不同句子的对照，不是同一词形的自由换格。相同 menyayangi 在 MY19 另有后悔义，不合并。")

add(16, "menggemari", KP, "词目基本义：berasa suka benar akan; menyukai",
    "Mereka ~ syair Siti Zubaidah.", "Mereka menggemari syair Siti Zubaidah.",
    "Mereka|3PL menggemari|be.fond.of syair|poem Siti|PN Zubaidah|PN",
    "他们喜爱《Siti Zubaidah》叙事诗。", "Mereka；显现，无显性标记",
    "syair Siti Zubaidah；诗歌作品实体", "ENTITY", "NP", "E-Ø；Y-NP-Ø",
    "LIKE／较强偏好–实体，A；不自动归为人际 LOVE。",
    "词典释义含 suka benar ‘很喜欢’，强度信息保留。作品实体不改写成读诗／诵诗活动；强烈偏好能否扩展 LOVE，须全语言统一定义。")

add(17, "menyenangi", KP, "词目基本义：berasa senang atau berasa suka akan; menyukai",
    "Para pelancong ~ suasana di situ.", "Para pelancong menyenangi suasana di situ.",
    "Para|PL pelancong|tourist menyenangi|like suasana|atmosphere di|LOC situ|there",
    "游客们喜欢那里的氛围。", "Para pelancong；显现，无显性标记",
    "suasana di situ；氛围／环境的抽象 NP，实体与状态内容暂不强判",
    "UNRESOLVED_ENTITY_STATE", "NP", "E-Ø；Y-NP-Ø",
    "LIKE／ENJOY／感到舒适的邻近表达，B。",
    "来源将该形式释为感到 senang 或喜欢。仅此一句无法证明它与 suka 的偏好义完全同义；suasana 的名词形式可确认，内容分类和心理读法须分别判断。di situ 是 NP 内处所修饰，不是外层 Y 介词。")

r = add(18, "suka", "Peribahasa dan Ungkapan Inggeris - Melayu", "条目622：Union is strength",
    "Kami suka makan ayam, tetapi kami tidak suka tindakan pembekal ayam menaikkan lagi harga bahan makanan.",
    "kami tidak suka tindakan pembekal ayam menaikkan lagi harga bahan makanan",
    "kami|1PL.EXCL tidak|NEG suka|like tindakan|action pembekal|supplier ayam|chicken menaikkan|raise lagi|again harga|price bahan|material makanan|food",
    "我们不喜欢鸡肉供应商再次提高食品价格的举措。", "kami；显现，无显性标记",
    "tindakan pembekal ayam menaikkan lagi harga bahan makanan；举措／行为的词汇事件 NP",
    "EVENT", "NP", "E-Ø；Y-NP-Ø",
    "LIKE–事件候选：对一次举措不赞成／不中意；是否同于持续偏好，B。",
    "外层 Y 由词汇事件名词 tindakan 引领；这不是将整句通过专门标记名物化的例子。内部 pembekal ayam、menaikkan 和价格对象都属于举措内容，不是独立的外层心理论元。menaikkan 的使动意义在嵌入事件内部，目标 suka 本身没有心理使役形式；也不能由此推出 akan/pada/裸 NP 自由交替。",
    "来源中没有 ~。只分析第二个并列分句，句首 kami 依原并列句内小写；未添加主语。",
    source_text="source_text/prpm_suka_peribahasa.txt",
    full_context="Kami suka makan ayam, tetapi kami tidak suka tindakan pembekal ayam menaikkan lagi harga bahan makanan.")
r["source_type"] = "published bilingual reference illustration; clause excerpt"
r["is_fragment"] = True

add(19, "menyayangi", KP, "词目义2：berasa kesal terhadap sesuatu; menyesali",
    "Apa gunanya ~ perkara yg telah berlaku?", "Apa gunanya menyayangi perkara yang telah berlaku?",
    "Apa|what guna-nya|use-3SG.POSS menyayangi|regret perkara|matter yang|REL telah|PFV berlaku|happen",
    "后悔已经发生的事情有什么用？", "后悔者未明说；gunanya 的 -nya 不是 E",
    "perkara yang telah berlaku；已经发生之事的事件相关 NP",
    "EVENT_RELATED", "NP", "E 未表达；Y-NP-Ø；嵌于‘有什么用’问句",
    "REGRET，明确不属于本题 LIKE／LOVE／WANT／HAPPY 核心意义。",
    "这是与 MY15 同形异义的反例提示：看见 menyayangi＋事件相关 NP，不能据词根 sayang 的爱义填 LOVE–事件。保留为语义边界材料。",
    "~ 恢复为 menyayangi；yg 展开为 yang。")

add(20, "gembira", "Korpus DBP", "Umum；Ghazali Ngah Azia, Kenangan Pahit Manis, 2021；loc 119446-2-F",
    "Aslan begitu gembira dengan kehadiran Encik Farid.",
    "Aslan begitu gembira dengan kehadiran Encik Farid.",
    "Aslan|Aslan begitu|so gembira|happy dengan|DENGAN kehadiran|arrival Encik|Mr Farid|Farid",
    "Aslan 因 Encik Farid 的到来／出现而高兴。", "Aslan；显现，无显性标记",
    "kehadiran Encik Farid；ke-…-an 形式的到来／在场名词短语",
    "EVENT_STATE", "NP", "E-Ø；Y-DENGAN",
    "HAPPY–事件／状态候选，B；kehadiran 可指到来，也可指在场状态。",
    "这是 Korpus DBP 的完整句例，不是辞典例。kehadiran 是事件名词，但‘到来’与‘在场’读法有重叠；本句证实 gembira＋dengan＋名词短语，不单独决定内容应归事件还是状态。",
    "来源句照录；按 portal 的完整句选项读取。",
    source_text="source_text/korpus_119446_2_F.txt",
    source_id="dbp_korpus", record_id="MY-KORPUS-01",
    url="https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc=119446-2-F",
    source_type="public concordance full-sentence excerpt", access_date="2026-11-19",
    source_local_html="source_pages/korpus_119446_2_F.html")
RECORDS[-1].update({"query": "gembira", "locator": "119446-2-F",
                    "source_author": "Ghazali Ngah Azia", "source_work": "Kenangan Pahit Manis",
                    "source_category": "Umum", "source_year": 2021})

add(21, "gembira", "Korpus DBP", "Sejarah；Malim Ghozali PK, Luka Nering, 2014；loc 119199-4-F",
    "Tuanku sultan sangat gembira atas kejayaan Hang Tuah menyelamatkan kuda tersebut",
    "Tuanku sultan sangat gembira atas kejayaan Hang Tuah menyelamatkan kuda tersebut",
    "Tuanku|HON sultan|sultan sangat|very gembira|happy atas|ATAS kejayaan|success Hang|PN Tuah|PN menyelamatkan|save kuda|horse tersebut|DEM",
    "Tuanku Sultan 因 Hang Tuah 成功救下那匹马而非常高兴。", "Tuanku sultan；显现，无显性标记",
    "kejayaan Hang Tuah menyelamatkan kuda tersebut；以 kejayaan ‘成功’为中心的事件名词短语",
    "EVENT_RESULT", "NP", "E-Ø；Y-ATAS",
    "HAPPY–事件／结果名词短语，B；事件名词 kejayaan 后接其内容说明。",
    "分析对象是完整句的首个主句片段；原句随后还有 lalu menghadiahkan...。Y 的中心语 kejayaan 表明名词短语实现，后续成分说明成功事件。",
    "仅截取至 tersebut；原句后续分句保存在完整上下文。",
    source_text="source_text/korpus_119199_4_F.txt",
    full_context="Tuanku sultan sangat gembira atas kejayaan Hang Tuah menyelamatkan kuda tersebut, lalu menghadiahkan persalinan diraja kepada Hang Tuah.",
    source_id="dbp_korpus", record_id="MY-KORPUS-02",
    url="https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc=119199-4-F",
    source_type="public concordance sentence excerpt", access_date="2026-11-19",
    source_local_html="source_pages/korpus_119199_4_F.html")
RECORDS[-1].update({"query": "gembira", "locator": "119199-4-F",
                    "source_author": "Malim Ghozali PK", "source_work": "Luka Nering",
                    "source_category": "Sejarah", "source_year": 2014})

add(22, "gembira", "Korpus DBP", "Wanita；Zinitulniza Abdul Kadir, Koleksi Laponia dihasilkan dengan buatan tangan, 1994；loc 59344-0-F",
    "Saya gembira dengan keadaan itu",
    "Saya gembira dengan keadaan itu",
    "Saya|1SG gembira|happy dengan|DENGAN keadaan|condition itu|DEM",
    "我对那种状况感到高兴。", "Saya；显现，无显性标记",
    "keadaan itu；状况／状态名词短语",
    "STATE", "NP", "E-Ø；Y-DENGAN",
    "HAPPY–状态名词短语，B；不改记为普通实体或事件名物化。",
    "完整句后接 kerana 原因从句；本例只编码 gembira 的 dengan＋keadaan itu。状态名词单列，不挪入实体／事件节点。",
    "保留原句首字母大写；只分析主句，完整上下文保存在来源快照。",
    source_text="source_text/korpus_59344_0_F.txt",
    full_context="\"Saya gembira dengan keadaan itu kerana ia bermakna bahawa sebahagian daripada matlamat kami berjaya dicapai.",
    source_id="dbp_korpus", record_id="MY-KORPUS-03",
    url="https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc=59344-0-F",
    source_type="public concordance sentence excerpt", access_date="2026-11-19",
    source_local_html="source_pages/korpus_59344_0_F.html")
RECORDS[-1].update({"query": "gembira", "locator": "59344-0-F",
                    "source_author": "Zinitulniza Abdul Kadir",
                    "source_work": "Koleksi Laponia dihasilkan dengan buatan tangan",
                    "source_category": "Wanita", "source_year": 1994})

add(23, "gembira", "Korpus DBP", "Sastera dan Budaya；Hassan Omar, Pengajian Melayu perlu dipusatkan di Malaysia, 2004；loc 88856-0-F",
    "Prof Ungku Maimunah yang gembira dengan pelantikannya",
    "Prof Ungku Maimunah yang gembira dengan pelantikannya",
    "Prof|Prof Ungku|Ungku Maimunah|Maimunah yang|REL gembira|happy dengan|DENGAN pelantikan-nya|appointment-3SG.POSS",
    "对其受任一事感到高兴的 Ungku Maimunah 教授……", "关系从句内E由先行词 Prof Ungku Maimunah 关联；不作为独立显现E",
    "pelantikannya；带第三人称领属的任命事件名词短语",
    "EVENT", "NP", "E-REL（由先行词关联）；Y-DENGAN",
    "HAPPY–事件名词短语，A；本例位于名词修饰关系从句内部。",
    "先行词 Prof Ungku Maimunah 指定体验者，目标 gembira 在关系从句内。可确认 HAPPY 与 dengan＋pelantikan-nya 的事件关联，但先行词的表形不能直接充作该从句内独立显现 E 的格证据；本例在矩阵中只作 Y 侧旁证。",
    "截取目标关系从句片段；完整句见来源上下文。",
    source_text="source_text/korpus_88856_0_F.txt",
    full_context="Sementara itu, Prof Ungku Maimunah yang gembira dengan pelantikannya berjanji akan berusaha meningkatkan pengetahuan dan pemahaman masyarakat New Zealand mengenai tamadun Melayu.",
    source_id="dbp_korpus", record_id="MY-KORPUS-04",
    url="https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc=88856-0-F",
    source_type="public concordance sentence excerpt", access_date="2026-11-19",
    source_local_html="source_pages/korpus_88856_0_F.html")
RECORDS[-1].update({"query": "gembira", "locator": "88856-0-F",
                    "source_author": "Hassan Omar", "source_work": "Pengajian Melayu perlu dipusatkan di Malaysia",
                    "source_category": "Sastera dan Budaya", "source_year": 2004})

add(24, "menyukai", "Korpus DBP", "Agama；Mohd Shukri Hanapi, Panduan menghadapi berita fitnah, 2002；loc 1225-0-F",
    "Keenam, jika kamu tidak menyukai perbuatan orang yang memfitnah itu",
    "Keenam, jika kamu tidak menyukai perbuatan orang yang memfitnah itu",
    "Keenam|sixth jika|if kamu|2SG tidak|NEG menyukai|like perbuatan|act orang|person yang|REL memfitnah|slander itu|DEM",
    "第六，如果你不喜欢诽谤者的这种行为……", "kamu；显现，无显性标记",
    "perbuatan orang yang memfitnah itu；以 perbuatan ‘行为’为中心的事件名词短语",
    "EVENT", "NP", "E-Ø；Y-NP-Ø",
    "LIKE–事件候选，B；具体语境是负面评价／不赞成该行为。",
    "这是完整句的条件分句前半：后文劝告不要传播诽谤。直接宾语 perbuatan 是词汇事件名词；其反感／不赞成读法可能不同于 MY09–10 的日常偏好，不拼作无条件同义对照。",
    "截取至 itu；原句后续劝告保存在完整上下文。",
    source_text="source_text/korpus_1225_0_F.txt",
    full_context="Keenam, jika kamu tidak menyukai perbuatan orang yang memfitnah itu, maka jangan mengikuti cakapnya, iaitu jangan memberitahu sesiapapun segala fitnah yang disebarkan itu.",
    source_id="dbp_korpus", record_id="MY-KORPUS-05",
    url="https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc=1225-0-F",
    source_type="public concordance sentence excerpt", access_date="2026-11-19",
    source_local_html="source_pages/korpus_1225_0_F.html")
RECORDS[-1].update({"query": "menyukai", "locator": "1225-0-F",
                    "source_author": "Mohd Shukri Hanapi", "source_work": "Panduan menghadapi berita fitnah",
                    "source_category": "Agama", "source_year": 2002})

add(25, "gembira", "DBP PRPM Artikel Akhbar index", "Watan, 04.01.1995；作者未列；仅有标题元数据",
    "Gembira dengan sijil khidmat cemerlang",
    "Gembira dengan sijil khidmat cemerlang",
    "Gembira|happy dengan|DENGAN sijil|certificate khidmat|service cemerlang|excellent",
    "因优秀服务证书而高兴（标题片段；完整语境未取得）。", "标题中未表达",
    "sijil khidmat cemerlang；证书／表彰实体候选",
    "ENTITY_CANDIDATE", "HEADLINE_FRAGMENT", "E 未表达；Y-DENGAN",
    "HAPPY–实体候选，B；只有报纸标题索引，不能据此补完整句的体验者。",
    "PRPM 报纸索引列出标题、报纸及日期，但未提供正文。只作为来源明确的标题片段线索，不纳入主矩阵的完整句正例。",
    "按索引标题原样记录，无恢复或补写。",
    source_text="source_text/prpm_article_index_gembira.txt",
    source_id="dbp_prpm_index", record_id="MY-PRPM-INDEX-01",
    url="https://prpm.dbp.gov.my/Cari1?keyword=gembira&d=274052",
    source_type="newspaper article-index headline fragment", access_date="2026-11-19",
    source_local_html="source_pages/prpm_article_index_gembira.html")

add(26, "seronok", "DBP PRPM Artikel Akhbar index", "Watan, 16.08.1990；标题引语归属 Prof Datuk Ismail Hussein，索引作者未列；仅有标题元数据",
    '"Saya seronok keputusan Samad"',
    '"Saya seronok keputusan Samad"',
    "Saya|1SG seronok|pleased keputusan|decision Samad|Samad",
    "“我对 Samad 的决定／结果感到高兴／觉得愉快。”（标题引语；具体语境未取得。）",
    "Saya；标题引语中显现，无显性标记",
    "keputusan Samad；决定／决定内容／结果，指称类型未定",
    "UNRESOLVED_EVENT_RESULT", "HEADLINE_FRAGMENT", "标题引语内 E显现；表面未见Y介词；完整句是否有省略待核",
    "ENJOY／高兴＋名词目标候选，B；只有报纸标题索引，读法、内容类型及正文句法均待核。",
    "PRPM 报纸索引中的标题引语。记录词形 seronok 及其后名词目标的表面相邻关系，不据标题省略推定一般裸NP配价。keputusan 可指决定过程、决定内容或结果；也不凭本片段断言 seronok 等于 gembira 或一般 LIKE。",
    "保留索引标题引语；标题署名 Prof Datuk Ismail Hussein 不并入引语句。",
    source_text="source_text/prpm_article_index_seronok.txt",
    source_id="dbp_prpm_index", record_id="MY-PRPM-INDEX-02",
    url="https://prpm.dbp.gov.my/Cari1?keyword=seronok&d=274052",
    source_type="newspaper article-index headline fragment", access_date="2026-11-19",
    source_local_html="source_pages/prpm_article_index_seronok.html",
    full_context='"Saya seronok keputusan Samad" - Prof Datuk Ismail Hussein')

add(27, "senang", KD, "派生词 menyenangi：义项‘berasa senang/gembira akan; suka akan’",
    "saya lebih ~ teater", "saya lebih menyenangi teater",
    "saya|1SG lebih|more menyenangi|like teater|theatre",
    "我更喜欢戏剧／剧院。", "saya；显现，无显性标记",
    "teater；戏剧艺术、演出活动或剧院，内容类型未定",
    "UNRESOLVED_ENTITY_ACTIVITY", "NP", "E-Ø；Y-NP-Ø",
    "menyenangi＋NP，A；teater 的实体／活动读法未定，不据此填 ENTITY 或 EVENT。",
    "此句来自 KD4 的 senang 词条派生项 menyenangi；与 MY17 的suasana 都是同一派生词后接裸名词短语，但名词内容不同。不能把 teater 自动解释成看戏活动。",
    "~ 恢复为词条派生项 menyenangi；保留原词序。",
    source_text="source_text/prpm_senang.txt", headword="menyenangi",
    record_id="MY-PRPM-20", access_date="2026-11-19",
    source_local_html="source_pages/prpm_senang.html")

add(28, "puas", KD, "义项2：berasa senang kerana sudah terpenuh hasrat hati；辞典引例",
    "rakyat berasa ~ dgn apa yg dilaksanakan oleh kerajaan",
    "rakyat berasa puas dengan apa yang dilaksanakan oleh kerajaan",
    "rakyat|people berasa|feel puas|satisfied dengan|DENGAN apa|what yang|REL dilaksanakan|implement.PASS oleh|by kerajaan|government",
    "人民对政府所实施的内容感到满意。", "rakyat；显现，无显性标记",
    "dengan apa yang dilaksanakan oleh kerajaan；apa 引导的 free relative，可指措施、政策或所实施内容，指称类型未定",
    "UNRESOLVED_CONTENT", "FREE_RELATIVE", "E-Ø；Y-DENGAN＋free relative",
    "SATISFACTION 邻近意义＋free relative，指称类型待定；不是已验收的 HAPPY–事件名词短语正例。",
    "apa yang dilaksanakan oleh kerajaan 是 free relative，可能具有名词性分布；本项目尚未把它确认为词汇事件名词或生产性事件名物化。措施／政策／所实施内容的指称与事件解读分别待核。嵌入内容的被动不改变目标 puas 自身的非使役形式。",
    "~ 恢复为 puas；dgn 展开为 dengan，yg 展开为 yang。",
    source_text="source_text/prpm_puas.txt", record_id="MY-PRPM-21",
    access_date="2026-11-19")


def add_korpus_gap(n, entry, query, locator, author, work, category, year,
                   sentence, pairs, translation, experiencer, target,
                   content_type, flagging, semantic, note, evidence_text,
                   evidence_html=None, response_sha256=None):
    tokens = [dict(zip(("form", "gloss"), item.split("|"))) for item in pairs.split()]
    text_path = f"gap_audit_20261119/{evidence_text}"
    r = {
        "id": f"MY-KORPUS-{n - 23:02d}", "display_id": f"MY{n:02d}",
        "source_id": "dbp_korpus", "entry": entry, "query": query,
        "locator": locator, "dictionary": "Korpus DBP",
        "sense": f"{author + '. ' if author else ''}{work}. {category}, {year}",
        "source_author": author, "source_work": work,
        "source_category": category, "source_year": year,
        "url": f"https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc={locator}",
        "source_type": "published written corpus; complete sentence",
        "access_date": "2026-11-19", "source_excerpt": sentence,
        "source_full_context": sentence, "malay": sentence,
        "segmented": " ".join(t["form"] for t in tokens),
        "gloss": " ".join(t["gloss"] for t in tokens), "tokens": tokens,
        "translation_zh_project": translation, "experiencer": experiencer,
        "target": target, "content_type": content_type,
        "realization": "NP", "flagging": flagging,
        "semantic_assessment": semantic, "analysis_note": note,
        "restoration_note": "完整句照录；按目标谓词及其外层 Y 分析。",
        "comparison_eligible": None, "semantic_node_final": None,
        "source_local_text": text_path,
        "source_local_html": (f"gap_audit_20261119/{evidence_html}" if evidence_html else None),
    }
    if response_sha256:
        r["source_response_html_sha256"] = response_sha256
    RECORDS.append(r)
    return r


add_korpus_gap(29, "menggemari", "menggemari", "91097-0-F", "",
    "England, Jerman mulakan perang dingin", "Sukan", 1999,
    '"Rakyat dan peminatnya juga pasti menggemari perlawanan England dan Jerman ini."',
    "Rakyat|people dan|and peminat-nya|supporter-3SG.POSS juga|also pasti|certainly menggemari|like perlawanan|match England|England dan|and Jerman|Germany ini|DEM",
    "人民和他的／她的支持者肯定也喜欢英格兰与德国的这场比赛。",
    "Rakyat dan peminatnya；显现，无显性标记",
    "perlawanan England dan Jerman ini；比赛事件 NP",
    "EVENT", "E-Ø；Y-NP-Ø",
    "LIKE／较强偏好–事件候选，B；可能偏好某场赛事，也可能指比赛项目。",
    "完整语料句显示派生词 menggemari 可带裸事件名词短语。perlawanan 可指这场比赛，也可指赛事类型；不据此与诗歌作品 MY16 组成完全控制的同义最小对。",
    "like/positive_snapshots/menggemari_91097-0-F.txt",
    evidence_html="like/positive_snapshots/menggemari_91097-0-F.html")

add_korpus_gap(30, "mencintai", "mencintai", "89587-0-F", "Nor Afzan Mohamad Yusof",
    "Badminton sebati di jiwa Rosmah", "Sosial", 2005,
    "Lama kelamaan semakin baik dan sejak itu saya mulai mencintai badminton dan ia sebati dalam jiwa.",
    "Lama|long kelamaan|over.time semakin|increasingly baik|good dan|and sejak|since itu|DEM saya|1SG mulai|begin mencintai|love badminton|badminton dan|and ia|3SG sebati|integrated dalam|in jiwa|soul",
    "漸漸進步後，從那時起我開始熱愛羽毛球，它也融入了我的內心。",
    "saya；显现，无显性标记",
    "badminton；运动／活动类型 NP",
    "ACTIVITY_TYPE", "E-Ø；Y-NP-Ø",
    "LOVE／热爱活动–事件类型候选，B；不是人际爱情义。",
    "目标从句有显现体验者 saya 和裸 NP badminton。这里 mencintai 表示热爱体育活动／项目；可补 LOVE 的扩展对象类型，不能因此把该词与人际爱义无差别合并。",
    "love/candidate_sentences.json",
    response_sha256="4a56b0e533f988d7098415ca850c8bf519baae1197d78b593628634c68a4580a")

add_korpus_gap(31, "mengingini", "mengingini", "97367-0-F", "Nigel Hawkes",
    "PERLUMBAAN SENJATA NUKLEAR", "Umum", 1989,
    "KEDUA-DUA pihak tidak mengingini perang nuklear atau berniat untuk memulakannya dengan sengaja.",
    "KEDUA-DUA|both pihak|party tidak|NEG mengingini|desire perang|war nuklear|nuclear atau|or berniat|intend untuk|to memulakan-nya|start-3SG dengan|with sengaja|deliberately",
    "双方都不想要核战争，也无意故意发动它。",
    "KEDUA-DUA pihak；显现，无显性标记",
    "perang nuklear；战争事件 NP",
    "EVENT", "E-Ø；Y-NP-Ø",
    "WANT–事件，A（具体句义可判）。",
    "这是 mengingini 的完整主句正例，E 明确，裸名词 Y perang nuklear 指事件。后续与 berniat clause 并列，不把内部 memulakannya 的使动语义转记为目标 mengingini 的形态。",
    "want/positive_snapshots/mengingini_97367-0-F.txt",
    evidence_html="want/positive_snapshots/mengingini_97367-0-F.html")

add_korpus_gap(32, "menginginkan", "menginginkan", "117242-0-F", "WAN NOR AZRIQ",
    "Dunia di dalam Dinding", "Sastera", 2015,
    "Betapa aku menginginkan makmal kerja aku sendiri.",
    "Betapa|how aku|1SG menginginkan|desire makmal|laboratory kerja|work aku|1SG sendiri|own",
    "我多么想要一间属于自己的工作室。",
    "aku；显现，无显性标记",
    "makmal kerja aku sendiri；所欲实体 NP",
    "ENTITY", "E-Ø；Y-NP-Ø",
    "WANT–实体，A。",
    "独立完整主句显示派生词 menginginkan 可带裸的实体 NP。这里 makmal kerja 是工作室／实验工作间，不凭使用目的改写成工作事件。",
    "want/positive_snapshots/menginginkan_117242-0-F.txt",
    evidence_html="want/positive_snapshots/menginginkan_117242-0-F.html")

add_korpus_gap(33, "gembira", "gembira", "90011-0-F", "Afandi Ismail",
    "Samurai intip Kostas", "Sukan", 1997,
    "YAMAMOTO: Saya gembira prestasi mereka sekarang.",
    "YAMAMOTO|Yamamoto Saya|1SG gembira|happy prestasi|performance mereka|3PL sekarang|now",
    "山本：我对他们现在的表现感到高兴。",
    "Saya；引语中显现，无显性标记",
    "prestasi mereka sekarang；表现／当前表现状态 NP",
    "EVENT_STATE", "E-Ø；Y-NP-Ø",
    "HAPPY–状态／结果候选，B；短体育引语，目标关联明确，事件类型仍宽。",
    "短引语中体验者 Saya 明确，目标名词 prestasi 与 gembira 直接相邻。表现可作表现状态，也可概括近期成绩；保留事件／状态宽标签，不提升为确定的事件名物化。",
    "happy/candidates/korpus_90011_0_F.txt",
    evidence_html="happy/candidates/korpus_90011_0_F.html")

add_korpus_gap(34, "gemar", "gemar", "48791-0-F", "",
    "Mengenang penyair Amir Hamzah", "Sastera dan Budaya", 1998,
    "Penyair Pujangga Baru seperti Sanusi Pane atau JE Tatengkeng, sangat gemar akan bentuk soneta dari Barat yang disenangi Angkatan 80-an di Belanda.",
    "Penyair|poet Pujangga|Pujangga Baru|New seperti|such.as Sanusi|Sanusi Pane|Pane atau|or JE|JE Tatengkeng|Tatengkeng sangat|very gemar|fond akan|AKAN bentuk|form soneta|sonnet dari|from Barat|West yang|REL disenangi|like.PASS Angkatan|generation 80-an|80-AN di|LOC Belanda|Netherlands",
    "新文学诗人 Sanusi Pane 或 JE Tatengkeng 等人，很喜欢荷兰 80 年代诗人所青睐的西方十四行诗形式。",
    "Penyair Pujangga Baru seperti Sanusi Pane atau JE Tatengkeng；显现，无显性标记",
    "bentuk soneta dari Barat；诗歌形式／作品类型实体",
    "ENTITY", "E-Ø；Y-AKAN",
    "LIKE–实体，A（作品形式义）。",
    "外层框架是 gemar akan；Y 是十四行诗形式这一作品／体裁实体，不是创作或阅读事件。内嵌关系从句 yang disenangi ... 不改变目标谓词的外层框架。",
    "like/positive_snapshots/gemar_48791-0-F.txt",
    evidence_html="like/positive_snapshots/gemar_48791-0-F.html")

add_korpus_gap(35, "gemar", "gemar", "118069-0-F", "AMER HAMZAH L KADIR",
    "Mengukir Larut", "Sastera", 2016,
    "“Sebenarnya saya tidak gemar sangat dengan perjudian dan candu.",
    "Sebenarnya|actually saya|1SG tidak|NEG gemar|fond sangat|very dengan|DENGAN perjudian|gambling dan|and candu|opium",
    "“其实我很不喜欢赌博和鸦片。”",
    "saya；显现，无显性标记",
    "perjudian dan candu；赌博事件与鸦片实体并列",
    "EVENT_AND_ENTITY_COORDINATION", "E-Ø；Y-DENGAN＋并列 NP",
    "LIKE–事件／实体并列，B；否定偏好语境。",
    "同一个 dengan 短语并列 perjudian（赌博活动）与 candu（鸦片实体），只将前项记作事件候选，不能把整个并列项说成纯事件。弹窗文本为带引号的引语片段，原样保留。",
    "like/positive_snapshots/gemar_118069-0-F.txt",
    evidence_html="like/positive_snapshots/gemar_118069-0-F.html")

add_korpus_gap(36, "mengasihi", "mengasihi", "116883-1-F", "SHARIFAH ABD.RAHMAN",
    "ANTOLOGI SEUNTAI KASIH SECEBIS HARAPAN", "Sastera", 2013,
    "Baginda sangat mengasihi akan isteri keduanya dan kedua-dua anakandanya itu.",
    "Baginda|HIS.MAJESTY sangat|very mengasihi|love akan|AKAN isteri|wife kedua-nya|second-3SG.POSS dan|and kedua-dua|both anakanda-nya|royal.child-3SG.POSS itu|DEM",
    "陛下很疼爱他的第二位妻子和那两位王子／公主。",
    "Baginda；显现，无显性标记",
    "isteri keduanya dan kedua-dua anakandanya itu；人物实体并列 NP",
    "ENTITY", "E-Ø；Y-AKAN",
    "LOVE–人物实体，B；叙事／较旧式书面语中的介词用法。",
    "完整句有显现 E 和 akan 标记的人物 Y，可填表面 LOVE–实体／AKAN 格。语料来自文学类文本；保留该文体限制，不把它推成现代口语常规，也不与裸 mengasihi 自由交替。",
    "love/candidate_sentences.json",
    response_sha256="b6ca254af9b586298a8aac5d3ae95a5374447ad8bc10b826602c1164c197d0e3")

add_korpus_gap(37, "senang", "senang", "97832-9-F", "ROSNANI SABLEE",
    "MENITI ONAK DI BAWAH BAYU", "Sastera", 1992,
    '"Dayang senang dengan Jef, tapi kita berbeza."',
    "Dayang|Dayang senang|happy dengan|DENGAN Jef|Jef tapi|but kita|1PL berbeza|different",
    "Dayang 喜欢／满意于 Jef，不过我们不一样。",
    "Dayang；显现，无显性标记",
    "Jef；人物实体",
    "ENTITY", "E-Ø；Y-DENGAN",
    "HAPPY／LIKE／人际接纳重叠候选，B。",
    "这是 senang dengan 人物实体的完整句。可读作对 Jef 感到满意／喜欢，也可能是关系接纳；因为 senang 不限于高兴义，作为 HAPPY 实体格候选列入而不作确定正例。",
    "happy/candidates/korpus_97832_9_F.txt",
    evidence_html="happy/candidates/korpus_97832_9_F.html")

add_korpus_gap(38, "mengingini", "mengingini", "42262-0-F", "",
    "Politik wang dan ugutan", "Rencana", 1995,
    "Penyokong-penyokong calon yang mencabar ketua bahagian mengingini perubahan kepemimpinan yang bertanggungjawab, demokratik dan bersih.",
    "Penyokong-penyokong|supporter-REDUP calon|candidate yang|REL mencabar|challenge ketua|head bahagian|division mengingini|desire perubahan|change kepemimpinan|leadership yang|REL bertanggungjawab|responsible demokratik|democratic dan|and bersih|clean",
    "挑战区部主席的候选人支持者希望领导层发生负责任、民主而清廉的变化。",
    "Penyokong-penyokong calon yang mencabar ketua bahagian；显现，无显性标记",
    "perubahan kepemimpinan yang bertanggungjawab, demokratik dan bersih；领导变化／状态事件 NP",
    "EVENT_STATE", "E-Ø；Y-NP-Ø",
    "WANT–事件／状态，B；变化过程与期望的领导层状态都可进入理解。",
    "完整主句中体验者 NP 明确，mengingini 后为裸名词 NP。perubahan kepemimpinan 指领导变化，可强调过程也可强调期望结果；此例补充 MY31 的战争事件，但两者的语义类型并不完全相同。",
    "want/positive_snapshots/mengingini_42262-0-F.txt",
    evidence_html="want/positive_snapshots/mengingini_42262-0-F.html")

add_korpus_gap(39, "mengingini", "mengingini", "119421-0-F", "BAHARUDDIN KAHAR",
    "Capa Rengat Gulai Rawo", "Umum", 2021,
    "Kim terlalu mengingini anak.",
    "Kim|Kim terlalu|too.much mengingini|desire anak|child",
    "Kim 非常想要一个孩子。",
    "Kim；显现，无显性标记",
    "anak；人物／亲属实体",
    "ENTITY", "E-Ø；Y-NP-Ø",
    "WANT–实体，A。",
    "完整短句中体验者 Kim 和人物实体 Y 都显现，词形是 mengingini。人物可指期望拥有的孩子，不凭语用推成生育事件。",
    "want/positive_snapshots/mengingini_119421-0-F.txt",
    evidence_html="want/positive_snapshots/mengingini_119421-0-F.html")


def norm(s):
    return " ".join(s.replace("\u00ad", "").split())


def source_line(r):
    p = "../../research/malay_pilot/"
    if r["source_id"] == "dbp_korpus":
        citation = (f"{r['source_author']}，" if r.get("source_author") else "")
        citation += f"*{r['source_work']}*，{r['source_category']}，{r['source_year']}；"
        evidence = f"[本机完整句核读记录]({p}{r['source_local_text']})"
        if r.get("source_local_html"):
            evidence += f"／[弹窗HTML]({p}{r['source_local_html']})"
        if r.get("source_response_html_sha256"):
            evidence += f"；原响应 SHA256 `{r['source_response_html_sha256']}`"
        return (f"来源：[Korpus DBP 公共检索](https://sbmb.dbp.gov.my/korpusdbp/Search2.aspx)，"
                f"查询词 `{r['query']}`，完整句弹窗定位码 `{r['locator']}`；{citation}"
                f"{evidence}。定位码依检索会话显示，门户未提供稳定导出链接。")
    if r["source_id"] == "dbp_prpm_index":
        return (f"来源：[DBP PRPM 报纸索引]({r['url']})；{r['sense']}。"
                f"[本机索引摘录]({p}{r['source_local_text']})／"
                f"[HTML]({p}{r['source_local_html']})。正文未取得，按标题片段处理。")
    return (f"来源：[{r['dictionary']}]({r['url']})，`{r['entry']}`，{r['sense']}。"
            f"[本机词条摘录]({p}{r['source_local_text']})；"
            f"[网页快照]({p}{r['source_local_html']})。")


def interlinear(r):
    widths = [max(len(t["form"]), len(t["gloss"])) for t in r["tokens"]]
    a = "  ".join(t["form"].ljust(w) for t, w in zip(r["tokens"], widths)).rstrip()
    b = "  ".join(t["gloss"].ljust(w) for t, w in zip(r["tokens"], widths)).rstrip()
    return "```text\n" + a + "\n" + b + "\n```"


def example(n, title):
    r = RECORDS[n - 1]
    context_label = "来源完整标题" if r["source_id"] == "dbp_prpm_index" else "来源完整句"
    original = (f"{context_label}：`{r['source_full_context']}`\n\n"
                f"本例分析片段：`{r['source_excerpt']}`"
                if r.get("source_full_context") and r["source_full_context"] != r["source_excerpt"]
                else f"词典／来源原文：`{r['source_excerpt']}`")
    parts = [f"### {r['display_id']}　{title}", "", original, "",
             f"恢复说明：{r['restoration_note']}", "", interlinear(r), "",
             f"“{r['translation_zh_project']}”", "", source_line(r), "",
             f"编码：E＝{r['experiencer']}；Y＝{r['target']}。**{r['flagging']}。**", "",
             f"判定：**{r['semantic_assessment']}**", "", r["analysis_note"], ""]
    return "\n".join(parts)


MATRIX_COLUMNS = [
    "表面框架", "LIKE 实体", "LIKE 事件", "LOVE 实体", "LOVE 事件",
    "WANT 实体", "WANT 事件／状态", "HAPPY 实体", "HAPPY 事件／状态",
]

MATRIX_ROWS = [
    {"frame": "F1 E-Ø／Y-NP-Ø", "cells": [
        "MY09、10、16", "候 MY18、24；MY29（比赛类型待判）", "MY14、15",
        "候 MY30（活动类型；非人际爱情）", "MY32、39", "MY31、38",
        "本批未检得 H", "候 MY33（表现状态）"]},
    {"frame": "F2 E-Ø／Y-PADA", "cells": [
        "候 MY02（LIKE／LOVE 重叠）", "本批未检得 L；suka 检索失败", "MY04；MY02另有重叠",
        "本批未检得 O", "边界例 [48949-0-F](../../research/malay_pilot/gap_audit_20261119/want/positive_snapshots/ingin_48949-0-F.txt)；诗句，不作一般正例",
        "本批未检得 W", "本批未见 Y-pada；H 批次唯一 pada 是时间状语",
        "本批未检得 H"]},
    {"frame": "F3 E-Ø／Y-KEPADA", "cells": [
        "Y侧线索 [75353-0-F](../../research/malay_pilot/gap_audit_20261119/like/positive_snapshots/gemar_75353-0-F.txt)；E 未独立显现", "本批未检得 L", "MY03",
        "本批未检得 O", "本批未检得 W", "本批未检得 W",
        "本批未检得 H", "本批未检得 H"]},
    {"frame": "F4 E-Ø／Y-AKAN", "cells": [
        "MY34；suka akan 实体：118383-0-F、119253-52-F", "候 menyenangi akan sikap：119211-0-F（派生词、否定读法）", "MY36；sayang akan/cinta akan/mencintai akan/menyayangi akan/mengasihi akan 皆见；详见补查记录",
        "本轮 LOVE 词形精确短语首页未发现清晰事件 NP 例", "MY11、12；MY05仅 Y 侧", "本批未检得 W",
        "Y侧候选 118128-0-F（E 关系化）；完整 E-Ø 实体例未见", "gembira akan pertemuan/hasrat；senang akan kejayaan；seronok akan kekalahan（E 未表达，Y侧）；puas／berpuas hati 的满意义另列；详见补查记录"]},
    {"frame": "F5 E-Ø／Y-DENGAN", "cells": [
        "候线索 [49306-0-F](../../research/malay_pilot/gap_audit_20261119/like/positive_snapshots/gemar_49306-0-F.txt)；E 在存在／关系结构中", "候 MY35（事件与实体并列）",
        "本批未检得 O", "本批未检得 O", "本批未检得 W", "本批未检得 W",
        "候 MY37（HAPPY／LIKE／接纳重叠）", "MY20、22；MY23 仅 Y 侧"]},
    {"frame": "F6 E-Ø／Y-ATAS", "cells": [
        "本批未检得 L", "本批未检得 L", "本批未检得 O", "本批未检得 O",
        "本批未检得 W", "本批未检得 W", "本批未检得 H",
        "MY21（成功事件／结果）"]},
]

AUDIT_GROUPS = {
    "L": {"domain": "LIKE", "queries": {"gemar": 100, "menggemari": 100, "menyukai": 100},
          "reviewed_kwic": 300, "failed_queries": {"suka": "HTTP 500; no batch reviewed"},
          "supplementary_inverse_queries": {"hadiah": 100, "sijil": 100},
          "note": "Reverse lookups for HAPPY/entity leads only; excluded from LIKE cell counts."},
    "O": {"domain": "LOVE", "queries": {"cinta": 100, "mencintai": 100, "sayang": 100,
          "menyayangi": 100, "mengasihi": 100, "Kasih": 100}, "reviewed_kwic": 600,
          "note": "Kasih query preserved with its actual capitalisation."},
    "W": {"domain": "WANT", "queries": {"mahu": 100, "hendak": 40, "ingin": 100,
          "mengingini": 78, "menginginkan": 100}, "reviewed_kwic": 418,
          "failed_pages": {"hendak": "Page 5 returned HTTP 500; only 40 rows reviewed."}},
    "H": {"domain": "HAPPY", "queries": {"gembira": 100, "senang": 100,
          "bahagia": 100, "seronok": 100}, "reviewed_kwic": 400,
          "note": "One bare-NP surface lead for gembira (prestasi) is event/state, not an ordinary entity."},
    "AKAN_followup": {
        "audit_date": "2026-11-22",
        "LIKE": {"query": "suka", "kwic_rows_screened": 100,
                 "clear_akan_np_locators": ["118383-0-F", "119253-52-F"]},
        "LOVE": {"exact_phrase_queries": ["cinta akan", "sayang akan", "mencintai akan", "menyayangi akan", "mengasihi akan"],
                 "first_page_rows_each": 10, "rows_opened": 50,
                 "clear_predicate_akan_np": 5},
        "HAPPY_adjacent": {"exact_phrase_first_pages": {
                 "gembira akan": 10, "bahagia akan": 10, "senang akan": 10,
                 "seronok akan": 2, "menyenangi akan": 2,
                 "puas akan": 10, "berpuas hati akan": 10},
                 "rows_opened": 54,
                 "note": "Exact phrase pages, not frequency samples; puas/berpuas hati are satisfaction readings, senang/menyenangi have negative or preference overlaps, and duplicate locators were deduplicated."},
        "evidence_file": "akan_alternation_20261122/README.md",
        "scope_limit": "Phrase-page results are bounded and non-random. akan before a verb/clause is not counted as a Y marker."
    },
}


def main():
    # Check against the captured pages, not merely against the generated gloss.
    for r in RECORDS:
        txt = (HERE / r["source_local_text"]).read_text()
        assert norm(r["source_excerpt"]) in norm(txt), (r["id"], "source excerpt absent")
        if r.get("source_full_context"):
            assert norm(r["source_full_context"]) in norm(txt), (r["id"], "full context absent")
        assert len(r["tokens"]) == len(r["gloss"].split())
        assert len(r["tokens"]) == len(r["segmented"].split())
    (HERE / "examples.json").write_text(json.dumps(RECORDS, ensure_ascii=False, indent=2) + "\n")
    columns = ["id", "display_id", "source_id", "source_type", "dictionary", "entry", "sense", "source_excerpt", "source_full_context",
               "malay", "segmented", "gloss", "translation_zh_project", "experiencer", "target",
               "content_type", "realization", "flagging", "semantic_assessment", "restoration_note", "analysis_note",
               "query", "locator", "source_author", "source_work", "source_category", "source_year", "url"]
    with (HERE / "examples.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(RECORDS)

    introduction = '''# 马来语心理谓词：实体／事件构式的例句与标注

更新日期：2026-11-22。参照日语《八节点试采：例句与构式》及《实体／事件互补构式：第二轮》的组织方式，按“原文—逐词 gloss—译文—来源—E/Y 标记—读法与限制”逐例呈现。现有 **39 条编号记录**：原28条加11条 Korpus DBP 例句；另有一轮不重编号的精确 `AKAN` 补查。补查显示 `AKAN` 不限于 WANT，也见于 LIKE、LOVE 及 HAPPY 相邻谓词；不能由此推成与 Ø／其他介词自由交替。材料仍是辞典、参考资料与书面出版物，不是自然会话采样。MY01–MY19 对应 MY-PRPM-01–19；MY20–24、MY29–39 对应 MY-KORPUS-01–16；MY25–26 对应 MY-PRPM-INDEX-01–02；MY27–28 对应 MY-PRPM-20–21。编号不因分节排序而更换。

本稿以马来西亚 DBP 的参考资料与公开书面语料检索为证据，未混入砂拉越马来语或印尼语；不作口语频率结论。新增例句分别支持一些先前空缺的表面组合；语义候选保留 B 标记。另对 LIKE、LOVE、WANT、HAPPY 词形的限量 concordance 批次作了人工 KWIC 筛查。批次未检得只表示这批书面材料未找到合格例，不足以说明该构式在马来语中罕见或不存在。

## 1. 来源、记法与复核

|代号|已实际核对的来源|定位与用途|
|---|---|---|
|KD4|DBP PRPM 的 *Kamus Dewan Edisi Keempat*|suka、sayang、cinta、ingin、menyukai 等具体义项；逐例链接到词条和本机快照。|
|KP2|DBP PRPM 的 *Kamus Pelajar Edisi Kedua*|gembira、menyukai、hendak、ingin、mencintai、menyayangi、menggemari、menyenangi、puas 下 berpuas；具体例句及义项。|
|PU622|DBP PRPM 所载 *Peribahasa dan Ungkapan Inggeris–Melayu*，#622 “Union is strength”|双语惯用语参考资料的语境说明句，MY18 分析其中一个分句；不是自然会话。|
|Korpus DBP|公共检索 Search2.aspx 的完整句弹窗|MY20–24、MY29–39；书面出版物，保留检索词、作者、题名、类别、年份及 docid-hitnum 定位码或完整句核读记录。|
|PRPM Akhbar|PRPM 的报纸标题索引|MY25–26；有标题、报纸与日期，未取得正文；只作片段候选。|

[Chung 2022](https://doi.org/10.1075/lali.00102.chu) 的25词项语料研究、[Goddard 2001](https://doi.org/10.1515/9783110880168.167) 的 hati 章节及口语语料线索另见[资料初查与资源评估](马来语心理谓词_资料初查与语料可行性.md)。目标正文尚未核读。**本轮已确认 Korpus DBP 公共检索可用；此前“门户无法检索”的表述只反映当时的访问失败，现已更新。**检索结果的抽样次序会变化，弹窗依会话工作，不把网页的100条显示上限作为真实总频次。

### 记法

- **gloss、分词及中文译文均由本项目补配**，不是辞典原有标注。先列带 `~` 的来源原文，再说明恢复哪个词目；`pd/kpd/dgn/yg` 分别展开为 `pada/kepada/dengan/yang`，每例注明。
- E＝体验者／欲望者；Y＝偏好对象、所欲内容、情绪相关项。角色顺序统一按 E/Y 记，不以马来语句序判定角色。
- `Ø` 只表示显现名词短语没有可见的格或介词标记；**不是主格／宾格分析，也不等于省略**。未表达的 E 单记“未表达”，不填 E-Ø。
- `PADA/KEPADA/AKAN/DENGAN/ATAS` 是形式标签，不预设它们等于其他语言的某个格；句中 `akan` 作前瞻成分时另记 `PROSP`。关系从句或动词补语内部的参与者及其标记不计为外层 Y。
- ENTITY/EVENT 是内容，NP/VP/原因从句是形式。词汇事件名词不必来自整句名物化；词汇事件 NP、生产性事件名物化、裸动词补语分别记。衣服、水果、作品按实体，不凭语用推成穿、吃、读／看的事件。
- 本稿不把 `meN-` 统一标成及物 `TR`，也不把带 `-kan` 的所有词一律判为心理使役。先保留完整词形和派生差别，再由语法及具体例句分析功能。
- A＝足以确认该条具体读法／内容；B＝语义范围、内容类型或两种构式的可比性仍待核。A 不表示最终 NSM 释义或整个节点已经验收。同情境允许多个词重叠，不强求互斥。

### 本轮更正

MY03 恢复 `sayang benar Zalina ...`，补回旧稿删去的 benar 并保留原词序；MY06 保留并列词目 mengingini／menginginkan 的两种恢复选项；MY07 的版次改为 Dewan 第四版。原8条数据与更正记录保存在 [history](../../research/malay_pilot/history/) 和[勘误表](../../research/malay_pilot/source_corrections.json)。

## 2. 先看实体／事件对照

|词项／表达|实体内容 NP|事件／状态内容 NP|VP／从句及限制|
|---|---|---|---|
|suka|PADA（MY02）、AKAN（新增例见补查记录）；人物／食品对象|词汇事件 NP-Ø（MY18；评价一次举措）|VP memakan daging（MY01），与事件 NP 分开；不能据不同情境推为自由换格。|
|menyukai|作品、食品 NP-Ø（MY09–10）|perbuatan 行为 NP-Ø（MY24，负面评价读法）|同词形已有两侧形式证据，但同义条件尚未控制。|
|menggemari|作品 NP-Ø（MY16；较强偏好）|比赛／赛事 NP-Ø（MY29，活动或比赛类型待细分）|不自动归人际 LOVE。|
|sayang|人物 KEPADA（MY03）；补查另见 AKAN|尚未取得与 sayang 人际爱义一致的事件 NP|人物亲爱义；不是省略 E 的例子。|
|cinta|人物 PADA（MY04）；补查另见 AKAN|当前样本未见稳定的裸 cinta＋事件 NP|与派生 mencintai 分开；`cinta akan` 也有 longing 义，逐例区分。|
|mencintai／menyayangi 的爱义|人物 NP-Ø（MY14–15）；补查另见 AKAN|运动活动类型（MY30）；目标活动的热爱义可与广义 LOVE 重叠，不等于人际爱情|AKAN 补查另含 `mengasihi` 人物例；不同词形仍分开。`menyayangi` 的后悔义 MY19 另列，不能补 LOVE–事件。|
|hendak|衣服 AKAN（MY11）|40条 hendak KWIC 审查未见确定事件 NP；第5页因 HTTP 500 未取得|不能据此推出与 mahu、ingin 完全同义或断言其事件 NP 罕见。|
|ingin|食品 AKAN（MY05、MY12）|100条 ingin KWIC 批次未确认外层事件 NP；VP bertemu（MY07）另列|MY05 只有片段；MY12 显现 E。|
|mengingini／menginginkan|孩子（mengingini，MY39）及工作室实体（menginginkan，MY32）|战争（MY31）、领导变化（MY38）；MY06 另为安适生活 STATE 候选|派生词各自保留；不把 ~ 的并列词目当成两个独立样本或自由交替最小对。|
|gembira|AKAN＋barisan pelapis 有 Y 侧候选（E 关系化，补查定位 118128-0-F）；senang 人物对象 MY37 仍是语义重叠|DENGAN＋kehadiran（MY20）、ATAS＋kejayaan（MY21）、裸 prestasi（MY33，状态候选）、AKAN＋pertemuan（补查定位 97633-1-F）|MY08 原因从句保留；MY23 在关系从句内且只佐证 Y-DENGAN。精确短语检索见补查记录。|
|berpuas hati|普通实体 Y 未检得|DENGAN＋任命方式 NP（MY13）|SATISFACTION 相邻意义；Y 中心语为 cara ‘方式’，不能径填 HAPPY–事件。|
|menyenangi|氛围 NP-Ø（MY17）；teater NP-Ø（MY27，内容待判）|本批未确认合格事件类型|LIKE／ENJOY／舒适读法需核，不能从词根 senang 推为纯 HAPPY。|
|seronok|本批未确认清楚的独立实体对象|adegan（场景，seronok 100批次）及 permainan（游戏／玩耍，歧义）只作待判线索；keputusan（MY26）仍为标题片段|仍区分快乐来源、活动与名词目标；MY26 标题不证明普通句裸 NP 配价。|
|berasa puas|普通实体 Y 未检得|apa yang... 指称政府所实施内容（MY28，类型未定）|free relative，可能有名词性分布；不改填 HAPPY–事件 NP。|

这张表比较已见实现，不是最终八节点的0/1表。以下逐例分开陈列词义、形式、来源与推论范围。
'''
    matrix_md = ["|" + "|".join(MATRIX_COLUMNS) + "|",
                 "|" + "|".join(["---"] * len(MATRIX_COLUMNS)) + "|"]
    matrix_md.extend("|" + "|".join([row["frame"], *row["cells"]]) + "|"
                     for row in MATRIX_ROWS)
    parts = [introduction, "## 3. LIKE 与强烈偏好：实体及词汇事件名词\n"]
    for n, title in [(9, "menyukai：喜欢动画片，实体 NP"), (10, "menyukai：不喜欢某类糕点，实体 NP"),
                     (16, "menggemari：喜爱诗歌作品"), (18, "suka：不喜欢涨价举措，词汇事件 NP"),
                     (24, "menyukai：不赞成诽谤行为，Korpus 正文句"),
                     (29, "menggemari：喜欢一场足球赛，事件 NP"),
                     (34, "gemar akan：喜欢十四行诗形式，作品实体"),
                     (35, "gemar dengan：赌博活动与鸦片实体并列")]:
        parts.append(example(n, title))
    parts.append("## 4. LOVE 与人物情感：裸词和派生词分别记录\n")
    for n, title in [(2, "suka：对孩子的情感，LIKE／LOVE 重叠"), (3, "sayang：很爱丈夫，保留原谓词前置"),
                     (4, "cinta：仍爱未婚夫／妻"), (14, "mencintai：爱妻子的派生词形"),
                     (15, "menyayangi：爱孩子与妻子"), (30, "mencintai：热爱羽毛球，活动类型 NP"),
                     (36, "mengasihi akan：叙事书面语中的人物对象")]:
        parts.append(example(n, title))
    parts.append("## 5. WANT：食品、衣物与生活状态\n")
    for n, title in [(5, "ingin：想要沙爹，来源只给短语"), (11, "hendak：想要新衣，完整 E／Y"),
                     (12, "ingin：想要水果，完整 E／Y"), (6, "mengingini／menginginkan：渴望生活安适"),
                     (31, "mengingini：不想要核战争，事件 NP"),
                     (32, "menginginkan：想要自己的工作室，实体 NP"),
                     (38, "mengingini：希望领导层发生变化，事件／状态 NP"),
                     (39, "mengingini：非常想要孩子，人物实体 NP")]:
        parts.append(example(n, title))
    parts.append("## 6. HAPPY 与相邻意义：高兴、满意、舒适及后悔\n")
    for n, title in [(8, "gembira：因孩子快回来而高兴"), (13, "berpuas hati：对任命方式不满意"),
                     (17, "menyenangi：喜欢当地氛围，内容分类待核"), (19, "menyayangi：后悔发生之事，不能作 LOVE 例"),
                     (20, "gembira：对 Farid 的到来／在场感到高兴"),
                     (21, "gembira：因救马成功而高兴，ATAS"),
                     (22, "gembira：对那种状况高兴，STATE 另列"),
                     (23, "gembira：因受任高兴，关系从句内的事件 NP"),
                     (25, "gembira：优秀服务证书，只有标题索引"),
                     (26, "seronok：Samad 的决定，只有标题索引"),
                     (27, "menyenangi：更喜欢 teater，内容类型未定"),
                     (28, "berasa puas：对政府所做之事满意，free relative"),
                     (33, "gembira：对当前表现感到高兴，裸状态 NP 候选"),
                     (37, "senang dengan：对 Jef 感到舒适／喜欢，HAPPY 候选")]:
        parts.append(example(n, title))
    parts.append("## 7. 动词补语：语义是事件，形式暂不纳入 NP 比较\n")
    for n, title in [(1, "suka：喜欢吃肉，VP 补语"), (7, "ingin：想与人见面，VP 补语")]:
        parts.append(example(n, title))
    parts.append('''## 8. 初步外层框架与八节点证据

|框架|外层标记|记录与范围|可以说什么；仍不能说什么|
|---|---|---|---|
|F1 裸 NP|显现 E-Ø；Y-NP-Ø|menyukai、menggemari、mencintai／menyayangi、mengingini／menginginkan 的裸 NP；MY06、MY17仍有内容待判项|新例补入 LOVE 活动类型与 WANT 实体／事件；不同词形及细分义项仍不能互换。|
|F2 PADA|显现 E-Ø；Y-PADA|MY02 suka 人物情感、MY04 cinta 恋爱义|两词有此形式；不是所有 LIKE／LOVE 必须用 pada。|
|F3 KEPADA|显现 E-Ø；Y-KEPADA|MY03 sayang|保留谓词前置；不由中译主谓语序重建原句。|
|F4 AKAN|显现 E-Ø；Y-AKAN|MY11 hendak、MY12 ingin；MY34 gemar；MY36 mengasihi（文体受限）；MY05 未表达 E，只佐证 Y 侧|同一表面框架跨不同语义与词形；未证明词项同义或介词自由交替。|
|F5 DENGAN|显现 E-Ø；Y-DENGAN|gembira 的事件／状态NP（MY20、22）；gemar 的事件／实体并列（MY35）；senang 的人物对象候选（MY37）；MY13满意方式NP另列|MY23关系化E只佐证Y-DENGAN；MY25仍只是标题，完整框架不由标题建立。|
|F6 ATAS|显现 E-Ø；Y-ATAS|MY21 gembira＋kejayaan事件NP|当前审查只有此处完整 HAPPY 例；未证明与DENGAN自由交替或其他词项的ATAS框架。|
|VP 补语（另列）|显现 E-Ø；Y-VP|MY01、MY07|事件意义可确认，但没有由此证明事件 NP。|
|原因从句（另列）|显现 E-Ø；kerana 从句|MY08|说明高兴原因，不证明独立 Y-NP 的格。|

下面只列 **NP 范围的证据定位**。数字例号不是最终的1；“候”表示附有语义／内容保留。相邻意义及 VP／原因从句不靠换译填入表中。

{{MATRIX_TABLE}}

目前 `suka` 至少见 PADA（MY02）、裸 NP（MY18）和 AKAN（补查例为食品与人物）；各例的语境／读法未控制，不能据此主张可自由换格。派生词与裸词、实体与状态、词义与构式实现都须分别比较。

MY23 的 HAPPY＋事件 NP 可确认，E却在关系化位置；它证明Y-DENGAN的实现，不能独自确立显现E-Ø的整套框架。完整独立主句的对照仍以MY20等为起点。MY25–26只有标题，不按完整句正例进入矩阵。

2026-11-22 的精确词串补查又找到多个 `AKAN`＋NP 用例：`suka`、五个 LOVE 词形，以及 `gembira`、`senang`、`seronok`、`menyenangi` 和满意表达。检索范围、例句及词义限制见[AKAN 补查记录](../../research/malay_pilot/akan_alternation_20261122/README.md)。这些分布说明 AKAN 不专属 WANT；它们不能单独证明与 Ø 或其他标记自由交替。

表中“本批未检得”只报告指定词形和本次已审 KWIC 批次的结果，不等于不合语法或全语言罕见；带“候”的单元有实际例句或近邻，但语义类型、完整 E/Y 或文体条件仍有限制。格位审查索引及逐格说明见 [逐格审查记录](../../research/malay_pilot/gap_audit_20261119/matrix_audit.json)。

### 本轮检索覆盖与结论边界

|审查组|查询词形及实际审查数|本轮可作的结论|
|---|---|---|
|L LIKE|`gemar`、`menggemari`、`menyukai` 各100条，共300条人工 KWIC 筛查；`suka` 遇 HTTP 500，未形成可审批次|补出 gemar 的 AKAN、DENGAN 及 menggemari 事件候选；未命中格只能写“本批未检得”。另用 `hadiah`、`sijil` 各100条逆向检索 HAPPY 普通实体线索，不计入LIKE词形样本。|
|O LOVE|`cinta`、`mencintai`、`sayang`、`menyayangi`、`mengasihi`、`Kasih` 各100条，共600条人工 KWIC 筛查；最后一项实际查询保留大写|找到 mencintai＋活动类型 NP，以及 mengasihi＋人物 `akan` 例。记录中另含关系从句和语义边界项，不把它们误算成完整 E/Y 格。|
|W WANT|`mahu` 100、`hendak` 40、`ingin` 100、`mengingini` 78、`menginginkan` 100，共418条；`hendak` 后续页受 HTTP 500 阻断|找到 mengingini／menginginkan 的裸实体、战争事件和领导变化 NP。hendak 的未见结果只覆盖当前40条。|
|H HAPPY|`gembira`、`senang`、`bahagia`、`seronok` 各100条，共400条人工 KWIC 筛查|gembira 裸 NP 只出现一个 prestasi 状态候选；HAPPY 实体没有在这400条中确认。senang 的人物／树木对象和 bahagia 的选择对象保留为语义重叠候选。|

所有批次均来自 Korpus DBP 的限量书面语料检索显示；结果次序不保证随机，100条上限也不是总频数分母。当前证据**不能证明任何未见格在马来语中确实罕见**。要作罕见度判断，需要知道目标语料总体规模、可重复抽样方法和每个词义的分母；本轮只报告限定批次中的检得／未检得。

## 9. 还需补的具体材料

|待核问题|当前证据|后续核查重点|
|---|---|---|
|LIKE 同义条件|MY09–10 的实体 NP 与 MY18、24、29、35 的事件／活动例横跨不赞成、偏好、赛事等语境|需要控制同一词形、具体读法、极性与 NP 内容的对照；现有材料不构成最小对。|
|LOVE 活动 NP|MY30 `mencintai badminton` 是完整活动类型例；MY36 `mengasihi akan` 是另一派生词形与书面语体|区分人际爱情与热爱体育／工作／信念等对象；裸词与派生形式分开比较。|
|WANT 的实体／事件两侧|MY31、38 事件／变化，MY32、39 实体；MY06 仍是并列恢复词目的生活状态候选|分别核验各个词形的义项、文体与事件名词性质；VP 不并作 NP。|
|HAPPY 实体|MY37 的人物对象是 `senang`＋DENGAN，LIKE／舒适／高兴读法重叠；400条 HAPPY 词形样本未确认可分类的独立实体例|需要取得完整语境并由母语判断 `senang` 是否为目标 HAPPY 义；当前不能称实体构式罕见。|
|HAPPY 及相邻谓词的 AKAN|精确词串找到 gembira／senang／seronok／menyenangi 的 `akan` 补语；puas／berpuas hati 另有满意义|区分 HAPPY、偏好、反感与满足；这些例证明相应词形可见 AKAN，不证明所有词同义或与 DENGAN／Ø 自由换格。|
|bahagia 与 AKAN|指定精确查询首页10条中没有清晰的 `bahagia + akan + Y NP`；多为未来助动词或 `bahagia` 作主语|只记本次未检得，不据此断言不合语法或罕见。|
|mahu、senang hati 与相邻词|mahu 有100条审查但未增入完整目标例；senang／seronok及 puas 的目标读法和满意义需要分别判断|继续核完整上下文与当地语体；不把语义相邻词自动并入 WANT／HAPPY 核心。|
|来源与语义解释|DBP 辞典及双语参考例已核|继续取得 Chung 2022／Goddard 2001 的目标正文，核对 NSM 或语义情境证据；辞典分义可支持采集，不能代替母语者检验。|

马来语现阶段已有可比较的局部材料。是否加入核心样本，应依据目标义项、实体／事件两侧、完整 E/Y 框架及 Mouton 正文使用要求分别验收；不以能否取得一个大语料库作为唯一门槛。

## 10. 数据、原页与缩略语

- [39条逐例 JSON](../../research/malay_pilot/examples.json)、[逐例 CSV](../../research/malay_pilot/examples.csv)：原文、恢复说明、gloss、E/Y、来源与保留意见；`comparison_eligible` 和最终语义节点仍未赋值。
- [来源与访问状态](../../research/malay_pilot/corpus_sources.json)、[网页快照清单及哈希](../../research/malay_pilot/source_snapshot_manifest.json)、[勘误](../../research/malay_pilot/source_corrections.json)。
- [2026-11-19补充来源快照](../../research/malay_pilot/supplement_snapshot_manifest_20261119.json)：Korpus DBP、报纸索引、senang 词条；[补充采集说明](../../research/malay_pilot/supplement_20261119.md)记录可复核路径与未纳入线索。
- [2026-11-19逐格抽样审查](../../research/malay_pilot/gap_audit_20261119/)：LIKE、LOVE、WANT、HAPPY 各词形的限量 KWIC、候选完整句和未完成检索记录；[矩阵审查摘要](../../research/malay_pilot/gap_audit_20261119/matrix_audit.json)。
- [2026-11-22 AKAN 补查](../../research/malay_pilot/akan_alternation_20261122/README.md)：精确短语查询、完整句和 `AKAN` 与 Ø／其他介词交替的结论边界。
- [资料初查与语料资源评估](马来语心理谓词_资料初查与语料可行性.md)保留语料库及待读书目；[采集目录说明](../../research/malay_pilot/README.md)说明数据职责。

缩略语：1SG 第一人称单数；1PL.EXCL 第一人称复数排除式；2SG 第二人称单数；3SG／3PL 第三人称单／复数；DEM 指示词；HON 尊称；LOC 处所；NEG 否定；NP 名词短语；PASS 被动（仅见MY28嵌入内容）；PFV 已然／完成；PL 复数标记；PN 人名；POSS 领有；PROG 正在进行；PROSP 前瞻；REDUP 重叠；REL 关系修饰连接；VP 动词短语。PADA／KEPADA／AKAN／DENGAN／ATAS 只记对应表形，不预设格。
'''.replace("{{MATRIX_TABLE}}", "\n".join(matrix_md)))
    DOC.write_text("\n".join(parts))
    audit = {
        "date": "2026-11-22", "audit_date": "2026-11-19",
        "portal": "https://sbmb.dbp.gov.my/korpusdbp/Search2.aspx",
        "matrix_columns": MATRIX_COLUMNS,
        "matrix_rows": MATRIX_ROWS,
        "audit_groups": AUDIT_GROUPS,
        "akan_alternation_followup": {
            "file": "akan_alternation_20261122/README.md",
            "date": "2026-11-22",
            "scope": "Exact phrase first-page searches plus one 100-row suka KWIC batch; detailed contexts and duplicates in the linked audit files."
        },
        "scope_limit": "These are bounded displayed written-corpus KWIC batches, not random samples or frequency denominators. No non-hit establishes rarity or ungrammaticality.",
        "complete_sentence_examples": [r["id"] for r in RECORDS if r["source_id"] == "dbp_korpus"],
    }
    (HERE / "gap_audit_20261119" / "matrix_audit.json").write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
    (HERE / "validation.json").write_text(json.dumps({
        "date": "2026-11-22", "examples": len(RECORDS),
        "matrix_question_cells": sum("?" in cell for row in MATRIX_ROWS for cell in row["cells"]),
        "matrix_cells": sum(len(row["cells"]) for row in MATRIX_ROWS),
        "gap_audit_file": "gap_audit_20261119/matrix_audit.json",
        "source_excerpt_match_count": len(RECORDS),
        "token_gloss_alignment": "passed for every record",
        "comparison_eligible_assigned": False,
        "source_snapshot_count": len(json.loads((HERE / "source_snapshot_manifest.json").read_text())),
        "supplement_snapshot_count": len(json.loads((HERE / "supplement_snapshot_manifest_20261119.json").read_text())),
        "reading_document": str(DOC.relative_to(ROOT)),
        "reading_document_sha256": hashlib.sha256(DOC.read_bytes()).hexdigest(),
    }, ensure_ascii=False, indent=2) + "\n")
    print(f"Built {len(RECORDS)} reviewed records; source quotations and token/gloss alignment verified; matrix has no question-mark cells.")


if __name__ == "__main__":
    main()

"""标准口语藏语补充批次。与严格拉萨教材分来源、变体保存。"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def save(name,data):
    (ROOT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

es=[]
def add(n,p,pdf,loc,lex,tib,wylie,en,zh,e,ef,y,yf,form,content,gloss,notes,candidate,family):
    es.append(dict(id=f'TB{n:02d}',language='Standard Spoken Tibetan (Lhasa-based Central Tibetan)',
        source_id='tournadre2003',print_page=p,pdf_page=pdf,source_location=loc,
        page_image=f'manual_page_images/pdf_{pdf:03d}.png',transcription=tib,
        transcription_status='项目据页图手工转录；OCR藏文不可用',wylie_project=wylie,
        source_translation_en=en,translation_zh=zh,
        translation_status='英语为来源原译；中文、Wylie、分组gloss及E/Y为项目提供',
        gloss_project=gloss,lexeme=lex,semantic_family_working=family,
        final_semantic_node=None,comparison_eligible=None,outer_np_form_candidate=candidate,
        experiencer=dict(text=e,flagging=ef,grammatical_relation='未作独立句法诊断；省略者不据助动词补出NP'),
        target=dict(text=y,flagging=yf,realization=form,content_type=content,
                    grammatical_relation='心理谓词外层对象／刺激候选' if candidate else '无显现Y' if form=='NONE' else '动作谓词补足语'),
        scope='标准口语补充NP形式候选，未与拉萨子库自动合并框架' if candidate else '标准口语背景；不进入NP表',notes=notes))

add(16,93,92,'3.3.2，例组第2句',"dga' po byung",'ང་དགའ་པོ་བྱུང་།',
    "nga dga' po byung",'I was happy.','我当时很高兴。','ང་ nga','ZERO','未出现','NONE','NONE','UNEXPRESSED',
    '1SG | happy | BYUNG',
    '原书讨论egophoric助动词，英语为过去高兴；不把byung直接gloss为一般人称一致，也不由此补出刺激NP。',False,'HAPPY')
add(17,282,269,'25.3.1，-pa nominalize the entire clause例1',"dga' po byung",
    'ཨང་དང་པོ་ཐོབ་པ་དེར་དགའ་པོ་བྱུང་།',
    "ang dang po thob pa der dga' po byung",
    'The fact that she took first place made me happy.',
    '她获得第一名这件事让我高兴。','省略（来源英译me）','UNEXPRESSED',
    'ཨང་དང་པོ་ཐོབ་པ་དེར་ ang dang po thob pa de-r','-r (de-r)','NP','EVENT',
    'rank first obtain NMLZ DEM.R | happy BYUNG',
    '来源明确分析-pa名物化整个分句、句法上作名词头；de-r显示外层-r。获得者she与体验者me由英译提供，藏文没有独立显现E NP。英译made me happy不能据此认定藏语为使役：实际谓语dga\' po byung未见使役动词／词缀；先作非使役喜悦候选、因果／题元地位仍待分析。',True,'HAPPY')
add(18,321,305,'31.1 Dialogue，Drölma倒数第2轮；英译p322/PDF306',
    'sems pa shor','ཡང་འབྲོག་མོར་སེམས་པ་ཤོར་བ་འདྲ།',
    "yang 'brog mor sems pa shor ba 'dra",
    "So, it looks as if you've fallen in love with a nomad!",
    '看来你爱上一位牧女了！','省略（来源英译you）','UNEXPRESSED',
    'འབྲོག་མོར་ \'brog mo-r','-r','NP','ENTITY',
    'YANG | nomad.woman.R | mind lose NMLZ seem',
    'Y为mo-r，不是裸名词。全谓语含-ba \'dra推断式；这个ba不名物化Y。sems pa在复合心理表达内部，不当作外部体验者NP。词表p323标为inv., AD。情态及变化义与静态LOVE需分别核查。',True,'FALL_IN_LOVE')
add(19,292,279,'26.3.2，例1',"'dod",'ང་གངས་ཏི་སེར་འགྲོ་འདོད་ཡོད།',
    "nga gangs ti ser 'gro 'dod yod",'I want to go to Kailash.',
    '我想去冈仁波齐。','ང་ nga','ZERO',"གངས་ཏི་སེར་འགྲོ་ gangs ti se-r 'gro",'VP','VP','EVENT',
    '1SG | Kailash.R go | want AUX',
    '来源明确该\'dod仅作情态辅助动词。地名-r属于嵌入“去”的目标，不是矩阵WANT的Y格；没有-pa事件名物化，不进入NP表。',False,'WANT')
save('manual_examples_verified.json',es)

meta=json.loads((ROOT/'tournadre_small_ranges_source.json').read_text(encoding='utf8'))
save('manual_source_verified.json',dict(id='tournadre2003',authors=['Nicolas Tournadre','Sangda Dorje'],
    translator='Charles Ramble',year=2003,title='Manual of Standard Tibetan: Language and Civilization',
    publisher='Snow Lion Publications',isbn='1-55939-189-8',mouton=False,pdf_file='tournadre2003.pdf',pdf_pages=543,
    url=meta['url'],sha256=meta['sha256'],access_record='tournadre_small_ranges_source.json',
    reading_status='标题、版权、语言范围、所引例页、格框架分析页及目标词表已看图核读',
    variety='标准中央口语及其书写形式；以拉萨地区为基础，作者明确不等同严格拉萨城市方言（pp25–26/PDF24–25）',
    print_pdf_mapping='非固定偏移，逐例存印刷页和PDF页；不据文件页数宣称原书无缺页',
    scope_warning='TB16–19为标准口语补充，不自动混入Bartee拉萨子库作同方言格交替证据'))
save('manual_lexemes_verified.json',[
    dict(lexeme="dga' po byung",script='དགའ་པོ་བྱུང་',families=['HAPPY'],source='tournadre2003 pp93,282/PDF92,269',
         notes='已有独立高兴句与事件名物化刺激候选；E有省略者',final_semantic_node=None),
    dict(lexeme='sems pa shor',script='སེམས་པ་ཤོར་',families=['FALL_IN_LOVE'],source='tournadre2003 pp321–323/PDF305–307',
         notes='实际句TB18；词表分析inv.,AD；变化义不直接归并静态LOVE',final_semantic_node=None),
    dict(lexeme="'dod",script='འདོད་',families=['WANT'],source='tournadre2003 p292/PDF279',
         notes='来源明确仅作情态辅助动词；已存VP背景TB19',final_semantic_node=None),
    dict(lexeme="'dod pa khengs",script='འདོད་པ་ཁེངས་',families=['SATISFACTION_LEXICAL_ONLY'],
         source='tournadre2003 p540/PDF522，藏英词表',source_gloss='(v.inv.) to be satisfied',
         notes='仅词表，尚无完整句／E或Y框架；不造句。英藏p516/PDF498另列口语／书面形式，暂不据该条目合并其变体。',final_semantic_node=None),
    dict(lexeme='skyid po',script='སྐྱིད་པོ་',families=['HAPPY_LEXICAL_ONLY'],source='tournadre2003 p139/PDF135',
         source_gloss='(adj.) pleasant, happy',notes='仅词项；舒适／愉快与心理喜悦的具体用法未验收',final_semantic_node=None),
    dict(lexeme="'dod chags lang",script='འདོད་ཆགས་ལང་',families=['DESIRE_LEXICAL_ONLY'],source='tournadre2003 p323/PDF307',
         source_gloss='(v.) [inv., AD] to feel desire',notes='只有词表框架标注，不当完整欲求句；情欲／一般想要待分',final_semantic_node=None)
])
save('frame_analysis_evidence.json',[
    dict(source_id='tournadre2003',print_page=153,pdf_page=149,page_image='manual_page_images/pdf_149.png',
         source_analysis_summary_zh='affective construction：S为absolutive，O为dative；dga\'“喜欢”列为该类。AD缩写明确指Absolutive–Dative。',
         limitation='保留作者S/O术语，与项目独立语法关系诊断分开；只适用于该来源变体及所述词形'),
    dict(source_id='tournadre2003',print_page=282,pdf_page=269,page_image='manual_page_images/pdf_269.png',
         source_analysis_summary_zh='-pa可名物化整个分句；句法上名物化的动词充当名词头，TB17列于此说明之后。',
         limitation='允许EVENT内容／NP形式编码；不证明语义节点与其他语言完全同义')])

(ROOT/'manual_report_addendum.md').write_text('''
## 标准口语补充的来源范围与覆盖

Tournadre, Nicolas & Sangda Dorje. 2003. *Manual of Standard Tibetan: Language and Civilization*. Charles Ramble译。Snow Lion Publications。已完整下载543页扫描文件；印刷页与PDF页不是固定偏移，以上逐例定位。不把下载完整性当作原书无缺页的证明。

**变体分开：** 导论pp25–26（PDF24–25）明确标准口语以拉萨地区的中央藏语为基础，但作者认为“Lhasa language”过窄，不能代表全部标准口语。TB01–15属Bartee拉萨教材；TB16–19属标准口语补充层。当前只在来源内解释框架，不把两层的差异说成同一方言的自由格交替，也不纳入该书古典藏语附录的例句。

新增喜悦TB16、事件名物化喜悦TB17、爱上人物TB18及想去某地VP背景TB19。TB17是**EVENT内容／NP形式／Y-r／E省略**的有价值候选，但E缺省使它不足以单独建立完整E/Y框架。英语“made me happy”是译法；藏语用`dga' po byung`，没有因英语使役式就编码为藏语CAUS。

词项表还保存`'dod pa khengs`“to be satisfied”（p540/PDF522）、`skyid po`“pleasant, happy”（p139/PDF135）、`'dod chags lang`“to feel desire”[inv., AD]（p323/PDF307）。这些是**仅词汇证据**，其中满意尚无完整句和名词题元框架；没有根据英译自行补句。词表的书面语变体不混为严格口语正例。

本书p153（PDF149）对affective construction明确给出S-ABS／O-DAT，并将`dga'`“喜欢”列于该类；p140（PDF136）词表的AD缩写有这一定义。这是来源作者的语法关系分析，尚未在本项目中独立完成句法诊断；也不跨来源自动替Bartee各句赋格。

两本已用教材均非Mouton，Mouton缺口保持未完成。
''',encoding='utf8')
print('Standard Tibetan supplement: 4 examples; 6 lexemes/expressions including lexical-only entries.')

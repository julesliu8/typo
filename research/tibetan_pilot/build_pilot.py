"""根据已看图核对的拉萨教材页面整理手工转录；OCR文本不用于回构藏文。"""
import json
import hashlib
import sys
from pathlib import Path

if __name__ == '__main__' and '--organize-only' in sys.argv:
    from organize_corpus import organize
    print(json.dumps(organize(), ensure_ascii=False))
    raise SystemExit(0)

import fitz

ROOT=Path(__file__).resolve().parent
PROJECT=ROOT.parents[1]
OUT=PROJECT/'02_语言材料/藏语/藏语心理谓词_首轮语料与标记核查.md'
examples=[]

def add(n,page,loc,lexeme,tib,wylie,english,zh,e,ef,y,yf,gloss,note='',candidate=True,family='WANT'):
    examples.append(dict(id=f'TB{n:02d}',language='Lhasa Tibetan',source_id='bartee2000',
        print_page=page,pdf_page=page+2,source_location=loc,
        page_image=f'page_images/pdf_{page+2:03d}.png',
        transcription=tib,transcription_status='项目据页图手工转录；无藏文Unicode原文可复制',
        wylie_project=wylie,source_translation_en=english,translation_zh=zh,
        translation_status='英语为来源原译；中文、Wylie、分组gloss及E/Y为项目提供',
        gloss_project=gloss,lexeme=lexeme,semantic_family_working=family,
        final_semantic_node=None,comparison_eligible=None,outer_np_form_candidate=candidate,
        experiencer=dict(text=e,flagging=ef,grammatical_relation='待句法诊断；不由格形直接认定主语'),
        target=dict(text=y,flagging=yf,realization='NP' if candidate else 'VP',
                    content_type='INTERROGATIVE_UNRESOLVED' if n in (2,7) else 'ENTITY' if candidate else 'EVENT',
                    grammatical_relation='心理谓词外层对象候选' if candidate else '助动词前动作谓词'),
        scope='外层NP形式候选；语义及题元地位未最终验收' if candidate else '情态背景，不进当前NP表',
        notes=note))

add(1,81,'II.A.1','dgos','ང་མོག་མོག་དགོས།',
    'nga mog mog dgos', 'I want steamed dumplings','我想要蒸饺。',
    'ང་ nga','ZERO','མོག་མོག་ mog mog','ZERO','1SG | dumplings | want',
    '原页体验者后没有la；不为整齐框架擅自补入。食物为实体，不重释为吃。')
add(2,81,'II.A.2','dgos','ཁྱེད་རང་ལ་ག་རེ་དགོས།',
    'khyed rang la ga re dgos','What do you want?','你想要什么？',
    'ཁྱེད་རང་ལ་ khyed rang la','la','ག་རེ་ ga re','ZERO','2SG.HON LA | what | want',
    '疑问代词Y，内容未确定；不能用来填ENTITY或EVENT节点。')
add(3,81,'II.A.3','dgos','ཁོང་ལ་ཆང་དགོས་རེད།',
    'khong la chang dgos red','He wants some beer','他想要一些酒。',
    'ཁོང་ལ་ khong la','la','ཆང་ chang','ZERO','3SG LA | barley.beer | want AUX',
    '来源英译beer，chang为青稞酒；red另记为谓词末成分，不是名词标记。')
add(4,131,'I.A.2','dgos','ང་ཐུག་པ་དགོས་ཡོད།',
    'nga thug pa dgos yod','I want some noodle soup','我想要一些面汤。',
    'ང་ nga','ZERO','ཐུག་པ་ thug pa','ZERO','1SG | noodle.soup | want AUX',
    '原页E无la，保留dgos yod原形，不与TB01差异静默归一。')
add(5,131,'I.A.3','dgos','ཁོང་ལ་ཆང་དཀར་ཡོལ་གང་དགོས་རེད།',
    'khong la chang dkar yol gang dgos red','He wants a cup/bowl of barley beer',
    '他想要一杯／碗青稞酒。','ཁོང་ལ་ khong la','la',
    'ཆང་དཀར་ཡོལ་གང་ chang dkar yol gang','ZERO','3SG LA | barley.beer porcelain.cup one.full | want AUX',
    '量词／容器结构属Y内部，外层Y仍无格标记。')
add(6,131,'I.A.4','dgos','ང་ཤ་མ་དགོས།',
    'nga sha ma dgos',"I don't want meat",'我不想要肉。','ང་ nga','ZERO',
    'ཤ་ sha','ZERO','1SG | meat | NEG want','否定与ma原形保留；肉为实体。')
add(7,131,'I.A.1','dgos','ཁྱེད་རང་ག་རེ་དགོས་ཡོད།',
    'khyed rang ga re dgos yod','What do you want?','你想要什么？',
    'ཁྱེད་རང་ khyed rang','ZERO','ག་རེ་ ga re','ZERO','2SG.HON | what | want AUX',
    '与TB02同一教材有la／零E两种表形，末尾也不同；尚未证明可自由交替或排除教材简化因素。')
add(8,82,'Dialogue Two，Anna末句；英译p83','dga\' po',
    'ཡོང་ང་། ང་མོག་མོག་ལ་དགའ་པོ་ཞེ་དྲགས་ཡོད།',
    "yong nga / nga mog mog la dga' po zhe drags yod",'Sure, I like momos very much.',
    '好的，我非常喜欢饺子。','ང་ nga','ZERO','མོག་མོག་ལ་ mog mog la','la',
    'sure | 1SG | dumplings LA | fond very AUX','同一食物词mog mog在TB01想要例为零标记，在此喜欢例带la；这是一组可继续核查的语义／框架对照。',family='LIKE')
add(9,87,'Some useful phrases，1',"dga' po",'ང་སི་པན་ལ་དགའ་པོ་རང་མེད།',
    "nga si pan la dga' po rang med","I don't like hot pepper very much",'我不太喜欢辣椒。',
    'ང་ nga','ZERO','སི་པན་ལ་ si pan la','la','1SG | hot.pepper LA | fond RANG NEG.EXIST',
    '保留原页si pan拼法及rang med；项目不把rang直译成固定程度范畴。原译是“不太喜欢”。',family='LIKE')
add(10,87,'Some useful phrases，2',"dga' po",'ང་སི་པན་ལ་དགའ་པོ་ཡོད།',
    "nga si pan la dga' po yod",'I like hot pepper','我喜欢辣椒。',
    'ང་ nga','ZERO','སི་པན་ལ་ si pan la','la','1SG | hot.pepper LA | fond AUX',family='LIKE')
add(11,136,'III.A.2',"dga' po",'ག་རེ་རེད་ཟེར་ན་ང་བོད་ལ་དགའ་པོ་ཡོད།',
    "ga re red zer na nga bod la dga' po yod",'Because I like Tibet','因为我喜欢西藏。',
    'ང་ nga','ZERO','བོད་ལ་ bod la','la','because | 1SG | Tibet LA | fond AUX',
    '回答“为什么去西藏”；目标dga\' po内部对象仍是地方实体NP。整句作原因回答不使bod成为事件从句。',family='LIKE')
add(12,144,'I.B.4',"dga' po byed",'ཁོང་གིས་ངར་དགའ་པོ་བྱེད་ཀྱི་ཡོག་རེད།',
    "khong gis ngar dga' po byed kyi yog red",'He likes me','他喜欢我。',
    'ཁོང་གིས་ khong gis','gis (ERG)','ངར་ ngar','-r',
    '3SG ERG | 1SG.R | fond do IPFV AUX',
    '原页为ngar（nga+r），不是零标记；末尾印作yog red，未改为yod red。byed构式位于verbalizer一节，章说明涉及“表现／做出”某状态；意向行为与内在喜欢的关系待核，不能自动当作dga\' po静态句的格交替或使役。',family='LIKE_BEHAVIOUR_BOUNDARY')
add(13,82,'II.B.2','dgos','ང་འགྲོ་དགོས་ཡོད།',
    "nga 'gro dgos yod",'I need to go','我需要走。','ང་ nga','ZERO','འགྲོ་ \'gro','VP',
    '1SG | go | need AUX','教材明确列在need/should辅助用法；不冒充想要事件NP。',False,'NECESSITY')
add(14,81,'II.B.1','dgos','ཆུ་གྲང་མོ་འཐུང་དགོས་མེད།',
    "chu grang mo 'thung dgos med","(I) shouldn't drink cold water",'（我）不应该喝冷水。',
    '省略','UNEXPRESSED','འཐུང་ \'thung及其宾语','VP','cold.water | drink | need NEG.AUX',
    '来源归should/need用法。chu grang mo是喝的对象，不是dgos外层NP欲求对象。',False,'NECESSITY')
add(15,131,'I.B.2','dgos','ཁོང་ཁ་ལག་ཟ་དགོས་རེད།',
    'khong kha lag za dgos red','She should eat','她应该吃饭。','ཁོང་ khong','ZERO',
    'ཁ་ལག་ཟ་ kha lag za','VP','3SG | food eat | need AUX',
    '保留原译She，不由khong推定性别；食物属于嵌入吃的论元。',False,'NECESSITY')

extra_path=ROOT/'manual_examples_verified.json'
if extra_path.exists():examples.extend(json.loads(extra_path.read_text(encoding='utf8')))

def save(name,data):
    (ROOT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

meta=json.loads((ROOT/'bartee_small_ranges_source.json').read_text(encoding='utf8'))
sources=[dict(id='bartee2000',authors=['Ellen Bartee','Nyima Droma'],year=2000,
    title='A Beginning Textbook of Lhasa Tibetan',publisher='National Press for Tibetan Studies',
    edition='2000修订再版；版权页记1999初版Summer Institute of Linguistics',
    isbn='7-80057-430-X/G.19',mouton=False,pdf_file='bartee_lhasa.pdf',pdf_pages=274,
    print_pdf_mapping='正文印刷页+2=PDF页；前言vii=PDF9',url=meta['url'],
    sha256=meta['sha256'],reading_status='标题／版权／前言与本报告所引目标页已看图核读',
    variety_evidence='前言PDF9：Central dialect，特别是Lhasa及周围；目标是Lhasa variety',
    access_record='bartee_small_ranges_source.json'),
    dict(id='zeisler2004',author='Bettina Zeisler',title='Relative Tense and Aspectual Values in Tibetan Languages',
         year=2004,publisher='Mouton de Gruyter',doi='10.1515/9783110908183',mouton=True,
         reading_status='仅核书目，现代拉萨章469–525目标原页未读'),
    dict(id='yukawa2017',author='Yasutoshi Yukawa',year=2017,title='Lhasa Tibetan predicates',pages='187–224',
         doi='10.1515/9783110473742-007',mouton=True,reading_status='SOAS手稿地址已定位，直连及7897均403；未读正文')]
if (ROOT/'manual_source_verified.json').exists():sources.append(json.loads((ROOT/'manual_source_verified.json').read_text(encoding='utf8')))
save('sources.json',sources);save('examples.json',examples)
candidates=[e for e in examples if e['outer_np_form_candidate']]
save('current_comparison_examples.json',candidates)
save('background_and_boundary_examples.json',[e for e in examples if not e['outer_np_form_candidate']])
lexemes=[dict(lexeme='dgos',script='དགོས་',families=['WANT','NEED/SHOULD'],source='bartee2000 pp81,131',
    notes='带名词欲求与辅助情态分开，E有la／零分布待核',final_semantic_node=None),
    dict(lexeme="dga' po",script='དགའ་པོ་',families=['LIKE','HAPPY lexical gloss'],source='bartee2000 p83 vocabulary25, p87 examples',
    notes='本轮句例支持喜欢；词表写happy不等于已取得独立喜悦句',final_semantic_node=None),
    dict(lexeme="dga' po byed",script='དགའ་པོ་བྱེད་',families=['LIKE_BEHAVIOUR_BOUNDARY'],source='bartee2000 p144 I.B.4',
    notes='E-ERG／Y-r；行为与状态关系待核，分构式记录',final_semantic_node=None)]
if (ROOT/'manual_lexemes_verified.json').exists():lexemes.extend(json.loads((ROOT/'manual_lexemes_verified.json').read_text(encoding='utf8')))
save('lexemes.json',lexemes)
# 分来源阅读稿、覆盖统计与例号索引在原始校验后统一生成。

doc=fitz.open(ROOT/'bartee_lhasa.pdf')
assert len(doc)==274
assert hashlib.sha256((ROOT/'bartee_lhasa.pdf').read_bytes()).hexdigest()==meta['sha256']
pdf_checks=[]
for source in sources:
    if not source.get('pdf_file'):continue
    path=ROOT/source['pdf_file']
    parsed=fitz.open(path)
    assert len(parsed)==source['pdf_pages']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==source['sha256']
    pdf_checks.append(dict(file=source['pdf_file'],pages=len(parsed),sha256=source['sha256'],matches_download_record=True))
for e in examples:assert (ROOT/e['page_image']).exists(),e['id']
assert len({e['id'] for e in examples})==len(examples)
save('validation.json',dict(pdf_pages=274,pdf_sha256_matches_download_record=True,pdf_files=pdf_checks,
    all_example_page_images_exist=True,all_final_nodes_null=all(e['final_semantic_node'] is None for e in examples),
    example_ids_unique=True,examples=len(examples),np_candidates=len(candidates),
    transcription_check='Bartee与Tournadre所有所引例页及相关词表、语言范围说明已看图；藏文为项目手工转录，未进行第二人复核'))
from organize_corpus import organize
print(json.dumps(organize(), ensure_ascii=False))

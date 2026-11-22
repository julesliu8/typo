from pathlib import Path
import json,copy,hashlib,csv,collections
P=Path(__file__).resolve().parents[3]; R=P/'research/tibetan_pilot'; O=R/'round2'; O.mkdir(exist_ok=True)
def read(p): return json.loads(p.read_text())
def write(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
old=read(R/'examples.json'); proposals=read(O/'existing_gloss_proposals.json'); glosses={x['id']:x for x in proposals['records']}
rows=copy.deepcopy(old)
for x in rows:
 g=glosses[x['id']]
 x['gloss_first_round']=x['gloss_project'];x['segmentation_project']=g['segmentation'];x['gloss_project']=g['gloss'];x['gloss_notes_round2']=g['notes'];x['page_image_rechecked_round2']=g['page_image_rechecked_this_round']
 x['translation_status']='英语为来源原译；藏文据页图转录，Wylie、逐词gloss、中译及E/Y为项目分析'
# Normalize analyzed auxiliary labels, retaining old field and proposal record.
 for a,b in [('NEG.EXIST','NEG.EXIST'),('YOD','AUX.EGO'),('RED','AUX.ASSERT'),('BYUNG','AUX.PST.EGO.RECP'),('YOG','AUX.YOG'),('RANG','LIM')]:
  x['gloss_project']=' '.join(b if w==a else w for w in x['gloss_project'].split())
 x['gloss_notes_round2']=x['gloss_notes_round2'].replace('red 保留形式标签','red 本轮标AUX.ASSERT').replace('yod 保留形式标签','yod 本轮标AUX.EGO').replace('byung 保留形式标签','byung 本轮标AUX.PST.EGO.RECP').replace('rang 先用形式标签；其程度／限制作用未在本轮强行归为固定范畴。','rang 本轮据同教材p112/PDF114的明文说明标LIM。')
 x['round']=1
 if x['id']=='TB17':
  x['first_round_source_fields']={k:copy.deepcopy(x[k]) for k in ['transcription','wylie_project','experiencer']}
  x['transcription']='ཨང་དང་པོ་ཐོབ་པ་དེར་ང་དགའ་པོ་བྱུང་།'
  x['wylie_project']="ang dang po thob pa der nga dga' po byung"
  x['segmentation_project']="ang dang_po thob pa de-r nga dga'_po byung"
  x['gloss_project']='rank first obtain NMLZ DEM-R 1SG happy AUX.PST.EGO.RECP'
  x['experiencer']={'text':'ང་ nga','flagging':'ZERO','grammatical_relation':'显现的体验者NP；不由零标记直接指派主语'}
  x['gloss_notes_round2']='本轮直接复看PDF269原页细节，de-r与dga’ po之间清楚有nga“我”；首轮转录及初次gloss建议漏写。获得第一名者未在藏文独立显现；体验者为显现的nga-Ø。pa名物化事件，de-r为外层-r。'
  x['notes']='来源原译made me happy不自动说明藏文有CAUS形态；本例保留事件名物化Y-r。首轮漏掉显现E nga，本轮据图修正。'
for i,a in enumerate(read(O/'agent_gap_findings.json')['candidates'],20):
 x=copy.deepcopy(a);x['id']=f'TB{i:02}';x.pop('candidate_id');x['round']=2
 x['segmentation_project']=' '.join(t['wylie'].replace(' ','_') for t in x['tokens'])
 x['gloss_project']=' '.join(t['gloss'] for t in x['tokens']).replace('NEG.AUX.EGO','NEG.EXIST').replace('RANG','LIM')
 if i==22:x['gloss_project']=x['gloss_project'].replace('AUX.SENS','AUX.TEST')
 x['outer_np_form_candidate']=True;x['target']['realization']='NP'
 x['target']['nominalization']='yag' if i in [20,21] else None
 x['notes']=x.pop('nominalization_evidence','')+' '+x['scope'];x['page_image_rechecked_round2']=True
 x['transcription_status']='项目据原PDF页图手工转录';x['translation_status']='英语为来源原译；Wylie、gloss、中译与E/Y为项目分析'
 rows.append(x)
def add(id,pp,pdf,loc,img,script,wylie,seg,gl,eng,zh,lex,fam,E,Y,form,content,note,candidate=False):
 x=dict(id=id,language='Lhasa Tibetan' if 'bartee' in img else 'Standard Spoken Tibetan supplement',source_id='bartee2000' if 'bartee' in img else 'tournadre2003',print_page=pp,pdf_page=pdf,source_location=loc,page_image=img,transcription=script,wylie_project=wylie,segmentation_project=seg,gloss_project=gl,source_translation_en=eng,translation_zh=zh,lexeme=lex,semantic_family_working=fam,final_semantic_node=None,comparison_eligible=None,outer_np_form_candidate=candidate,experiencer=E,target=dict(Y,realization=form,content_type=content),notes=note,scope='外层NP形式候选；语义及题元地位待验收' if candidate else '背景；不进入当前外层NP形式候选',round=2,page_image_rechecked_round2=True,transcription_status='项目据原PDF页图手工转录',translation_status='英语为来源原译；Wylie、gloss、中译与E/Y为项目分析')
 rows.append(x)
add('TB23',223,216,'16.3.1 开头第二例','round2/page_images/tournadre_pdf_216.png','ངར་ཇ་མི་དགོས།','ngar ja mi dgos','nga-r ja mi dgos','1SG-R tea NEG want',"I don't want any tea.",'我不想要茶。','dgos','WANT',dict(text='ངར་ nga-r',flagging='-r'),dict(text='ཇ་ ja',flagging='ZERO'),'NP','ENTITY','标准口语实体例。印刷222/PDF215明说主谓词dgos取与格体验者、通格对象；不据此补改Bartee原文的零标记。来源也区分无助动词偏WANT、有助动词偏NEED，不能将两教材差异直接解释为同义自由交替。',True)
add('TB24',291,278,'26.3.1 关系从句；仅分析原句中的实际片段','round2/love_pdf278.png','ཁོང་དགའ་སའི་བུ་མོ་',"khong dga' sa'i bu mo","khong dga' sa-'i bu_mo",'3SG love NMLZ-GEN girl','The girl he loved is already married.','他所爱的姑娘（来源全句：他所爱的姑娘已经结婚了）。',"dga'",'LOVE_RELATIVE_CONTEXT',dict(text='ཁོང་ khong',flagging='ZERO'),dict(text='བུ་མོ་ bu mo（关系化中心语）',flagging='RELATIVIZED_UNRECOVERABLE'),'RELATIVE_HEAD','ENTITY',"实际片段，未将来源全句末尾补入标注行。sa为关系名物化成分，'i是连接中心语的属格；不是Y的与格。原译支持人际love背景，但未显现完整非关系句的Y格，不能用中心语在主句中的形式反推心理谓词Y零格。dga'与dga' po另列，不据此自动建立同义关系。")
add('TB25',75,77,'I.A.2 量词例','round2/page_images/bartee_pdf_077.png','ང་རྒྱ་མ་དོ་ཉོ་དགོས།','nga rgya ma do nyo dgos','nga rgya_ma do nyo dgos','1SG half.kilogram two.MEAS buy want','I want to buy one kilo','我想买一公斤。','dgos','WANT',dict(text='ང་ nga',flagging='ZERO'),dict(text='རྒྱ་མ་དོ་ཉོ་ rgya ma do nyo',flagging='NOT_APPLICABLE_VP'),'VP','EVENT','教材英译明确为want；全句没有pa/yag等事件名物化。rgya ma为半公斤单位，do为该计量结构中的“两”，两份合一公斤。不要凭英译one补藏语数词“一”；量词NP是买的内部对象，不是外层实体WANT。')
rows.sort(key=lambda x:int(x['id'][2:]));new=[x for x in rows if x['round']==2]
write(O/'examples.json',new);write(O/'all_examples_with_gloss.json',rows)
write(O/'current_np_form_candidates.json',[x for x in rows if x['outer_np_form_candidate']]);write(O/'background_examples.json',[x for x in rows if not x['outer_np_form_candidate']])
# Curated pair table: source/lexeme remain separate; no final node assignments.
table=[
 dict(source='Bartee拉萨',lexeme='dgos（WANT）',entity='E-Ø／la；Y-NP-Ø（TB01、03–06）',event_np='? 尚无可靠例',event_vp='E-Ø；V dgos（TB25）',limit='TB02、07疑问内容未定；TB13–15为NEED/SHOULD背景'),
 dict(source='Bartee拉萨',lexeme="dga’ po（LIKE）",entity='E-Ø；Y-NP-la（TB08–11、22）',event_np='E-Ø；[V-yag]-la（TB20–21）',event_vp='—',limit='两类内容的E-Ø/Y-la相同；不证明所有助动词、时体及否定形式相同'),
 dict(source='Bartee拉萨',lexeme="dga’ po byed",entity='E-gis；Y-NP-r（TB12）',event_np='?',event_vp='—',limit='行为表达边界，不能当静态dga’ po的自由格交替'),
 dict(source='Tournadre标准口语',lexeme='dgos（WANT）',entity='E-r；Y-NP-Ø（TB23）',event_np='?',event_vp='未补到同源WANT事件例',limit='作者主谓词框架DAT/ABS；无助动词WANT与有助动词NEED有倾向差异'),
 dict(source='Tournadre标准口语',lexeme="’dod（WANT）",entity='? 来源将其列为情态辅助',event_np='?',event_vp='E-Ø；V ’dod yod（TB19）',limit='Kailash-r是嵌入“去”的方向标记'),
 dict(source='Tournadre标准口语',lexeme="dga’ po byung（HAPPY）",entity='?',event_np='E-Ø；[V-pa de]-r（TB17）',event_vp='—',limit='TB16显现E-Ø但无Y；TB17同样显现E-Ø，因果/题元地位仍待核'),
 dict(source='Tournadre标准口语',lexeme="sems pa shor（爱上）",entity='E省略；Y-NP-r（TB18）',event_np='?',event_vp='—',limit='变化义及推断结构，与静态LOVE分别保存'),
 dict(source='Tournadre标准口语',lexeme="dga’（人际LOVE语境）",entity='关系化人物中心语（TB24）；Y格不可恢复',event_np='?',event_vp='—',limit='仅关系结构背景，不作为已补齐的外层NP格框架'),
 dict(source='Tournadre词表',lexeme="’dod pa khengs（满意）",entity='?',event_np='?',event_vp='?',limit='仅词表，未获完整句，不能从英文satisfied造例'),
 dict(source='Tournadre词表',lexeme="skyid po；’dod chags lang",entity='?',event_np='?',event_vp='?',limit='分别为pleasant/happy、feel desire；仅词表，无E/Y句例'),
]
write(O/'entity_event_table.json',table)
with (O/'实体事件对照表.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['source','lexeme','entity','event_np','event_vp','limit']);w.writeheader();w.writerows(table)
# Flat corpus spreadsheet-compatible export, all glosses visible.
cols=['id','source_id','lexeme','transcription','wylie_project','segmentation_project','gloss_project','source_translation_en','translation_zh','E_flagging','Y_flagging','content_type','realization','print_page','pdf_page','notes']
with (O/'藏语逐例语料表.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=cols);w.writeheader()
 for x in rows:
  y={k:x.get(k,'') for k in cols};y.update(E_flagging=x['experiencer']['flagging'],Y_flagging=x['target']['flagging'],content_type=x['target']['content_type'],realization=x['target']['realization']);w.writerow(y)
# Report with paired lines padded by gloss token lengths.
def aligned(seg,gl):
 a,b=seg.split(),gl.split();assert len(a)==len(b),(seg,gl)
 widths=[max(len(x),len(y))+2 for x,y in zip(a,b)]
 return '\n'.join(''.join(x.ljust(w) for x,w in zip(z,widths)).rstrip() for z in [a,b])
def c(s):return str(s).replace('|','／').replace('\n',' ')
lines=['# 藏语心理谓词：逐词 gloss、实体／事件补例与对照表','',
'整理于2026-11-18，资料已保存到本机项目。接续首轮TB01–TB19；本稿复列全部旧例的逐词标注，并新增TB20–TB25，合计25条记录（TB24为实际片段，其余保留来源完整例句／对话发言）。首轮原数据保留，第二轮合并数据另存；TB17据原页补回首轮漏转的体验者nga，勘误单独记录。','',
'**本轮补上dga’ po“喜欢”的事件名物化NP侧**（TB20–21），并增加同教材实体对照TB22、标准口语WANT实体TB23、静态人际LOVE语境片段TB24及WANT事件VP例TB25。WANT事件NP、HAPPY普通实体NP、LOVE完整非关系句的双侧框架及满意完整句仍未取得可靠证据；问号表示未知。','',
'## 实体／事件工作表','',
'E＝体验者；Y＝心理谓词外层对象／刺激候选；Ø＝显现NP无显性格；“E省略”不等于E-Ø。ENTITY/EVENT记录内容，NP/VP记录形式。普通实体不重释成隐含事件；嵌入论元格不作外层Y格。两本教材分来源保留，最终语义节点与准入字段均保持null。词义允许重叠，这张表不要求LIKE/LOVE/WANT/HAPPY互斥。','',
'|来源|词项／表达|实体内容：E／Y|事件名物化NP：E／Y|事件VP（另列）|限制／待补|','|---|---|---|---|---|---|']
for t in table:lines.append('|'+ '|'.join(c(t[k]) for k in ['source','lexeme','entity','event_np','event_vp','limit'])+'|')
lines += ['', '当前18条外层NP形式候选、7条VP／无Y／关系化背景。形式候选含内容未定、变化义或题元地位待核的记录，不等于18条完成语义验收的正例。共有7个有例表达，另有3个仅词表词项。', '',
'|工作意义|实体侧|事件侧|本轮进展|','|---|---|---|---|',
'|LIKE|有普通NP-la|有[V-yag]-la（TB20–21）|同一Bartee子库的双侧已补齐|',
'|WANT|有普通NP-Ø|VP有TB19、25；事件NP仍?|明确VP与NP边界，新增标准口语实体对照|',
'|LOVE／爱上|TB18是变化义；TB24是静态人际语境背景|?|不能据关系中心语推出Y格，也不把爱上直接合并静态爱|',
'|HAPPY|?|TB17事件NP-r；TB16无刺激Y|保留既有事件证据；实体侧待补|','',
'## 来源与gloss约定','',
'- **Bartee & Nyima Droma (2000)**，*A Beginning Textbook of Lhasa Tibetan*，National Press for Tibetan Studies。[PDF](../../research/tibetan_pilot/bartee_lhasa.pdf)，正文印刷页＋2＝PDF页。19条记录。',
'- **Tournadre & Sangda Dorje (2003)**，*Manual of Standard Tibetan: Language and Civilization*，Charles Ramble译，Snow Lion。[PDF](../../research/tibetan_pilot/tournadre2003.pdf)，页码逐例对应。6条记录；标准口语以拉萨地区为基础，作者明确不等同严格拉萨城市方言（pp25–26/PDF24–25）。',
'- 两书均非Mouton；Zeisler2004、Yukawa2017仍只核到书目／目标地址，未据未读正文采例。Mouton来源要求没有因此完成。',
'- 藏文据原页图转录；英语为来源原译。Wylie、切分、gloss、中译和E/Y分析由项目提供。下划线连接多音节词汇单位，连字符标可分析边界，点连接同词位特征；不把词汇名词中的pa都切作名物化。',
'- LA＝la形式，R＝附着-r形式（同属la-don系列，具体作用依构式）；ERG＝gis格形，GEN＝属格，NMLZ＝名物化，NEG＝否定，LIM＝限制成分rang（Bartee p112/PDF114解释“not too X”），COND＝条件。',
'- AUX.EGO＝yod自我性助动词；AUX.ASSERT＝red陈述助动词；AUX.PST.EGO.RECP＝byung过去／自我性／感受性助动词（Tournadre p147/PDF143）。AUX.TEST＝’dug见证式；AUX.YOG保留TB12原页yog形式，不静默改拼写。自我性不等于动词人称一致。IPFV＝未完成结构中的kyi；YANG保留TB18语篇成分，未强定功能。',
'- 首轮分组gloss和本轮逐词gloss分别保留；MEAS＝计量形式；TB25的two.MEAS记录教材do“两”的计量用法。red/yod等的功能标签用于本例结构，不声称该词在所有语境只有这一功能。',
'', '## 逐例材料','']
# Source split, with new evidence shown before old examples per source.
for sid,label in [('bartee2000','Bartee拉萨教材子库'),('tournadre2003','Tournadre标准口语补充子库')]:
 lines += ['### '+label,'']
 for x in [z for z in rows if z['source_id']==sid]:
  y_label=('外层标记 `'+x['target']['flagging']+'`') if x['target']['realization']=='NP' else ('实现类型 `'+x['target']['realization']+'`；不据此指派外层Y格')
  lines += [f"<a id=\"{x['id'].lower()}\"></a>",'',f"#### {x['id']}　{x['lexeme']}｜{x['target']['content_type']}／{x['target']['realization']}"+('（本轮新增）' if x['round']==2 else ''),'',x['transcription'],'','Wylie：`'+x['wylie_project']+'`','', '```text',aligned(x['segmentation_project'],x['gloss_project']),'```','',f"来源英译：{x['source_translation_en']}",'',f"中译：{x['translation_zh']}",'',f"来源：{'Bartee & Nyima Droma 2000' if sid=='bartee2000' else 'Tournadre & Sangda Dorje 2003'}，印刷p{x['print_page']}／PDF{x['pdf_page']}，{x['source_location']}；[原页图](../../research/tibetan_pilot/{x['page_image']})。",'',f"E：{x['experiencer']['text']}；标记 `{x['experiencer']['flagging']}`。Y：{x['target']['text']}；{y_label}。",'',x.get('notes','')]
  if x.get('gloss_notes_round2'):lines += ['', '标注说明：'+x['gloss_notes_round2']]
  lines += ['']
lines += ['## 本轮补例依据与仍缺材料','',
'1. TB20–21的NP分析有藏语形式和教材明文依据：Bartee p112/PDF114的“Two functions of yag”明确说yag可“change a verb to a noun”；TB20正是其第一例。TB21同课对话实际出现[V-yag]-la。英语to并非判为NP的依据。TB22与TB20同页，实体“酒”和“喝酒”分别保存；两例人称／否定／信息来源不同，不宣称为最小对照实验。','',
'2. Tournadre p222/PDF215明确说主谓词dgos的体验者为与格、对象为通格，p223/PDF216给TB23。Bartee TB01、04、06等表面没有la，原样保留；两来源及助动词、意义差别需要分别解释。','',
'3. TB25的WANT事件VP有来源藏句及明确英译，故不把所有V dgos都写成NEED。反过来，TB13–15的need/should也不改成WANT；同形词按具体来源用法区分。','',
'4. TB24补充人际love语境，但目标为关系化中心语，未获完整外层Y格。此例不能补齐静态LOVE的实体格框架，更不能据此填事件侧。','',
'5. TB17勘误：PDF269原页在de-r后、dga’ po前清楚有nga“我”，首轮转录和初版gloss建议漏写；本轮补回，并把E由省略改为显现零标记。原19条文件原样保留，第二轮数据存首轮字段及改正依据。','',
'6. 两教材抽取文本全文检索happy/love/like/want/satisfied及相关词项后复看候选页：HAPPY已见TB16无Y、TB17事件NP；满意见词表p540/PDF522与p516/PDF498，未找到能恢复完整E/Y的句例。只含英语“Translate into Tibetan”的练习不自行翻译补句；文言附录的例不混入标准口语。外部检索有连接／限流失败，记录见[补检记录](../../research/tibetan_pilot/round2/external_search.json)。未找到不表示语言中不存在。','',
'## 数据与本机存档','',
'- [Excel对照与逐例gloss](../../outputs/01a1de2d-43be-7951-ba62-602845f1c9cf/藏语心理谓词_实体事件对照与逐例gloss.xlsx)，含两张工作表。',
'- [25条逐词标注合并表](../../research/tibetan_pilot/round2/all_examples_with_gloss.json)、[新增6条](../../research/tibetan_pilot/round2/examples.json)、[逐例CSV](../../research/tibetan_pilot/round2/藏语逐例语料表.csv)。',
'- [实体／事件对照CSV](../../research/tibetan_pilot/round2/实体事件对照表.csv)、[18条NP形式候选](../../research/tibetan_pilot/round2/current_np_form_candidates.json)、[7条背景](../../research/tibetan_pilot/round2/background_examples.json)。',
'- [首轮分来源稿](藏语心理谓词_首轮语料与标记核查.md)、[核查结果](../../research/tibetan_pilot/round2/validation.json)、[本机导入记录](../../research/tibetan_pilot/round2/local_import.json)。原PDF、逐页文本、核页图与来源记录仍在同一批次目录。','']
(P/'02_语言材料/藏语/藏语心理谓词_逐词标注与实体事件补例_第二轮.md').write_text('\n'.join(lines))
# Source inventory update for the second round only.
lex=read(R/'lexemes.json');lex.append(dict(lexeme="dga'",script='དགའ་',families=['LOVE_RELATIVE_CONTEXT'],source='tournadre2003 p291/PDF278',notes='TB24实际关系片段，非完整外层格框架',final_semantic_node=None));write(O/'lexemes.json',lex)
# Verify counts, data preservation, morphology alignment, and source images.
assert len(rows)==25 and len(new)==6
for x in rows:
 a=x['segmentation_project'].split();b=x['gloss_project'].split();assert len(a)==len(b),x['id'];assert all(i.count('-')==j.count('-') for i,j in zip(a,b)),x['id'];assert (R/x['page_image']).exists(),x['page_image'];assert x['comparison_eligible'] is None and x['final_semantic_node'] is None
for original in old:
 target=next(x for x in rows if x['id']==original['id'])
 for key in ['transcription','wylie_project','source_translation_en','source_id','print_page','pdf_page','experiencer','target']:
  if original['id']=='TB17' and key in ['transcription','wylie_project','experiencer']: continue
  assert original[key]==target[key],(original['id'],key)
meta=read(R/'sources.json');checks=[]
for s in meta:
 if s.get('pdf_file'):
  p=R/s['pdf_file'];h=hashlib.sha256(p.read_bytes()).hexdigest();assert h==s['sha256'];checks.append(dict(file=s['pdf_file'],bytes=p.stat().st_size,sha256=h))
validation=dict(date='2026-11-18',records=25,new_records=6,np_form_candidates=18,background=7,by_source=dict(collections.Counter(x['source_id'] for x in rows)),content_types=dict(collections.Counter(x['target']['content_type'] for x in rows)),unique_ids=True,token_and_hyphen_alignment=True,all_page_images_present=True,original_19_files_preserved=True,source_field_corrections=["TB17:补回原页显现的nga；E改为ZERO"],all_final_nodes_and_eligibility_null=True,pdf_hashes=checks)
write(O/'validation.json',validation)
write(O/'local_import.json',dict(date='2026-11-18',destination=str(R),source_host='codex-windows-native',source_path=r'D:\Users\jim\Documents\FUDAN\project\typology',archive_sha256='f47cadfa32d6b2372154488df82f938a26b0bcf18f88a7af15cf1fbdb4c60759',archive_bytes=83027774,excluded_from_copy=['download_parts/','manual_download_parts/','__pycache__/'],source_changed=False,pdfs=checks,note='源端分片与原工作树未清理；本机不复制下载分片，不将Windows维护记录中的分片存在状态误认为本机状态。',git_fetch='通过7897读取远端，HEAD与origin/main差异0/0；本轮文件尚未提交推送'))
write(O/'source_corrections.json',[dict(id='TB17',source_id='tournadre2003',print_page=282,pdf_page=269,page_image='manual_page_images/crop_269_detail.png',first_round={k:read(R/'examples.json')[16][k] for k in ['transcription','wylie_project','experiencer']},corrected={k:next(x for x in rows if x['id']=='TB17')[k] for k in ['transcription','wylie_project','experiencer']},reason='原页de-r后有明确nga，首轮及第一版gloss审核漏转；本轮直接看图修正')])
print(json.dumps(validation,ensure_ascii=False,indent=2))

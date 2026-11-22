"""从现有逐例数据重建分来源阅读稿；不下载、不改写原句或准入判定。"""
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[1]
OUT = PROJECT / '02_语言材料/藏语/藏语心理谓词_首轮语料与标记核查.md'
DATE = '2026-11-18'
SOURCE_ORDER = ['bartee2000', 'tournadre2003']
SOURCE_LABELS = {
    'bartee2000': 'Bartee拉萨教材子库',
    'tournadre2003': 'Tournadre标准口语补充子库',
}
SOURCE_ANCHORS = {'bartee2000': 'bartee-corpus', 'tournadre2003': 'standard-corpus'}
CONTENT_LABELS = {
    'ENTITY': '实体', 'EVENT': '事件',
    'INTERROGATIVE_UNRESOLVED': '疑问内容未定', 'UNEXPRESSED': '未显现',
}
FAMILY_LABELS = {
    'WANT': '想要', 'LIKE': '喜欢', 'HAPPY': '喜悦',
    'NECESSITY': '需要／应该', 'LIKE_BEHAVIOUR_BOUNDARY': '喜欢／行为义边界',
    'FALL_IN_LOVE': '爱上（变化义）',
}
GROUPS = [
    ('entity_np', '普通实体NP记录（形式候选）',
     ['TB01', 'TB03', 'TB04', 'TB05', 'TB06', 'TB08', 'TB09', 'TB10', 'TB11']),
    ('interrogative_np', '疑问NP，内容未定', ['TB02', 'TB07']),
    ('special_np', '义项或体验者实现需另核的NP记录', ['TB12', 'TB17', 'TB18']),
    ('background', 'VP或未显现Y的背景', ['TB13', 'TB14', 'TB15', 'TB16', 'TB19']),
]
REVIEW_NOTES = {
    'TB02': '疑问代词的实体／事件内容未定',
    'TB07': '疑问代词的实体／事件内容未定',
    'TB12': '行为表达与内在喜欢的关系待核；不当作静态句的自由格交替',
    'TB13': 'NEED／SHOULD情态VP，保留为背景',
    'TB14': 'NEED／SHOULD情态VP，内部宾语不当外层Y',
    'TB15': 'NEED／SHOULD情态VP，内部宾语不当外层Y',
    'TB16': '喜悦用法有句例，但未显现刺激Y',
    'TB17': '事件名物化NP；E省略；因果／题元地位待核',
    'TB18': 'E省略；爱上变化义、推断式与静态LOVE的关系待核',
    'TB19': '欲求情态VP；嵌入地点-r不当WANT的外层Y格',
}


def read_json(root, name):
    return json.loads((root / name).read_text(encoding='utf8'))


def write_json(root, name, value):
    path = root / name
    content = json.dumps(value, ensure_ascii=False, indent=2) + '\n'
    if path.exists() and b'\r\n' in path.read_bytes():
        path.write_bytes(content.replace('\n', '\r\n').encode('utf8'))
    else:
        path.write_text(content, encoding='utf8')


def cell(value):
    return str(value).replace('|', '／').replace('\n', ' ')


def refs(ids):
    return '、'.join(f'[{x}](#{x.lower()})' for x in ids) or '—'


def outer_y(row):
    """VP是实现，不是名词题元的格；原始字段留存不改。"""
    form = row['target']['realization']
    if form == 'NP':
        return row['target']['flagging']
    return '不适用（VP）' if form == 'VP' else '无显现Y'


def build_index(examples, lexemes, sources):
    ids = [e['id'] for e in examples]
    assert len(ids) == len(set(ids)), '例号重复'
    classified = [x for _, _, members in GROUPS for x in members]
    assert len(classified) == len(set(classified)), '阅读分组重复'
    assert set(classified) == set(ids), '新例句须先补阅读分组'
    by_id = {e['id']: e for e in examples}
    source_ids = {s['id'] for s in sources}
    assert {e['source_id'] for e in examples} == set(SOURCE_ORDER)
    assert all(e['source_id'] in source_ids for e in examples)
    strata = []
    for source_id in SOURCE_ORDER:
        rows = [e for e in examples if e['source_id'] == source_id]
        strata.append({
            'source_id': source_id, 'label': SOURCE_LABELS[source_id],
            'variety': rows[0]['language'], 'example_ids': [e['id'] for e in rows],
            'np_candidate_ids': [e['id'] for e in rows if e['outer_np_form_candidate']],
            'background_ids': [e['id'] for e in rows if not e['outer_np_form_candidate']],
        })
    groups = []
    for key, label, members in GROUPS:
        if key == 'entity_np':
            assert all(by_id[x]['target']['content_type'] == 'ENTITY' for x in members)
        if key == 'interrogative_np':
            assert all(by_id[x]['target']['content_type'] == 'INTERROGATIVE_UNRESOLVED' for x in members)
        assert all(by_id[x]['outer_np_form_candidate'] == (key != 'background') for x in members)
        groups.append({'id': key, 'label': label, 'example_ids': members})
    with_examples = []
    lexical_only = []
    for lexeme in lexemes:
        matches = [e['id'] for e in examples if e['lexeme'] == lexeme['lexeme']]
        record = {'lexeme': lexeme['lexeme'], 'example_ids': matches}
        (with_examples if matches else lexical_only).append(record)
    assert {e['lexeme'] for e in examples} == {x['lexeme'] for x in with_examples}
    return {
        'schema_version': 1, 'date': DATE,
        'corpus_label': '藏语分来源工作集（拉萨教材／标准口语补充）',
        'example_source': 'examples.json', 'lexeme_source': 'lexemes.json',
        'status': '阅读分类，不是新的逐例准入或最终语义判定；以原例号关联，不复制原句',
        'subcorpora': strata, 'reading_groups': groups,
        'lexemes_with_examples': with_examples, 'lexical_only_entries': lexical_only,
        'review_notes': REVIEW_NOTES,
    }


def render_report(examples, lexemes, sources, frames, index):
    source_by_id = {s['id']: s for s in sources}
    by_id = {e['id']: e for e in examples}
    lines = [
        '# 藏语心理谓词语料：分来源整理稿', '',
        '**首轮历史记录。最新逐词gloss、补例和TB17转录勘误见[第二轮](藏语心理谓词_逐词标注与实体事件补例_第二轮.md); TB17旧版漏nga，不能继续据此认定E省略。**', '',
        '采集日期：2026-11-17–18；整理日期：2026-11-18。保留TB01–TB19原例号、藏文转录、Wylie、来源译文和分析备注。先分两本教材的来源与变体，再在各子库内按用法阅读。藏文为项目据页图手工转录；Wylie、分组gloss、中译及E/Y分析为项目提供，尚无第二人转录复核。', '',
        '**现有19条句例、6个有句例的词项／表达，另有3个仅词表条目。14条外层NP形式候选不等于14条已验收语料。** 全部句例的`comparison_eligible`与`final_semantic_node`仍为`null`。E＝体验者；Y＝外层对象／刺激候选；NP＝名词短语，VP＝动词短语。', '',
        '## 阅读总览', '',
        '|来源子库|句例|NP形式候选|背景|定位与范围|',
        '|---|---:|---:|---:|---|',
    ]
    for s in index['subcorpora']:
        source = source_by_id[s['source_id']]
        lines.append(f"|[{s['label']}](#{SOURCE_ANCHORS[s['source_id']]})|{len(s['example_ids'])}|{len(s['np_candidate_ids'])}|{len(s['background_ids'])}|{cell(s['variety'])}；[PDF](../../research/tibetan_pilot/{source['pdf_file']})|")
    lines += [
        '', '标准口语以拉萨地区中央藏语为基础，但Tournadre明确不等同严格拉萨城市方言（印刷pp25–26／PDF24–25）。两层不能直接合成同一方言的自由格交替证据。', '',
        '|阅读分类|条数|例号|', '|---|---:|---|',
    ]
    for group in index['reading_groups']:
        lines.append(f"|{group['label']}|{len(group['example_ids'])}|{refs(group['example_ids'])}|")
    lines += [
        '', '前三类合计14条形式候选；普通实体的9条也尚未完成语义与题元验收。疑问内容不填实体／事件节点；TB12行为义、TB17事件名物化的题元地位和TB18“爱上”分别复核。', '',
        '## 按来源查看例句', '',
    ]
    for source_id in SOURCE_ORDER:
        rows = [e for e in examples if e['source_id'] == source_id]
        source = source_by_id[source_id]
        translator = f"，译者{source['translator']}" if source.get('translator') else ''
        lines += [f'<a id="{SOURCE_ANCHORS[source_id]}"></a>', '', f'### {SOURCE_LABELS[source_id]}', '',
                  f"{', '.join(source.get('authors', []))}（{source['year']}），*{source['title']}*{translator}，{source['publisher']}。{source['print_pdf_mapping']}。非Mouton。", '']
        if source_id == 'bartee2000':
            lines += ['前言vii／PDF9将范围定位于拉萨及周边中央方言；教材为初学用途。TB01–07为欲求，TB08–11为喜欢，TB12为行为义边界，TB13–15为情态背景。', '']
        else:
            lines += ['本层仅取标准口语及其书写形式，不纳入古典藏语附录。TB16–17为喜悦，TB18为“爱上”，TB19为欲求VP背景。', '']
        lines += ['|例号|词项／工作意义|E表面标记|Y外层标记|Y实现／内容|阅读用途|', '|---|---|---|---|---|---|']
        for e in rows:
            note = REVIEW_NOTES.get(e['id'], '普通实体NP形式候选；语义／题元待验收')
            lines.append(f"|{refs([e['id']])}|{cell(e['lexeme'])}／{FAMILY_LABELS[e['semantic_family_working']]}|{cell(e['experiencer']['flagging'])}|{cell(outer_y(e))}|{e['target']['realization']}／{CONTENT_LABELS[e['target']['content_type']]}|{note}|")
        lines.append('')
        previous_lexeme = None
        for e in rows:
            if e['lexeme'] != previous_lexeme:
                lines += [f"#### {e['lexeme']}：{FAMILY_LABELS[e['semantic_family_working']]}", '']
                previous_lexeme = e['lexeme']
            status = 'NP形式候选，未验收' if e['outer_np_form_candidate'] else '背景，不进入当前NP表'
            lines += [
                f'<a id="{e["id"].lower()}"></a>', '', f"##### {e['id']} · {status}", '',
                e['transcription'], '', f"Wylie（项目）：`{e['wylie_project']}`", '',
                f"来源英译：{e['source_translation_en']}；项目中译：{e['translation_zh']}", '',
                f"分组gloss（项目）：`{e['gloss_project']}`", '',
                f"E：{e['experiencer']['text']}，**{e['experiencer']['flagging']}**；Y／补足内容：{e['target']['text']}，**{outer_y(e)}**。实现：**{e['target']['realization']}**；内容：**{CONTENT_LABELS[e['target']['content_type']]}**。", '',
                f"来源：{e['source_id']}，印刷p{e['print_page']}／PDF{e['pdf_page']}，{e['source_location']}；[核页图](../../research/tibetan_pilot/{e['page_image']})。", '',
                f"核查备注：{e['notes'] or '无附加备注。'}", '',
            ]
    lines += ['## 词项清单：句例与词表分开', '',
              '同根或同一形容成分构成的表达分别计项；6个有句例的词项／表达不是6个已经独立确立的语义节点。', '',
              '|有句例的词项／表达|藏文|例号|范围与限制|', '|---|---|---|---|']
    lexeme_by_name = {x['lexeme']: x for x in lexemes}
    for item in index['lexemes_with_examples']:
        lexeme = lexeme_by_name[item['lexeme']]
        lines.append(f"|{cell(lexeme['lexeme'])}|{lexeme['script']}|{refs(item['example_ids'])}|{cell(lexeme['notes'])}|")
    lines += ['', '|仅词汇证据，无完整句例|藏文|来源释义与定位|限制|', '|---|---|---|---|']
    for item in index['lexical_only_entries']:
        lexeme = lexeme_by_name[item['lexeme']]
        lines.append(f"|{cell(lexeme['lexeme'])}|{lexeme['script']}|{cell(lexeme['source_gloss'])}；{cell(lexeme['source'])}|{cell(lexeme['notes'])}|")
    lines += [
        '', '满意目前只有`\'dod pa khengs`词表线索；`skyid po`的舒适／愉快与心理喜悦、`\'dod chags lang`的情欲与一般欲求，均未完成用法核查。不由英译补造句子或E/Y框架。', '',
        '## 表面标记与来源分析', '',
        '- TB01与TB08使用同一实体`mog mog`（饺子）：想要句Y零标记，喜欢句Y-la；不重释为“吃饺子”的事件，也不把跨词项对照当自由替换实验。',
        '- `dgos`中E零标记与E-la都有实例，谓词末成分也不完全相同。现有教材不足以决定其分布条件。`dga\' po byed`与`dga\' po`分构式记录，不能从E-gis／Y-r直接推出静态喜欢的格交替。',
        '- `ZERO`表示显现成分无格标记；`UNEXPRESSED`表示该成分省略。两者分开。`VP`是补足实现类型；旧数据的`target.flagging="VP"`保留兼容，但本稿不把它当格。',
        '- `la`、`-r`先保留表形。`yod / red / yog red / byung`属于谓词及其末尾成分，不是NP标记；证据性／自我性分析另记。',
        '- 表中的E/Y是分析角色，格形不直接决定主语／宾语。逐例语法关系备注和原有范围判定完整保留在主数据中；省略的E不据助动词补出NP。',
        '- TB17的英语“made me happy”不自动编码为藏语CAUS；原藏语未见使役动词／词缀。TB17、TB18的E均省略，不能据来源英译补出藏语NP来建立完整框架。', '',
        '|来源作者分析|证据位置|适用限制|', '|---|---|---|',
    ]
    for frame in frames:
        lines.append(f"|{cell(frame['source_analysis_summary_zh'])}|{frame['source_id']}，印刷p{frame['print_page']}／PDF{frame['pdf_page']}，[页图](../../research/tibetan_pilot/{frame['page_image']})|{cell(frame['limitation'])}|")
    lines += [
        '', 'Tournadre的AD（Absolutive–Dative）是来源术语，定义另见p140／PDF136。作者S/O分析与本项目的独立诊断分列，不能跨来源替Bartee各句直接赋语法关系。', '',
        '## 来源资格与待补材料', '',
        '|来源|实际使用状态|课程来源要求|', '|---|---|---|',
    ]
    for source_id in SOURCE_ORDER:
        source = source_by_id[source_id]
        lines.append(f"|{source['id']}：{source['title']}|已按所引目标页采例；PDF分别为{source['pdf_pages']}页|非Mouton，作补充证据|")
    for source in sources:
        if source['id'] in SOURCE_ORDER:
            continue
        link = f"[DOI](https://doi.org/{source['doi']})" if source.get('doi') else ''
        lines.append(f"|{source['id']}：{source['title']} {link}|{cell(source['reading_status'])}|Mouton目标正文尚未读，不能计作已经实际使用|")
    lines += [
        '', '当前缺口：拉萨教材子库仍缺明确事件NP例；满意缺完整句；静态LOVE与“爱上”、行为义与喜欢的关系待核；NP格、题元地位及同义构式条件尚待分析。**未完成Mouton目标正文要求，也未完成最终语义节点验收。**', '',
        '## 数据与核查入口', '',
        '- [全部19条逐例数据](../../research/tibetan_pilot/examples.json)为现有主表；[14条形式候选](../../research/tibetan_pilot/current_comparison_examples.json)和[5条背景](../../research/tibetan_pilot/background_and_boundary_examples.json)是同记录筛选视图。',
        '- [阅读分类索引](../../research/tibetan_pilot/corpus_index.json)只保存例号分组和复核提示；[覆盖统计](../../research/tibetan_pilot/coverage.json)、[校验结果](../../research/tibetan_pilot/validation.json)记录来源分层与完整性。',
        '- [采集目录说明](../../research/tibetan_pilot/README.md)提供PDF、核页图、下载与重建入口。', '',
    ]
    report = '\n'.join(lines)
    rendered_ids = re.findall(r'^##### (TB\d+) ·', report, flags=re.M)
    assert len(rendered_ids) == len(set(rendered_ids)) == len(examples)
    assert set(by_id) == set(rendered_ids)
    return report


def organize(root=ROOT, out=OUT, check_pdfs=True):
    examples = read_json(root, 'examples.json')
    lexemes = read_json(root, 'lexemes.json')
    sources = read_json(root, 'sources.json')
    frames = read_json(root, 'frame_analysis_evidence.json')
    candidates = read_json(root, 'current_comparison_examples.json')
    background = read_json(root, 'background_and_boundary_examples.json')
    assert candidates == [e for e in examples if e['outer_np_form_candidate']]
    assert background == [e for e in examples if not e['outer_np_form_candidate']]
    assert all(e['final_semantic_node'] is None and e['comparison_eligible'] is None for e in examples)
    assert all((root / e['page_image']).is_file() for e in examples)
    assert all((root / f['page_image']).is_file() for f in frames)
    if check_pdfs:
        for source in sources:
            if source.get('pdf_file'):
                digest = hashlib.sha256((root / source['pdf_file']).read_bytes()).hexdigest()
                assert digest == source['sha256'], source['id']
    index = build_index(examples, lexemes, sources)
    coverage = read_json(root, 'coverage.json') if (root / 'coverage.json').exists() else {
        'final_semantics_validated': False, 'mouton_target_text_read': False,
        'gaps': ['满意仅词汇，尚无完整句', '标准口语有事件NP喜悦候选，严格拉萨子库仍缺事件NP',
                 '变体范围与同词同义格交替待核', '格形不直接决定语法关系', 'Mouton目标正文待读'],
    }
    coverage.update(
        language='Tibetan (source-stratified working collection)',
        corpus_label=index['corpus_label'], date=DATE,
        examples=len(examples), outer_np_form_candidates=len(candidates),
        background_examples=len(background),
        lexemes_with_examples=len(index['lexemes_with_examples']),
        lexical_only_entries=len(index['lexical_only_entries']),
        reading_class_counts={x['id']: len(x['example_ids']) for x in index['reading_groups']},
        subcorpora=[dict(source_id=s['source_id'], variety=s['variety'],
                        examples=len(s['example_ids']), np_form_candidates=len(s['np_candidate_ids']),
                        background_examples=len(s['background_ids'])) for s in index['subcorpora']],
    )
    report = render_report(examples, lexemes, sources, frames, index)
    validation = read_json(root, 'validation.json')
    validation.pop('pdf_pages', None)
    pdf_files = validation['pdf_files']
    validation.update(
        pdf_pages_by_file={p['file']: p['pages'] for p in pdf_files},
        pdf_pages_total=sum(p['pages'] for p in pdf_files),
        organization_check={
            'date': DATE, 'main_and_subset_records_equal': True,
            'reading_groups_disjoint_and_complete': True,
            'example_source_ids_valid': True,
            'all_comparison_eligible_null': True,
            'all_frame_evidence_images_exist': True,
            'report_example_count': len(examples),
            'pdf_hashes_rechecked': check_pdfs,
            'transcription_rechecked_from_images': False,
        },
    )
    # Finish all checks before replacing the derived outputs.
    write_json(root, 'corpus_index.json', index)
    write_json(root, 'coverage.json', coverage)
    write_json(root, 'validation.json', validation)
    if out.exists() and b'\r\n' in out.read_bytes():
        out.write_bytes(report.replace('\n', '\r\n').encode('utf8'))
    else:
        out.write_text(report, encoding='utf8')
    return {'examples': len(examples), 'np_candidates': len(candidates),
            'background': len(background), 'lexical_only': len(index['lexical_only_entries'])}


if __name__ == '__main__':
    print(json.dumps(organize(), ensure_ascii=False))

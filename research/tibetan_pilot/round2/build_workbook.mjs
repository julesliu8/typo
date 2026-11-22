import fs from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';

const root = fileURLToPath(new URL('../../../', import.meta.url)).replace(/\/$/, '');
const dataRoot = `${root}/research/tibetan_pilot/round2`;
const out = `${root}/outputs/01a1de2d-43be-7951-ba62-602845f1c9cf`;
const table = JSON.parse(await fs.readFile(`${dataRoot}/entity_event_table.json`, 'utf8'));
const examples = JSON.parse(await fs.readFile(`${dataRoot}/all_examples_with_gloss.json`, 'utf8'));
const sources = JSON.parse(await fs.readFile(`${root}/research/tibetan_pilot/sources.json`, 'utf8'));
const wb = Workbook.create();
const summary = wb.worksheets.add('实体事件对照');
const corpus = wb.worksheets.add('逐例gloss');

function base(sheet, range) {
  sheet.showGridLines = false;
  const r = sheet.getRange(range);
  r.format.font = { name: 'Arial', size: 11, color: '#172337' };
  r.format.verticalAlignment = 'center';
  r.format.wrapText = true;
}
function header(sheet, address) {
  sheet.getRange(address).format = {
    fill: '#253B56', font: { name: 'Arial', size: 11, color: '#FFFFFF', bold: true },
    horizontalAlignment: 'center', verticalAlignment: 'center', wrapText: true,
    rowHeight: 32,
  };
}
base(summary, 'A1:F16');
summary.getRange('A1').values = [['藏语心理谓词']];
summary.getRange('A1').format.font = { name: 'Arial', size: 16, bold: true, color: '#253B56' };
summary.getRange('B1').values = [['实体／事件对照，2026-11-18']];
summary.getRange('A3:F3').values = [['来源子库','词项／表达','实体内容：E／Y','事件名物化NP：E／Y','事件VP（另列）','限制／待补']];
summary.getRange('A4:F13').values = table.map(r => [r.source,r.lexeme,r.entity,r.event_np,r.event_vp,r.limit]);
for (let r=4;r<=13;r++) {
  if (r%2===0) summary.getRange(`A${r}:F${r}`).format.fill='#F1F5F9';
}
header(summary, 'A3:F3');
summary.getRange('A4:F13').format.rowHeight=68;
for (const [col,width] of [['A',22],['B',29],['C',40],['D',35],['E',34],['F',55]]) summary.getRange(`${col}1:${col}16`).format.columnWidth=width;
summary.getRange('A15').values=[['说明']];
summary.getRange('B15:F15').values=[['E＝体验者；Y＝外层对象／刺激。','Ø＝显现NP无格；省略≠Ø。','?＝尚未取得证据。','NP与VP分开记录。','TB17已据原页补回nga，E改记Ø。']];
summary.getRange('A15:F15').format.rowHeight=48;
summary.getRange('B16:F16').values=[['25条记录，新增TB20–25。','18条NP形式候选，7条背景。','语义节点及准入均待验收。','两教材变体分开。','双侧已补齐：Bartee dga’ po（LIKE）。']];
summary.getRange('A16:F16').format.rowHeight=48;

const headers=['例号','来源','词项／表达','藏文（据页图）','Wylie','切分','逐词gloss','来源英译','中译','E标记','Y外层标记','内容','实现','印刷页','PDF页','范围','备注'];
base(corpus,'A1:Q26');
corpus.getRange('A1:Q1').values=[headers];
corpus.getRange('A2:Q26').values=examples.map(e=>[
  e.id,e.source_id,e.lexeme,e.transcription,e.wylie_project,e.segmentation_project,e.gloss_project,
  e.source_translation_en,e.translation_zh,e.experiencer.flagging,e.target.flagging,
  ({ENTITY:'实体',EVENT:'事件',INTERROGATIVE_UNRESOLVED:'疑问内容未定',UNEXPRESSED:'未显现'})[e.target.content_type],
  ({NP:'名词短语',VP:'动词短语',NONE:'无显现Y',RELATIVE_HEAD:'关系化中心语'})[e.target.realization],e.print_page,e.pdf_page,
  e.outer_np_form_candidate?'NP形式候选，待验收':'背景',e.notes,
]);
const corpusTable=corpus.tables.add('A1:Q26',true,'TibetanExamples');
corpusTable.showFilterButton=true;
corpusTable.style='TableStyleLight9';
header(corpus,'A1:Q1');
corpus.getRange('A2:Q26').format.rowHeight=88;
corpus.getRange('D2:D26').format.font = { name:'Kailasa',size:15 };
for (const [col,width] of [['A',10],['B',19],['C',22],['D',49],['E',44],['F',44],['G',54],['H',48],['I',42],['J',20],['K',30],['L',22],['M',22],['N',12],['O',12],['P',26],['Q',68]]) corpus.getRange(`${col}1:${col}26`).format.columnWidth=width;
corpus.getRange('N2:O26').setNumberFormat('0');
corpus.getRange('N2:O26').format.horizontalAlignment='right';
corpus.freezePanes.freezeRows(1);
corpus.freezePanes.freezeColumns(1);
// Citation block beside the flat source table, with a blank buffer column.
corpus.getRange('S1:T1').values=[['来源','定位']];
corpus.getRange('S2:T3').values=sources.filter(s=>s.pdf_file).map(s=>[
  `${s.authors.join(' & ')} (${s.year}), ${s.title}. ${s.publisher}.`+(s.translator?` Trans. ${s.translator}.`:''),
  s.url,
]);
corpus.getRange('S5:T8').values=[
  ['范围','两书均非Mouton；标准口语与严格拉萨城市方言分别记录。'],
  ['来源与分析','英语为来源原译；Wylie、切分、gloss、中译和E/Y是项目分析。'],
  ['TB17勘误','印刷282/PDF269原页有nga；首轮漏转，本轮补回体验者。'],
  ['边界','TB24为实际关系片段；不据中心语的主句格反推心理谓词Y格。'],
];
base(corpus,'S1:T8');header(corpus,'S1:T1');
corpus.getRange('S1:S8').format.columnWidth=52;
corpus.getRange('T1:T8').format.columnWidth=75;
corpus.getRange('S2:T8').format.rowHeight=100;

wb.recalculate();
console.log((await wb.inspect({kind:'region',sheetId:'实体事件对照',range:'A3:F6',maxChars:2500,tableMaxRows:4,tableMaxCols:6})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#NUM!',options:{useRegex:true,maxResults:15},maxChars:1000})).ndjson);
await fs.mkdir(out,{recursive:true});
for (const [sheetName,range,name] of [
  ['实体事件对照','A1:F16','summary'],
  ['逐例gloss','A1:I5','corpus'],
  ['逐例gloss','J1:Q5','coding'],
  ['逐例gloss','D17:I26','new-examples'],
]) {
  const img=await wb.render({sheetName,range,scale:1,format:'png'});
  await fs.writeFile(`/tmp/tibetan-workbook-01a1de2d/${name}.png`,new Uint8Array(await img.arrayBuffer()));
}
const file=await SpreadsheetFile.exportXlsx(wb);
await file.save(`${out}/藏语心理谓词_实体事件对照与逐例gloss.xlsx`);
console.log('Saved workbook');

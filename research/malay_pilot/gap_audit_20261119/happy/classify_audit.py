"""Manual review index annotations after reading all 400 brief KWIC rows."""
import json,re
from pathlib import Path
from collections import Counter
HERE=Path(__file__).resolve().parent
# These annotations concern only what the saved KWIC establishes; full-sentence
# validation is separately recorded in candidate_manifest/findings.
classes={
'gembira':{
 'nominal_event_or_state_PP':[0,9,10,37,47,60,67,82,92],
 'bare_NP_surface_candidate':[70],
 'finite_clause_or_reason_condition':[3,6,22,26,31,34,40,41,44,50,57,62,66,68,72,73,74,77,79,90,98],
 'VP_or_perception_clause':[11,13,17,19,20,25,42,48,51,64,85,88,91],
 'nominal_modifier_or_emotion_label':[14,15,24,29,33,39,43,49,52,55,58,59,63,71,75,76,80,87,93,94,95,96],
},
'senang':{
 'entity_PP_semantic_overlap_candidate':[21,37],
 'nominal_event_or_state_PP':[39,46,57,61,70,88,91,97],
 'nominal_emotion_with_target_PP':[30,73],
 'nonpsych_easy_or_material_comfort':[1,3,4,5,6,7,8,9,10,12,13,14,16,17,18,22,23,24,27,29,32,35,38,40,41,42,43,48,49,50,51,53,54,56,58,59,60,62,64,65,67,68,69,72,74,75,76,77,79,80,82,83,84,85,86,87,89,90,92,93,95,96,98,99],
 'VP_or_perception_clause':[2,20,66],
 'finite_clause_or_reason_condition':[36,71],
},
'bahagia':{
 'nominal_event_or_state_PP':[3],
 'NP_PP_choice_result_person_ambiguous':[42],
 'fragment_no_experiencer':[21,28],
 'VP_or_activity_clause':[0,41],
 'finite_clause_or_reason_condition':[9,14,31,47,57,71,81,87,93],
 'proper_name_or_title':[7,16,29,46,50,54,72,75,92,99],
 'nominal_modifier_or_emotion_label':[2,5,6,8,12,32,33,35,39,40,44,48,49,51,56,59,60,61,62,65,66,67,68,69,70,76,79,80,82,83,84,85,86,88,90,91,94,97,98],
},
'seronok':{
 'nominal_event_or_state_PP':[14,21,68],
 'NP_PP_event_or_object_ambiguous':[67],
 'nominal_emotion_with_target_PP':[98],
 'bare_NP_photo_caption_candidate':[47],
 'stimulus_subject_or_predicative_candidate':[16,18,22,30,33,34,38,42,43,50,55,76,77,84,86,87,92,93,94,97],
 'VP_or_activity_clause':[5,6,7,12,13,15,20,24,27,29,32,35,45,49,52,56,57,58,59,60,62,63,71,73,75,82,88,95],
 'finite_clause_or_reason_condition':[1,2,3,17,19,31,48,61,64,65,78,79,80,91],
 'nominal_modifier_or_emotion_label':[4,11,25,36,41,46],
}}
out=[]
for w,cats in classes.items():
 p=HERE/(w+'_audit.json');d=json.load(p.open());assigned={}
 for cat,ids in cats.items():
  for i in ids:
   assert i not in assigned,(w,i);assigned[i]=cat
 for i,r in enumerate(d['rows']):
  r['review']=assigned.get(i,'no_explicit_target_in_saved_KWIC_or_other')
  r['review_basis']='Manual reading of saved short KWIC; no inference about omitted context.'
  right=r['right_kwic'].strip(' ,.!?:;\"“”').lower()
  m=re.match(r'^(dengan|akan|pada|kepada|atas|terhadap|mengenai|tentang)\b',right)
  r['immediate_outer_marker']=m.group(1) if m else 'no_listed_immediate_marker'
 d['review_method']='All 100 saved KWIC rows read manually; semantic/construction classes are preliminary when context is truncated. Immediate marker counts are literal first-token counts, not valency or frequency estimates.'
 d['review_counts']=dict(Counter(x['review'] for x in d['rows']))
 d['immediate_outer_marker_counts']=dict(Counter(x['immediate_outer_marker'] for x in d['rows']))
 p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
 out.append({'word':w,'read_kwic_rows':len(d['rows']),'unique_locators':d['unique_hits'],'manual_review_counts':d['review_counts'],'immediate_outer_marker_counts':d['immediate_outer_marker_counts']})
(HERE/'audit_summary.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))

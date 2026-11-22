# Lhasa Tibetan corpus additions

This folder separates material explicitly identified with spoken Lhasa Tibetan from the Standard Spoken Tibetan supplement in `round2/`.

## What is available

|Source|What it contributes|Access and limit|
|---|---|---|
|Bartee & Nyima Droma 2000|19 textbook examples already in the pilot; the preface identifies the target as the Lhasa variety, especially Lhasa and surrounding areas|The textbook is a pedagogical source, not a natural-conversation corpus|
|Mélac's Tibet Student Corpus (TSC)|A documented 2010-2011 Lhasa conversation corpus; six cited examples (seven clauses) have been extracted into this folder|The 2014 dissertation says the complete TSC is anonymous and confidential to protect participants still living in the Tibet Autonomous Region. Only published examples are included here; no full transcripts or recordings were obtained|
|NICT-Tib1|33.5 hours from 20 native speakers who regularly use Lhasa dialect; Kaldi-style labels are described with the recordings|News-manuscript reading, about 3 GB compressed. GitHub contains documentation only; its CC BY 4.0 notice is public, but the NICT download page currently redirects to maintenance, so the transcript and audio were not retrieved|
|XBMU-bo-Lhasa31|31.61 hours, 51 speakers, 24,289 audio/text segments, with one-to-one transcripts|The transcript is about 4.8 MB inside the 2.68 GiB ZIP listed by ScienceDB under CC BY-NC-SA 4.0. Standalone transcript retrieval returned 404; the archive was not downloaded or searched. Its text is news-domain reading material|

The TSC is the strongest match for psychological predicates: Mélac's protocol explicitly prompted plans, opinions, dreams, and stories involving joy, fear, suffering, and surprise. The 2024 paper reports approximately 4 hours and 26,000 words from eight native Lhasa speakers and analyzes 413 occurrences of yod, yin, and byung. Those are counts for the auxiliary study, not counts of psychological predicates.

## Files

|File|Contents|
|---|---|
|[corpus_sources.json](corpus_sources.json)|Source, dialect, size, license, and access records for TSC, two speech-recognition corpora, and two publication leads|
|[examples.json](examples.json)|Six cited TSC examples with aligned token glosses and conservative notes|
|[examples.csv](examples.csv)|Flat table for filtering or spreadsheet use|
|[source/melac_2014_thesis.pdf](source/melac_2014_thesis.pdf)|Public HAL deposit; cited pages and extracted examples only. No reuse license was identified for the full thesis|
|[source/melac_nuyts_2024_egophoricity.pdf](source/melac_nuyts_2024_egophoricity.pdf)|Five-page handout, CC BY 4.0; license covers this handout, not the TSC|
|`source_pages/`|Rendered pages used to verify the TSC description, confidentiality statement, and cited examples|

The current project therefore has 25 Lhasa-source records available for close reading: 19 Bartee textbook examples plus these six TSC publication excerpts (seven clauses, since example 97 has two). The Bartee material is pedagogical, while the TSC record is only a small, selectively published sample; the news-reading corpora are a separate register. This remains too little and too uneven to support a systematic study of Lhasa psychological predicates or the eight-node entity/event contrasts. Keep Tibetan as exploratory evidence only, outside the core cross-linguistic claims, until a searchable conversational dataset or new consented speaker data becomes available. The TSC excerpts include fear and timid/fearful state expressions, an affective relation, happiness, and cognition with an embedded dgos clause, but do not provide balanced lexical or construction coverage.

## Other checked publications

|Source|What was checked|Use in this project|
|---|---|---|
|R. K. Sprigg 1954, “Verbal Phrases in Lhasa Tibetan” I-III|Part I p. 134 describes selected speaking-style utterances from one Lhasa-born speaker; conversation and volunteered material are included, reading/quoting is excluded. The series is mainly phonetic/prosodic.|No checkable target psychological-predicate example was found in searchable text. Tibetan-script examples are often not extractable or glossed; not counted as corpus data. Cambridge records: [I](https://doi.org/10.1017/S0041977X00143526), [II](https://doi.org/10.1017/S0041977X00106007), [III](https://doi.org/10.1017/S0041977X00086869).|
|Jie Cheng 2022, “The ambiguity with *pa*-nominalization in Lhasa Tibetan”|The abstract describes event and participant readings of *-pa* clauses; the publisher full text could not be retrieved in this pass.|Potentially relevant to the event-NP gap, but no psych predicate was verified. Do not count before reading the paper. [DOI](https://doi.org/10.1075/lali.00118.che).|

The full TSC is not treated as downloadable data. For a broader study, either obtain an authorized anonymized subset or run a new, consented elicitation study with Lhasa speakers. The two news-reading archives may extend a separate searchable read-speech subcorpus once acquired, but neither transcript is currently available as a standalone download and they cannot replace conversational data.

## Sources

- Éric Mélac. 2014. *L'évidentialité en anglais - approche contrastive à partir d'un corpus anglais-tibétain*. PhD dissertation, Université Sorbonne Nouvelle - Paris 3. NNT 2014PA030172. [HAL record](https://theses.hal.science/tel-01230545v1).
- Éric Mélac & Jan Nuyts. 2024. “A corpus study of egophoric markers in spoken Lhasa Tibetan.” 57th Annual Meeting of the Societas Linguistica Europaea. [HAL record](https://hal.science/hal-04859410), [PDF](https://hal.science/hal-04859410/document).
- Soky, Kak, Zhuo Gong & Sheng Li. 2022. “NICT-Tib1: A Public Speech Corpus of Lhasa Dialect for Benchmarking Tibetan Language Speech Recognition Systems.” O-COCOSDA. [Project documentation](https://github.com/halspeech/NICT-Tib1), [release page](https://ast-astrec.nict.go.jp/en/release/NICT-Tib1/).
- Ma, Like, Guanyu Li, Chenyu Xie, Qian Sun & Yuhao Guo. 2026. “XBMU-bo-Lhasa31: A dataset of speech recognition for the Lhasa Dialect of Tibetan.” *China Scientific Data* 11(1). [Article](https://doi.org/10.11922/11-6035.csd.2025.0122.zh), [dataset DOI](https://doi.org/10.57760/sciencedb.j00001.01539), [ScienceDB record](https://www.scidb.cn/detail?dataSetId=bdd9e8849a584d7d9152163022e58c6c).

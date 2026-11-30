# Assam Police Combo — Assam History hub (211 questions)

## Bank

- File: `data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-history/question-001.json`
- Count: **211** bilingual MCQs
- Fields: `id`, `q` (en/as), four `options` (en/as), `correct`, `explanation` (en/as), `source` (Wikipedia URL)
- Key spread: 0: 53, 1: 53, 2: 53, 3: 52

## Wikipedia source pages

- Kamarupa: 38
- Ahom_kingdom: 36
- Assam_Province: 29
- Phulaguri_Uprising: 12
- British_rule_in_Assam: 10
- Patharighat: 8
- Treaty_of_Yandabo: 7
- Bhaskaravarman: 5
- Gopinath_Bordoloi: 5
- Nidhanpur_copperplate_inscription: 4
- Battle_of_Saraighat: 4
- Maniram_Dewan: 4
- Koch_dynasty: 4
- Kanaklata_Barua: 4
- Mlechchha_dynasty: 3
- Pala_dynasty_(Kamarupa): 3
- Sukapha: 3
- Sivasagar: 3
- Kushal_Konwar: 3
- Suhungmung: 2
- Rudra_Singha: 2
- Buranji: 2
- Rang_Ghar: 2
- Talatal_Ghar: 2
- Assam_tea: 2
- Dimasa_Kingdom: 2
- Purandar_Singha: 2
- Kamakhya_Temple: 1
- Moamoria_rebellions: 1
- Gadadhar_Singha: 1
- Sulikpha: 1
- Digboi: 1
- First_Anglo-Burmese_War: 1
- Indian_independence_movement: 1
- Civil_disobedience: 1
- Chilarai: 1
- Gomdhar_Konwar: 1

## Checks run

- 211/211 objects have a Wikipedia URL.
- 0 duplicate English stems inside the bank.
- 0 duplicate English or Assamese options in any item.
- 0 invalid key indexes; 4 options per item.
- `python3 tools/render-assam-history.py --check` → both pages clean.
- `node tools/sync-sitemap-alts.js --check` → 2,986 URLs, missing twins 0, missing alts 0.
- Local HTTP check → EN 200 / 490,615 bytes; AS 200 / 391,697 bytes.

## Facts replaced after review

The following source-bank items were removed because the Wikipedia record did not support the stated fact or was ambiguous: Harsha campaign against Kamarupa, Pala grant chancery, Nidhanpur flood loss, Charaideo→Garhgaon first-capital order. They were replaced with facts from the Bhaskaravarman, Nidhanpur, Pala, Talatal Ghar and Sivasagar articles.

## Source-bank reuse note

Most ancient/Ahom/colonial items are reused from `tools/assam-history-src/*.json`, the same hand-authored bank used by the DHS/DME book. Their answers were checked against the Wikipedia articles named in `source`; where the article was silent or the fact was contested, the item was replaced rather than guessed.

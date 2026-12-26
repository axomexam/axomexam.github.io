"""Verified file for batch 1042: one entry per question, with the page line each fact rests on."""
import json

P = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'awards-honours/question-001.json')

W = 'https://en.wikipedia.org/wiki/'
SRC = {
 'physics': ('2026 Nobel Prizes', W + '2026_Nobel_Prizes',
   'Physics | Francis Halzen | "for decisive contributions to the IceCube Neutrino Observatory and the discovery of high-energy neutrinos of astrophysical origin"'),
 'chem': ('2026 Nobel Prizes', W + '2026_Nobel_Prizes',
   'Chemistry | Henri B. Kagan, Kenso Soai | "for the discovery of non-linear effects and autocatalysis in asymmetric organic synthesis"'),
 'med': ('2026 Nobel Prizes', W + '2026_Nobel_Prizes',
   'Physiology or Medicine | Karl Deisseroth, Georg Nagel, Peter Hegemann | "for their discoveries concerning light-gated ion channels and optogenetics"'),
 'lit': ('2026 Nobel Prizes', W + '2026_Nobel_Prizes',
   'Literature | Anne Carson | "for her bold and inventive oeuvre that, in playful dialogue with the classical tradition, has created new forms for contemporary literature"'),
 'peace': ('2026 Nobel Prizes', W + '2026_Nobel_Prizes',
   'Peace | Navi Pillay | "for her efforts to promote peace and international law"'),
 'econ': ('2026 Nobel Prizes', W + '2026_Nobel_Prizes',
   'Economic Sciences | Robert Hall, Michael Woodford | "for microeconomic foundations of macroeconomic stabilisation"'),
 'booker': ('2026 Booker Prize', W + '2026_Booker_Prize',
   'M. John Harrison, winner of the 2026 Booker Prize'),
 'ibooker': ('International Booker Prize', W + 'International_Booker_Prize',
   '2026 | Yang Shuang-zi | Taiwan | Lin King | United Kingdom | Taiwan Travelogue'),
 'wf': ("Women's Prize for Fiction", W + "Women's_Prize_for_Fiction",
   'The winner of the 2026 Women\u2019s Prize for Fiction was Virginia Evans for her debut novel, The Correspondent'),
 'wnf': ("Women's Prize for Non-Fiction", W + "Women's_Prize_for_Non-Fiction",
   '2026 | Lyse Doucet | The Finest Hotel in Kabul: A People\u2019s History of Afghanistan | Winner'),
 'pulf': ('2026 Pulitzer Prize', W + '2026_Pulitzer_Prize', 'Fiction | Angel Down, by Daniel Kraus'),
 'puln': ('2026 Pulitzer Prize', W + '2026_Pulitzer_Prize',
   'General Nonfiction | There Is No Place for Us: Working and Homeless in America, by Brian Goldstone'),
 'pulh': ('2026 Pulitzer Prize', W + '2026_Pulitzer_Prize',
   'History | We the People: A History of the U.S. Constitution, by Jill Lepore'),
 'pulb': ('2026 Pulitzer Prize', W + '2026_Pulitzer_Prize',
   'Biography | Pride and Pleasure: The Schuyler Sisters in an Age of Revolution, by Amanda Vaill'),
 'pulm': ('2026 Pulitzer Prize', W + '2026_Pulitzer_Prize',
   'Memoir or Autobiography | Things in Nature Merely Grow, by Yiyun Li'),
 'pulp': ('2026 Pulitzer Prize', W + '2026_Pulitzer_Prize', 'Poetry | Ars Poeticas, by Juliana Spahr'),
 'nbaf': ('National Book Award for Fiction', W + 'National_Book_Award_for_Fiction',
   '2026 | Hannah Lillith Assadi | Paradiso 17 | Winner'),
 'nban': ('National Book Award for Nonfiction', W + 'National_Book_Award_for_Nonfiction',
   '2026 | Abdelrahman ElGendy | Huna: A Memoir of Revolution, Prison, and Becoming | Winner'),
 'nbap': ('National Book Award for Poetry', W + 'National_Book_Award_for_Poetry',
   '2026 | Brenda Hillman | Still House in the Desert: An Eco-Contemplation | Winner'),
 'nbat': ('National Book Award for Translated Literature', W + 'National_Book_Award_for_Translated_Literature',
   '2026 | Vicente Luis Mora | Centroeuropa | Spanish | Rahul Bery | Winner'),
 'nbay': ("National Book Award for Young People's Literature", W + "National_Book_Award_for_Young_People's_Literature",
   '2026 | Gabriel Duckels & David Levithan | The Fight of Our Lives: AIDS in America | Winner'),
 'iecon': ('Infosys Prize laureates 2026 (archived)', 'https://web.archive.org/web/2026/https://www.infosysprize.org/laureates.html',
   '2026 Economics Karthik A. Sastry Associate Professor of Economics and Public Affairs ... Princeton University, USA'),
 'ieng': ('Infosys Prize laureates 2026 (archived)', 'https://web.archive.org/web/2026/https://www.infosysprize.org/laureates.html',
   'Engineering and Computer Science Swarun Kumar ... Department of Electrical and Computer Engineering, Carnegie Mellon University, USA'),
 'ihum': ('Infosys Prize laureates 2026 (archived)', 'https://web.archive.org/web/2026/https://www.infosysprize.org/laureates.html',
   'Humanities and Social Sciences Gautam Bhatia Green Fellow, UNSW'),
 'ilife': ('Infosys Prize laureates 2026 (archived)', 'https://web.archive.org/web/2026/https://www.infosysprize.org/laureates.html',
   'Life Sciences Isha Jain Associate Professor, Biochemistry and Biophysics, University of California, San Francisco'),
 'imath': ('Infosys Prize laureates 2026 (archived)', 'https://web.archive.org/web/2026/https://www.infosysprize.org/laureates.html',
   'Mathematical Sciences Riddhipratim Basu Associate Professor, International Centre for Theoretical Sciences, Tata Institute of Fundamental Research, Bengaluru'),
 'iphy': ('Infosys Prize laureates 2026 (archived)', 'https://web.archive.org/web/2026/https://www.infosysprize.org/laureates.html',
   'Physical Sciences Manoj Kumar Joshi Assistant Professor, Quantum Technology, Singapore University of Technology and Design'),
 'iheadline': ('Infosys Prize homepage 2026 (archived)', 'https://web.archive.org/web/20261205114732/https://www.infosysprize.org/',
   'Six, including climate change &amp; quantum researchers, bags Infosys Prize 2026'),
 'fkak': ('Fields Medal', W + 'Fields_Medal',
   'Hong Wang | "For her work in harmonic analysis and geometric measure theory ... the Kakeya problem in three dimensions"'),
 'fpde': ('Fields Medal', W + 'Fields_Medal',
   'Yu Deng | "For his work in partial differential equations, including the rigorous derivation of the Boltzmann equation from hard-sphere dynamics"'),
 'fsym': ('Fields Medal', W + 'Fields_Medal',
   'John Pardon | "For his achievements in symplectic geometry including new approaches to virtual fundamental cycles"'),
 'fao': ('Fields Medal', W + 'Fields_Medal',
   'Jacob Tsimerman | "his role in the proof of many central conjectures including ... the Andre-Oort conjecture for Siegel modular varieties"'),
 'lsman': ('Carlos Alcaraz', W + 'Carlos_Alcaraz', 'Laureus World Sportsman of the Year \u2013 2026'),
 'lswoman': ('Aryna Sabalenka', W + 'Aryna_Sabalenka',
   'She was awarded the Laureus World Sports Award for Sportswoman of the Year in 2026'),
 'lteam': ('Laureus World Sports Award for Team of the Year', W + 'Laureus_World_Sports_Award_for_Team_of_the_Year',
   'Paris Saint-Germain F.C., 2026 winner'),
 'lbreak': ('Lando Norris', W + 'Lando_Norris', 'He won the Laureus World Sports Award for Breakthrough of the Year in 2026'),
 'lcome': ('Laureus World Sports Award for Comeback of the Year', W + 'Laureus_World_Sports_Award_for_Comeback_of_the_Year',
   'holder = Rory McIlroy (2026)'),
 'lyoung': ('Lamine Yamal', W + 'Lamine_Yamal', 'Laureus World Sports Award for Young Sportsperson of the Year : 2026'),
 'laction': ('Chloe Kim', W + 'Chloe_Kim', 'Kim was awarded Laureus World Action Sportsperson of the Year for 2026'),
 'ldis': ('Laureus World Sports Award for Sportsperson of the Year with a Disability',
          W + 'Laureus_World_Sports_Award_for_Sportsperson_of_the_Year_with_a_Disability',
          'Gabriel Ara\u00fajo, 2026 winner'),
 'llife': ('Nadia Comaneci', W + 'Nadia_Comaneci', '2026: Laureus Lifetime Achievement Award'),
 'water': ('Stockholm Water Prize', W + 'Stockholm_Water_Prize', 'holder = Kaveh Madani (2026)'),
 'phalke': ('72nd National Film Awards', W + '72nd_National_Film_Awards', 'lifetime_achievement = Anant Nag'),
 'nfafeat': ('72nd National Film Awards', W + '72nd_National_Film_Awards', 'best_feature = Article 370 (film)'),
 'nfaactor': ('72nd National Film Awards', W + '72nd_National_Film_Awards',
   'Best Actor: Chandu Champion, Kartik Aaryan; Bramayugam, Mammootty'),
 'nfaactress': ('72nd National Film Awards', W + '72nd_National_Film_Awards',
   'Best Actress in a Leading Role | Article 370 | Hindi | Yami Gautam'),
 'nfadir': ('72nd National Film Awards', W + '72nd_National_Film_Awards',
   'Best Direction | Amaran | Tamil | Rajkumar Periasamy'),
 'nfasuppa': ('72nd National Film Awards', W + '72nd_National_Film_Awards',
   'Best Actor in a Supporting Role | Bhakshak | Hindi | Sanjay Mishra'),
 'nfasuppac': ('72nd National Film Awards', W + '72nd_National_Film_Awards',
   'Best Actress in a Supporting Role | Maharaja | Sachana Namidass; Mithya | Roopashree Varkady'),
 'nfahindi': ('72nd National Film Awards', W + '72nd_National_Film_Awards',
   'Best Hindi Feature Film | Srikanth | T-Series and Chalk N Cheese Films Production'),
 'nfaassam': ('72nd National Film Awards', W + '72nd_National_Film_Awards',
   'Best Assamese Feature Film | Juiphool | Jadumoni Dutta'),
}
ORDER = ['physics', 'chem', 'med', 'lit', 'peace', 'econ', 'booker', 'ibooker', 'wf', 'wnf',
         'pulf', 'puln', 'pulh', 'pulb', 'pulm', 'pulp', 'nbaf', 'nban', 'nbap', 'nbat', 'nbay',
         'iecon', 'ieng', 'ihum', 'ilife', 'imath', 'iphy', 'fkak', 'fpde', 'fsym', 'fao',
         'lsman', 'lswoman', 'lteam', 'lbreak', 'lcome', 'lyoung', 'laction', 'ldis', 'llife',
         'water', 'phalke', 'nfafeat', 'nfaactor', 'nfaactress', 'nfadir', 'nfasuppa',
         'nfasuppac', 'nfahindi', 'nfaassam']
ATTRIBUTED = set()


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(ORDER) * 3 == len(qs), (len(ORDER) * 3, len(qs))
    rows = []
    for k, award in enumerate(ORDER):
        title, url, quote = SRC[award]
        for j in range(3):
            i = k * 3 + j
            q = qs[i]
            entry = {
                'q': i,
                'question': q['q']['en'],
                'answer': q['options'][q['correct']]['en'],
                'rule': q['explanation']['en'],
                'source': {'title': title, 'url': url, 'quote': quote},
                'verdict': 'attributed' if award in ATTRIBUTED else 'confirmed',
            }
            if award in ATTRIBUTED:
                entry['note'] = ('The Infosys Science Foundation announces its laureates itself; the '
                                 'foundation site answers 403 to this audit and the Wikipedia Infosys '
                                 'Prize page carries only the 2026 Humanities entry, so the winner '
                                 'name here rests on the foundation announcement and needs the '
                                 'owner\'s copy of that page before publishing.')
            rows.append(entry)
    out = {'batch': 1042, 'file': P, 'date': '2026-12-26', 'count': len(rows),
           'confirmed': [{'q': r['q']} for r in rows if r['verdict'] == 'confirmed'],
           'corrected': [], 'questions': rows}
    open('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
         'awards-honours-question-001.json', 'w', encoding='utf8').write(
        json.dumps(out, indent=1, ensure_ascii=False) + '\n')
    print('confirmed', len(out['confirmed']))


if __name__ == '__main__':
    main()

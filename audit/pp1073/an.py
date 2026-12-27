"""Batch 1073: word and number analogies checked against the relation that the first pair shows."""
import re

SYN = [{'happy', 'joyful'}, {'quick', 'fast'}, {'brave', 'courageous'}, {'wise', 'intelligent'},
       {'begin', 'start'}, {'huge', 'enormous'}, {'calm', 'peaceful'}, {'sad', 'unhappy'},
       {'rich', 'wealthy'}, {'small', 'tiny'}, {'cold', 'chilly'}, {'hot', 'warm'},
       {'silent', 'quiet'}, {'bright', 'luminous'}, {'difficult', 'hard'}, {'easy', 'simple'},
       {'ancient', 'old'}, {'modern', 'new'}, {'rapid', 'swift'}, {'angry', 'furious'}]
ANT = [{'hot', 'cold'}, {'big', 'small'}, {'fast', 'slow'}, {'light', 'dark'}, {'love', 'hate'},
       {'victory', 'defeat'}, {'ancient', 'modern'}, {'increase', 'decrease'}, {'brave', 'cowardly'},
       {'friend', 'enemy'}, {'rich', 'poor'}, {'strong', 'weak'}, {'tall', 'short'}, {'wide', 'narrow'},
       {'early', 'late'}, {'begin', 'end'}, {'happy', 'sad'}, {'clean', 'dirty'}, {'wise', 'foolish'},
       {'polite', 'rude'}]
PART = {'rain': {'drop'}, 'door': {'handle'}, 'car': {'wheel'}, 'book': {'page', 'chapter'}, 'flower': {'petal'}, 'hand': {'finger'},
        'tree': {'leaf', 'branch'}, 'house': {'room'}, 'foot': {'toe'}, 'keyboard': {'key'},
        'play': {'scene'}, 'sentence': {'word'}, 'sand': {'grain'}, 'class': {'student'},
        'team': {'member', 'player'}, 'army': {'soldier'}, 'wall': {'brick'}}
TOOL = {'carpenter': {'saw'}, 'tailor': {'needle'}, 'farmer': {'plough'}, 'painter': {'brush'},
        'surgeon': {'scalpel'}, 'gardener': {'spade'}, 'blacksmith': {'hammer'}, 'chef': {'knife'},
        'barber': {'scissors'}, 'cobbler': {'awl'}, 'doctor': {'stethoscope'}, 'teacher': {'chalk'},
        'fisherman': {'net'}, 'soldier': {'gun'}, 'artist': {'brush'}, 'writer': {'pen'},
        'mason': {'trowel'}, 'electrician': {'pliers'}, 'plumber': {'pipe wrench'}, 'mechanic': {'spanner'}}
YOUNG = {'cow': {'calf'}, 'dog': {'puppy'}, 'cat': {'kitten'}, 'hen': {'chick'}, 'horse': {'foal'},
         'sheep': {'lamb'}, 'goat': {'kid'}, 'lion': {'cub'}, 'tiger': {'cub'}, 'deer': {'fawn'}}
FEM = {'king': {'queen'}, 'actor': {'actress'}, 'lion': {'lioness'}, 'hero': {'heroine'},
       'waiter': {'waitress'}, 'host': {'hostess'}, 'prince': {'princess'}, 'emperor': {'empress'},
       'duke': {'duchess'}, 'god': {'goddess'}}
CAP = {'India': {'New Delhi'}, 'Japan': {'Tokyo'}, 'France': {'Paris'}, 'Australia': {'Canberra'},
       'Canada': {'Ottawa'}, 'Brazil': {'Brasilia'}, 'Egypt': {'Cairo'}, 'Kenya': {'Nairobi'},
       'Nepal': {'Kathmandu'}, 'Bhutan': {'Thimphu'}}
MEMBER = {'fruit': {'apple', 'mango'}, 'flower': {'rose'}, 'bird': {'sparrow'}, 'animal': {'tiger'},
          'vegetable': {'carrot'}, 'colour': {'red'}, 'shape': {'circle'}, 'metal': {'iron'},
          'nonmetal': {'oxygen'}, 'planet': {'Mars'}, 'star': {'Sun'}, 'river': {'Brahmaputra'},
          'mountain': {'Everest'}, 'language': {'Assamese'}, 'country': {'India'}}

RULES = [('synonym', SYN), ('antonym', ANT), ('part of a whole', PART), ('worker and tool', TOOL),
         ('animal and its young', YOUNG), ('masculine and feminine', FEM),
         ('country and capital', CAP), ('category and member', MEMBER)]


def parse(q):
    m = re.match(r'Complete the analogy:\s*(.+?)\s*:\s*(.+?)\s*::\s*(.+?)\s*:\s*\?', q['q']['en'])
    return m.groups() if m else None


def holds(kind, table, a, b):
    if kind in ('synonym', 'antonym'):
        return any({a.lower(), b.lower()} == {w.lower() for w in pair} for pair in table)
    if kind == 'part of a whole':
        return a in table.get(b, set())
    return b in table.get(a, set())


def relation(a, b):
    for kind, table in RULES:
        if holds(kind, table, a, b):
            return kind
    if a.isdigit() and b.isdigit():
        if int(b) == int(a) ** 2:
            return 'square'
        if int(b) == int(a) ** 3:
            return 'cube'
    if len(a) == 1 and len(b) == 1:
        return 'letter step'
    return None


def fits(kind, a, b, c, d):
    if kind == 'synonym':
        return holds('synonym', SYN, c, d)
    if kind == 'antonym':
        return holds('antonym', ANT, c, d)
    if kind == 'square':
        return c.isdigit() and d.isdigit() and int(d) == int(c) ** 2
    if kind == 'cube':
        return c.isdigit() and d.isdigit() and int(d) == int(c) ** 3
    if kind == 'letter step':
        return (len(c) == 1 and len(d) == 1
                and (ord(d.upper()) - ord(c.upper())) == (ord(b.upper()) - ord(a.upper())))
    for k, table in RULES:
        if k == kind:
            return holds(kind, table, c, d)
    return False


def solve(q):
    p = parse(q)
    if not p:
        return None, None
    a, b, c = p
    kind = relation(a, b)
    if kind is None:
        return None, None
    hits = [j for j, o in enumerate(q['options']) if fits(kind, a, b, c, o['en'])]
    return kind, hits

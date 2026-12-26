"""Article choices for the constitution and rights bank: the row's subject decides the article."""

KEYS = [
    (('preamble',), 'Preamble to the Constitution of India'),
    (('fundamental right', 'fundamental rights', 'article 14', 'article 19', 'article 21', 'writ', 'equality'),
     'Fundamental Rights in India'),
    (('directive principle', 'dpsp', 'article 36', 'article 39', 'article 40', 'article 44', 'article 51'),
     'Directive Principles in India'),
    (('fundamental dut', 'article 51a'), 'Fundamental Duties'),
    (('amendment', 'article 368'), 'Amendment of the Constitution of India'),
    (('emergency', 'article 352', 'article 356', 'article 360'), 'State of emergency in India'),
    (('citizenship', 'citizen'), 'Indian nationality law'),
    (('president of india', 'president'), 'President of India'),
    (('vice-president', 'vice president'), 'Vice President of India'),
    (('prime minister',), 'Prime Minister of India'),
    (('supreme court', 'judicial review'), 'Supreme Court of India'),
    (('high court',), 'High Court (India)'),
    (('governor',), 'Governor (India)'),
    (('panchayat', '73rd', '74th'), 'Panchayati raj in India'),
    (('election commission',), 'Election Commission of India'),
    (('cag', 'comptroller'), 'Comptroller and Auditor General of India'),
    (('finance commission',), 'Finance Commission'),
    (('attorney general',), 'Attorney General of India'),
    (('lok sabha',), 'Lok Sabha'),
    (('rajya sabha',), 'Rajya Sabha'),
    (('speaker',), 'Speaker of the Lok Sabha'),
    (('scheduled', 'caste', 'tribe'), 'Scheduled Castes and Scheduled Tribes'),
    (('language', 'official language', 'eighth schedule'), 'Languages of India'),
    (('constituent assembly', 'drafting committee', 'objectives resolution', 'adopted'), 'Constituent Assembly of India'),
]

DEFAULT = 'Constitution of India'
OVERRIDES = {0: 'Constituent Assembly of India', 2: 'Constituent Assembly of India', 3: 'President of India', 4: 'Constituent Assembly of India', 6: 'Constituent Assembly of India', 7: 'Constituent Assembly of India', 8: 'Constituent Assembly of India', 10: 'Fundamental Rights in India', 11: 'Constituent Assembly of India', 17: 'Constituent Assembly of India', 18: 'Constituent Assembly of India', 19: 'President of India', 20: 'Preamble to the Constitution of India', 21: 'Preamble to the Constitution of India', 22: 'Preamble to the Constitution of India', 23: 'Preamble to the Constitution of India', 24: 'Preamble to the Constitution of India', 25: 'Preamble to the Constitution of India', 26: 'Preamble to the Constitution of India', 27: 'Preamble to the Constitution of India', 28: 'Preamble to the Constitution of India', 29: 'Preamble to the Constitution of India', 30: 'Preamble to the Constitution of India', 31: 'Preamble to the Constitution of India', 32: 'Preamble to the Constitution of India', 33: 'Preamble to the Constitution of India', 34: 'Preamble to the Constitution of India', 35: 'Preamble to the Constitution of India', 36: 'Preamble to the Constitution of India', 37: 'Preamble to the Constitution of India', 38: 'Fundamental Rights in India', 39: 'Fundamental Rights in India', 40: 'Fundamental Rights in India', 41: 'Fundamental Rights in India', 42: 'Fundamental Rights in India', 43: 'Scheduled Castes and Scheduled Tribes', 44: 'Fundamental Rights in India', 47: 'Fundamental Rights in India', 49: 'Fundamental Rights in India', 52: 'Fundamental Rights in India', 54: 'Fundamental Rights in India', 70: 'Fundamental Rights in India', 71: 'Amendment of the Constitution of India', 72: 'Fundamental Rights in India', 73: 'Fundamental Rights in India', 74: 'Fundamental Rights in India', 75: 'Fundamental Rights in India', 77: 'Fundamental Rights in India', 78: 'Fundamental Rights in India', 79: 'Fundamental Rights in India', 81: 'Fundamental Rights in India', 83: 'Directive Principles in India', 84: 'Directive Principles in India', 85: 'Directive Principles in India', 86: 'Fundamental Duties', 87: 'Fundamental Duties', 88: 'Fundamental Duties', 89: 'Fundamental Duties', 90: 'Fundamental Duties', 91: 'Fundamental Duties', 92: 'Fundamental Duties', 93: 'Directive Principles in India', 94: 'Panchayati raj in India', 96: 'Directive Principles in India', 98: 'Directive Principles in India', 99: 'President of India', 100: 'President of India', 103: 'President of India', 104: 'Governor (India)', 105: 'President of India', 106: 'Governor (India)', 107: 'Supreme Court of India', 108: 'Comptroller and Auditor General of India', 109: 'Finance Commission', 110: 'Election Commission of India', 111: 'Amendment of the Constitution of India', 112: 'State of emergency in India', 113: 'President of India', 114: 'State of emergency in India', 116: 'Amendment of the Constitution of India', 117: 'Languages of India', 118: 'Languages of India', 119: 'Panchayati raj in India', 120: 'Amendment of the Constitution of India', 121: 'Amendment of the Constitution of India', 122: 'Supreme Court of India', 123: 'Amendment of the Constitution of India', 126: 'Scheduled Castes and Scheduled Tribes', 130: 'Rajya Sabha', 131: 'Fundamental Rights in India', 132: 'Fundamental Rights in India', 133: 'Fundamental Rights in India', 134: 'Fundamental Rights in India', 135: 'Fundamental Rights in India', 136: 'Fundamental Rights in India', 137: 'Fundamental Rights in India', 138: 'Fundamental Rights in India', 139: 'Fundamental Rights in India', 140: 'Fundamental Rights in India', 141: 'Fundamental Rights in India', 142: 'Amendment of the Constitution of India', 143: 'Amendment of the Constitution of India', 144: 'Amendment of the Constitution of India', 145: 'Amendment of the Constitution of India', 146: 'Amendment of the Constitution of India', 149: 'Amendment of the Constitution of India', 150: 'Indian nationality law', 151: 'Fundamental Rights in India', 152: 'State of emergency in India', 154: 'Amendment of the Constitution of India', 155: 'Supreme Court of India', 156: 'High Court (India)', 158: 'Attorney General of India', 159: 'Indian nationality law', 160: 'Preamble to the Constitution of India', 161: 'Fundamental Rights in India', 163: 'Preamble to the Constitution of India', 164: 'Preamble to the Constitution of India', 166: 'Fundamental Rights in India', 167: 'Constituent Assembly of India', 168: 'Fundamental Rights in India', 172: 'Fundamental Rights in India', 173: 'Preamble to the Constitution of India'}


def _fill(qs):
    for i, q in enumerate(qs):
        stem = q['q']['en'].lower()
        for words, title in KEYS:
            if any(w in stem for w in words):
                OVERRIDES[i] = title
                break

CLAIMS = {i: (t, ['constitution', 'india']) for i, t in OVERRIDES.items()}

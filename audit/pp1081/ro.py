"""Batch 1081: ranking and ordering — the position arithmetic worked out from the wording of each stem."""
import re


def solve(q):
    s = q['q']['en']
    opts = [o['en'] for o in q['options']]
    m = re.match(r'In a class, (\w+) is (\d+)(?:st|nd|rd|th) from the top and (\d+)(?:st|nd|rd|th) from the bottom\. '
                 r'How many students are in the class\?', s)
    if m:
        top, bot = int(m.group(2)), int(m.group(3))
        want = top + bot - 1
        return 'total', want, hit(opts, want), {'name': m.group(1), 'top': top, 'bot': bot}
    m = re.match(r'In a row, (\w+) is (\d+)(?:st|nd|rd|th) from the left and (\d+)(?:st|nd|rd|th) from the right\. '
                 r'How many students are in the row\?', s)
    if m:
        left, right = int(m.group(2)), int(m.group(3))
        want = left + right - 1
        return 'row_total', want, hit(opts, want), {'name': m.group(1), 'left': left, 'right': right}
    m = re.match(r'In a class of (\d+) students, (\w+) is (\d+)(?:st|nd|rd|th) from the bottom\. What is \w+\'s rank '
                 r'from the top\?', s)
    if m:
        n, bot = int(m.group(1)), int(m.group(3))
        want = n - bot + 1
        return 'top_from_bottom', want, hit(opts, want), {'n': n, 'bot': bot, 'name': m.group(2)}
    m = re.match(r'In a class of (\d+) students, (\w+) is (\d+)(?:st|nd|rd|th) from the top\. What is \w+\'s rank '
                 r'from the bottom\?', s)
    if m:
        n, top = int(m.group(1)), int(m.group(3))
        want = n - top + 1
        return 'bottom_from_top', want, hit(opts, want), {'n': n, 'top': top, 'name': m.group(2)}
    m = re.match(r'In a class, (\w+) is (\d+)(?:st|nd|rd|th) from the top and (\w+) is (\d+)(?:st|nd|rd|th) from the '
                 r'top\. How many students are between them\?', s)
    if m:
        a, b = int(m.group(2)), int(m.group(4))
        want = abs(a - b) - 1
        return 'between', want, hit(opts, want), {'a': a, 'b': b, 'n1': m.group(1), 'n2': m.group(3)}
    m = re.match(r'In a class, (\w+) is (\d+)(?:st|nd|rd|th) from the top and (\w+) is (\d+)(?:st|nd|rd|th) from the '
                 r'top\. If they interchange their positions, what is (\w+)\'s new rank from the top\?', s)
    if m:
        a, b = int(m.group(2)), int(m.group(4))
        who = m.group(5)
        want = b if who == m.group(1) else a
        return 'interchange', want, hit(opts, want), {'a': a, 'b': b, 'who': who, 'n1': m.group(1), 'n2': m.group(3)}
    m = re.match(r'In a class of (\d+) students, (\w+) is (\d+)(?:st|nd|rd|th) from the top and (\w+) is '
                 r'(\d+)(?:st|nd|rd|th) from the top\. If they interchange their positions, what is (\w+)\'s new rank '
                 r'from the bottom\?', s)
    if m:
        n, a, b = int(m.group(1)), int(m.group(3)), int(m.group(5))
        who = m.group(6)
        pos = b if who == m.group(2) else a
        want = n - pos + 1
        return 'interchange_bottom', want, hit(opts, want), {'n': n, 'a': a, 'b': b, 'who': who, 'pos': pos,
                                                            'n1': m.group(2), 'n2': m.group(4)}
    m = re.match(r'In a class, (\w+) is (\d+)(?:st|nd|rd|th) from the top\. If (\d+) students above \w+ leave the '
                 r'class, what is \w+\'s new rank from the top\?', s)
    if m:
        rank, k = int(m.group(2)), int(m.group(3))
        want = rank - k
        return 'leavers', want, hit(opts, want), {'rank': rank, 'k': k, 'name': m.group(1)}
    m = re.match(r'In a class of (\d+) students, (\w+) is (\d+)(?:st|nd|rd|th) from the top\. (\w+) is (\d+) places '
                 r'below \w+\. What is \w+\'s rank from the top\?', s)
    if m:
        rank, places = int(m.group(3)), int(m.group(5))
        want = rank + places
        return 'below', want, hit(opts, want), {'rank': rank, 'places': places, 'n1': m.group(2), 'n2': m.group(4)}
    m = re.match(r'In a row of (\d+) students, what is the position of the student exactly in the middle\?', s)
    if m:
        n = int(m.group(1))
        want = (n + 1) // 2
        return 'middle', want, hit(opts, want), {'n': n}
    return None, None, None, {}


def hit(opts, want):
    return [j for j, o in enumerate(opts) if o.strip() == str(want)]

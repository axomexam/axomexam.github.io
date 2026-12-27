"""Batch 1081: ranking and ordering — every explanation works the position arithmetic for its own row."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1081')
import render
import ro

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/ranking-ordering/'
     'question-001.json')


def ord_(n):
    if 10 <= n % 100 <= 20:
        return '%dth' % n
    return '%d%s' % (n, {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th'))


def en(q, fam, x):
    key = q['options'][q['correct']]['en']
    if fam == 'total':
        return (f'{x["name"]} is {ord_(x["top"])} from the top, so {x["top"] - 1} students stand above, and '
                f'{ord_(x["bot"])} from the bottom, so {x["bot"] - 1} stand below. Adding both sides and {x["name"]}: '
                f'{x["top"] - 1} + {x["bot"] - 1} + 1 = {key}. Check: "the class has {key} students".')
    if fam == 'row_total':
        return (f'From the left {x["name"]} is {ord_(x["left"])}, so {x["left"] - 1} students stand to the left; from '
                f'the right {ord_(x["right"])}, so {x["right"] - 1} stand to the right. Together with {x["name"]}: '
                f'{x["left"] - 1} + {x["right"] - 1} + 1 = {key}. Check: "the row has {key} students".')
    if fam == 'top_from_bottom':
        return (f'In a class of {x["n"]}, being {ord_(x["bot"])} from the bottom leaves {x["bot"] - 1} students beneath, '
                f'so {x["n"]} - {x["bot"]} = {x["n"] - x["bot"]} stand above and {x["name"]} comes next: {x["n"]} - '
                f'{x["bot"]} + 1 = {key}. Check: "{x["name"]} is {ord_(int(key))} from the top".')
    if fam == 'bottom_from_top':
        return (f'In a class of {x["n"]}, being {ord_(x["top"])} from the top leaves {x["top"] - 1} students above and '
                f'{x["n"]} - {x["top"]} = {x["n"] - x["top"]} below, so from the bottom {x["name"]} stands one place after '
                f'those: {x["n"]} - {x["top"]} + 1 = {key}. Check: "{x["name"]} is {ord_(int(key))} from the bottom".')
    if fam == 'between':
        return (f'{x["n1"]} is {ord_(x["a"])} and {x["n2"]} is {ord_(x["b"])} from the top, so their places differ by '
                f'{x["b"]} - {x["a"]} = {x["b"] - x["a"]} steps. Those steps include the two of them, so the students '
                f'strictly between them number {x["b"] - x["a"]} - 1 = {key}. Check: "there are {key} students between '
                f'them".')
    if fam == 'interchange':
        return (f'{x["n1"]} stands {ord_(x["a"])} and {x["n2"]} {ord_(x["b"])} from the top. Swapping places means each '
                f'one takes the other\'s place, so {x["who"]} moves to the '
                f'{ord_(x["b"] if x["who"] == x["n1"] else x["a"])} place, which is {key}. Nothing else in the order '
                f'changes. Check: "{x["who"]} is now {ord_(int(key))} from the top".')
    if fam == 'interchange_bottom':
        return (f'After the swap {x["who"]} stands in the other student\'s place, that is {ord_(x["pos"])} from the top. '
                f'In a class of {x["n"]} the rank from the bottom is {x["n"]} - {x["pos"]} + 1 = {key}. Check: '
                f'"{x["who"]} is {ord_(int(key))} from the bottom".')
    if fam == 'leavers':
        return (f'{x["name"]} is {ord_(x["rank"])} from the top, so {x["rank"] - 1} students stand above. When {x["k"]} of '
                f'those leave only {x["rank"] - 1 - x["k"]} remain above, so {x["name"]} moves up to their place plus one: '
                f'{x["rank"] - 1 - x["k"]} + 1 = {key}. Check: "{x["name"]} is now {ord_(int(key))} from the top".')
    if fam == 'below':
        return (f'{x["n1"]} is {ord_(x["rank"])} from the top and {x["n2"]} stands {x["places"]} places below, so {x["n2"]} '
                f'takes place {x["rank"]} + {x["places"]} = {key}. Places below are counted downwards, so the two numbers '
                f'add rather than subtract. Check: "{x["n2"]} is {ord_(int(key))} from the top".')
    if fam == 'middle':
        return (f'A row of {x["n"]} students has one student exactly in the middle because the number is odd. Each side '
                f'holds {x["n"] // 2} students, so the middle one stands at {x["n"] // 2} + 1 = {key}, which is also '
                f'({x["n"]} + 1) / 2. Check: "the middle position is {key}".')
    return None


def as_(q, fam, x):
    key = q['options'][q['correct']]['as']
    if fam == 'total':
        return (f'{x["name"]} ওপৰৰ পৰা {x["top"]}তম, অৰ্থাৎ তেওঁৰ ওপৰত {x["top"] - 1} জন আছে, আৰু তলৰ পৰা '
                f'{x["bot"]}তম, অৰ্থাৎ তলত {x["bot"] - 1} জন আছে। দুয়োফাল যোগ কৰি তেওঁক ধৰিলে: {x["top"] - 1} + '
                f'{x["bot"] - 1} + 1 = {key}। পৰীক্ষা: "শ্ৰেণীত {key} জন আছে"।')
    if fam == 'row_total':
        return (f'বাওঁফালৰ পৰা {x["name"]} {x["left"]}তম, সেয়ে তেওঁৰ বাওঁফালে {x["left"] - 1} জন; সোঁফালৰ পৰা '
                f'{x["right"]}তম, সেয়ে সোঁফালে {x["right"] - 1} জন। মুঠ: {x["left"] - 1} + {x["right"] - 1} + 1 = '
                f'{key}। পৰীক্ষা: "শাৰীত {key} জন আছে"।')
    if fam == 'top_from_bottom':
        return (f'{x["n"]} জনৰ শ্ৰেণীত তলৰ পৰা {x["bot"]}তম মানে তেওঁৰ তলত {x["bot"] - 1} জন, সেয়ে ওপৰত {x["n"]} - '
                f'{x["bot"]} = {x["n"] - x["bot"]} জন থাকে আৰু তেওঁ তাৰ ঠিক তলত: {x["n"]} - {x["bot"]} + 1 = {key}। '
                f'পৰীক্ষা: "{x["name"]} ওপৰৰ পৰা {key}তম"।')
    if fam == 'bottom_from_top':
        return (f'{x["n"]} জনৰ শ্ৰেণীত ওপৰৰ পৰা {x["top"]}তম মানে ওপৰত {x["top"] - 1} জন আৰু তলত {x["n"]} - '
                f'{x["top"]} = {x["n"] - x["top"]} জন, সেয়ে তলৰ পৰা তেওঁ {x["n"]} - {x["top"]} + 1 = {key}তম। পৰীক্ষা: '
                f'"{x["name"]} তলৰ পৰা {key}তম"।')
    if fam == 'between':
        return (f'{x["n1"]} ওপৰৰ পৰা {x["a"]}তম আৰু {x["n2"]} {x["b"]}তম, সেয়ে তেওঁলোকৰ স্থানৰ ব্যৱধান {x["b"]} - '
                f'{x["a"]} = {x["b"] - x["a"]}। এই ব্যৱধানত তেওঁলোক দুজনো ধৰা পৰে, সেয়ে মাজত থকা ছাত্ৰৰ সংখ্যা '
                f'{x["b"] - x["a"]} - 1 = {key}। পৰীক্ষা: "তেওঁলোকৰ মাজত {key} জন আছে"।')
    if fam == 'interchange':
        return (f'{x["n1"]} {x["a"]}তম আৰু {x["n2"]} {x["b"]}তম। স্থান সলনি কৰিলে দুয়োৱে আনজনৰ স্থান লয়, সেয়ে '
                f'{x["who"]} {x["b"] if x["who"] == x["n1"] else x["a"]}তম স্থানলৈ যায়, অৰ্থাৎ {key}। বাকী ক্ৰম একেই '
                f'থাকে। পৰীক্ষা: "{x["who"]} এতিয়া ওপৰৰ পৰা {key}তম"।')
    if fam == 'interchange_bottom':
        return (f'স্থান সলনিৰ পিছত {x["who"]} আনজনৰ স্থানত, অৰ্থাৎ ওপৰৰ পৰা {x["pos"]}তম। {x["n"]} জনৰ শ্ৰেণীত তলৰ '
                f'পৰা স্থান {x["n"]} - {x["pos"]} + 1 = {key}। পৰীক্ষা: "{x["who"]} তলৰ পৰা {key}তম"।')
    if fam == 'leavers':
        return (f'{x["name"]} ওপৰৰ পৰা {x["rank"]}তম, সেয়ে ওপৰত {x["rank"] - 1} জন। তাৰে {x["k"]} জন আঁতৰি গলে ওপৰত '
                f'{x["rank"] - 1 - x["k"]} জন থাকে আৰু তেওঁ সিহঁতৰ ঠিক তললৈ উঠে: {x["rank"] - 1 - x["k"]} + 1 = {key}। '
                f'পৰীক্ষা: "{x["name"]} এতিয়া ওপৰৰ পৰা {key}তম"।')
    if fam == 'below':
        return (f'{x["n1"]} ওপৰৰ পৰা {x["rank"]}তম আৰু {x["n2"]} তেওঁৰ {x["places"]} স্থান তলত, সেয়ে {x["n2"]} ৰ স্থান '
                f'{x["rank"]} + {x["places"]} = {key}। তললৈ যোৱা স্থান যোগ হয়, বিয়োগ নহয়। পৰীক্ষা: "{x["n2"]} ওপৰৰ '
                f'পৰা {key}তম"।')
    if fam == 'middle':
        return (f'{x["n"]} জনৰ শাৰীত সংখ্যা অযুগ্ম, সেয়ে এজন ছাত্ৰই ঠিক মাজত থাকে। দুয়োফালে {x["n"] // 2} জনকৈ থাকে, '
                f'সেয়ে মাজৰ জনৰ স্থান {x["n"] // 2} + 1 = {key}, অৰ্থাৎ ({x["n"]} + 1) / 2। পৰীক্ষা: "মাজৰ স্থান '
                f'{key}"।')
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        fam, want, hits, x = ro.solve(q)
        assert hits == [q['correct']], (i, fam, want, hits, q['correct'])
        e, a = en(q, fam, x), as_(q, fam, x)
        assert e and a, (i, fam)
        q['explanation'] = {'en': e, 'as': a}
    render.save(F, qs)
    bad = [i for i, q in enumerate(qs) if ro.solve(q)[2] != [q['correct']]]
    print('rows', len(qs), 'unconfirmed', bad)


if __name__ == '__main__':
    main()

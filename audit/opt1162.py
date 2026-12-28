"""Batch 1162: how an option stands to the adjective it is built from, plus the rows where a second form fitted."""

TAG = {
 'base': ('the plain adjective, with no comparison in it', 'তুলনাবিহীন মূল ৰূপ'),
 'comp': ('the comparative that the rule builds', 'নিয়মে গঢ়া তুলনামূলক ৰূপ'),
 'sup': ('the superlative that the rule builds', 'নিয়মে গঢ়া সৰ্বোচ্চ ৰূপ'),
 'comp_more': ('the comparative built with more', 'more ৰ সৈতে গঢ়া তুলনামূলক ৰূপ'),
 'sup_most': ('the superlative built with most', 'most ৰ সৈতে গঢ়া সৰ্বোচ্চ ৰূপ'),
 'wrong': ('a form the language does not build for this adjective', 'এই বিশেষণৰ বাবে ভাষাই নগঢ়া ৰূপ'),
}

# Rows where both "cleverer" and "more clever" are accepted in real use; the analytic option is replaced by a doubly
# marked form so that only one answer stands.
FIX = {
 36: 'more cleverer', 37: 'most cleverest',
 68: 'more politer', 69: 'most politest',
 70: 'more simpler', 71: 'most simplest',
 86: 'more gentler', 87: 'most gentlest',
 88: 'more narrower', 89: 'most narrowest',
}


def tag_of(text, adj, comp, sup):
    if text == comp:
        return 'comp'
    if text == sup:
        return 'sup'
    if text == 'more ' + adj and comp == 'more ' + adj:
        return 'comp_more'
    if text == 'most ' + adj and sup == 'most ' + adj:
        return 'sup_most'
    if text == adj:
        return 'base'
    return 'wrong'

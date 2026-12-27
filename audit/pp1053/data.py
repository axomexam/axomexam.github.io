"""Batch 1053: the correction and the fault type of every error-spotting row."""
CAT = ['agr'] * 6 + ['art'] * 6 + ['prep'] * 6 + ['tense'] * 6 + ['pron'] * 6 + ['adjadv'] * 6 + \
      ['comp'] * 6 + ['quant'] * 6 + ['conj'] * 6 + ['dneg'] * 6 + ['modal'] * 6 + ['gerund'] * 6 + \
      ['narr'] * 6 + ['pass'] * 6 + ['qorder'] * 6 + ['cond'] * 6 + \
      ['word'] * 6 + ['spell'] * 6 + ['conf'] * 6 + ['poss'] * 6
CAT[99] = 'prep'
CAT[101] = 'prep'
CAT[100] = 'comp'
CORR = [
 'does', 'are', 'has', 'barks', 'were', 'go',
 'an', 'an', 'the east', 'the best', 'by bus', 'the highest',
 'good at', 'in June', 'discussed', 'married to', 'insisted on going', 'arrived at',
 'went', 'gone', 'were playing', 'called', 'finished', 'knows',
 'I', 'yours', 'me', 'its', 'me', 'themselves',
 'beautifully', 'quickly', 'beautiful', 'softly', 'carefully', 'sweet',
 'taller', 'best', 'senior to', 'than', 'cleverer', 'bigger',
 'many', 'fewer', 'much', 'a little', 'many', 'less',
 '--drop but--', '--drop so--', 'are', 'but also', 'but', 'study',
 'anything', 'anywhere', 'anything', 'can hardly', 'came', 'anybody',
 'swim', 'go', 'study', 'be able to', 'go', 'worry',
 'reading', 'to go', 'to go', 'to meeting', 'walking', 'answering',
 'was', 'told', 'asked where', 'would', 'were', 'said',
 'written', 'cleaned', 'was', 'been', 'repaired', 'spoken',
 'is he', 'will you', 'does this book cost', 'are you', 'does she', 'did you meet',
 'rains', 'studied', 'would have passed', 'were', 'work', 'will pass',
 'returned', '--drop again--', 'that', '--drop about--', 'wiser', '--drop into--',
 'intelligent', 'letter', 'weather', 'beautiful', 'definition', 'friend',
 'affect', 'lay', 'principle', 'prescription', 'hard work', 'advice',
 "boys'", 'Its', "girls'", "parents'", 'dogs', "We're",
]

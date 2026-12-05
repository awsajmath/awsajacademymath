"""Number words (US style, no "and") and place names, shared by the CPV bank and the mental skills."""
ONES = ('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen '
        'eighteen nineteen').split()
TENS = 'zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()
PLACE = {1: 'ones', 10: 'tens', 100: 'hundreds', 1000: 'thousands', 10000: 'ten thousands', 100000: 'hundred thousands'}


def words(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('-' + ONES[n % 10] if n % 10 else '')
    if n < 1000: return ONES[n // 100] + ' hundred' + (' ' + words(n % 100) if n % 100 else '')
    if n < 10 ** 6: return words(n // 1000) + ' thousand' + (' ' + words(n % 1000) if n % 1000 else '')
    return words(n // 10 ** 6) + ' million' + (' ' + words(n % 10 ** 6) if n % 10 ** 6 else '')

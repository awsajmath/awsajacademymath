def ch(q, opts, a, slide):
    o = ", ".join(f'"{x}"' for x in opts)
    return f"q=f'{q}{{choices([{o}])}}', a=\"{a}\", slide=\"{slide}\""
def bx(q, after, a, slide):
    return f"q=f'{q}<p class=\"big\">{after}</p>', a=\"{a}\", slide=\"{slide}\""

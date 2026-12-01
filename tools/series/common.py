import html

class _P(dict):
    def __missing__(self, k): return "{{fig:%s}}" % k
P = _P()

def L(ing, text): return f'<a href="../ingredient/{ing}.html">{text}</a>'

def card(ing, name, what, body, dose, best):
    """One ingredient explained: name (linked), what it is, plain-language explanation, dose, best use."""
    return (f'<h3>{L(ing, name)}</h3><p class="small muted"><strong>What it is:</strong> {what}</p>'
            f'<p>{body}</p><p class="small"><strong>Use at:</strong> {dose} &nbsp;·&nbsp; <strong>Best in:</strong> {best}</p>\n')

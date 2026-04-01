def render_apple_card():
    return '<div class="card"><h2>Apple</h2><p>Price: 50</p></div>'


def render_banana_card():
    return '<div class="card"><h2>Banana</h2><p>Price: 30</p></div>'


def render_cherry_card():
    return '<div class="card"><h2>Cherry</h2><p>Price: 80</p></div>'

def render_card(name,price):
    if name == 'Apple' and price == 50:
        return '<div class="card"><h2>Apple</h2><p>Price: 50</p></div>'
    elif name == 'Banana' and price == 30:
        return '<div class="card"><h2>Banana</h2><p>Price: 30</p></div>'
    elif name == 'Cherry' and price == 80:
        return '<div class="card"><h2>Cherry</h2><p>Price: 80</p></div>'

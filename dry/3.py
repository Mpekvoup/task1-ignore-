def render_apple_card():
    return '<div class="card"><h2>Apple</h2><p>Price: 50</p></div>'


def render_banana_card():
    return '<div class="card"><h2>Banana</h2><p>Price: 30</p></div>'


def render_cherry_card():
    return '<div class="card"><h2>Cherry</h2><p>Price: 80</p></div>'


def render_card(name, price):
    return f'<div class="card"><h2>{name}</h2><p>Price: {price}</p></div>'

products = [
    ("Apple", 50),
    ("Banana", 30),
    ("Cherry", 80),
]

cards = [render_card(name, price) for name, price in products]

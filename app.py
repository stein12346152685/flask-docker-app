"""Nuuan Bakes landing page.

Everything the bakery may want to change lives in SITE and MENU below.
Run `python build.py` after editing to refresh the static site in public/.
"""
from flask import Flask, render_template

app = Flask(__name__)

SITE = {
    "name": "nuuanbakes",
    "city": "Kuala Lumpur",
    "hours": "9am – 4pm",
    "closed": "Closed Wednesday & Thursday",
    "instagram": "https://www.instagram.com/nuuanbakes/",
    "whatsapp": "https://wa.me/60162660983",
    "phone": "+60 16-266 0983",
    "email": "nuuanbakes@gmail.com",
    "address": ["AS-35, back side, Jalan Hang Tuah 3", "Salak South Garden, 57100 Kuala Lumpur"],
    "maps": "https://www.google.com/maps/search/?api=1&query=AS-35+Jalan+Hang+Tuah+3+Salak+South+Garden+57100+Kuala+Lumpur",
    "preorder": "https://linktr.ee/nuuanbakes",
}

MENU = [
    {
        "id": "choux",
        "title": "Choux",
        "note": "Crisp macaron and craquelin shells, filled to order.",
        "items": [
            {"name": "Charcoal Macaron Choux", "desc": "Our seasonal black shell, piped with a soft white cream.", "img": "charcoal-choux.jpg", "tag": "Seasonal"},
            {"name": "Banoffee Macaron Choux", "desc": "Banana, caramel and cream under a chocolate macaron crust.", "img": "banoffee-choux.jpg", "tag": "New"},
            {"name": "Coconut Mango Choux", "desc": "Coconut soft mochi, fresh mango and a tropical curd.", "img": "mango-choux.jpg"},
            {"name": "French Vanilla Meringue Choux", "desc": "A cracked shell around a cool vanilla cream.", "img": "vanilla-choux.jpg"},
            {"name": "Signature Citrus & Basil Choux", "desc": "Bright citrus, a little green basil."},
        ],
    },
    {
        "id": "ciabatta",
        "title": "Ciabatta",
        "note": "Cultured milk dough, fresh dill, crisp crust, open crumb.",
        "items": [
            {"name": "Classic Set", "desc": "Crisp ciabatta with whipped butter, molasses sugar, sea salt and a cold side.", "img": "classic-set.jpg"},
            {"name": "Black Sesame Ciabatta", "desc": "A nutty loaf, served with whipped butter, molasses sugar and a cold side.", "img": "sesame-ciabatta.jpg"},
            {"name": "Torched Mentaiko Dill Ciabatta", "desc": "Dill bun, torched mentaiko, a soft pink centre.", "img": "mentaiko-ciabatta.jpg"},
            {"name": "Cinnamon Molasses Ciabatta", "desc": "Rolled in fine cinnamon sugar and filled with caramelised molasses and cinnamon butter.", "img": "cinnamon-ciabatta.jpg"},
            {"name": "Ham & Cheese Ciabatta", "desc": "The warm favourite.", "img": "ciabatta-tray.jpg"},
        ],
    },
    {
        "id": "cakes",
        "title": "Cakes & tarts",
        "note": "Whole cakes to order, slices on the counter.",
        "items": [
            {"name": "Berries Citron Tart 6”", "desc": "Strawberry, blueberry, cherry and black raspberry over citron cream.", "img": "berries-tart.jpg", "tag": "Whole cake"},
            {"name": "Lemon Sesame⁴ Tart", "desc": "Charcoal sesame shell, zesty lemon jelly, sesame ganache, sponge and praline.", "img": "lemon-sesame-tart.jpg"},
            {"name": "Fuwa Cheesecake", "desc": "Cloud-like layers of yoghurt, fruit and baked cheese. Made for slow afternoons.", "img": "fuwa-cheesecake.jpg"},
        ],
    },
    {
        "id": "drinks",
        "title": "To drink",
        "note": "Made to balance something sweet.",
        "items": [
            {"name": "Coffee Melon", "desc": "Oolong coffee cold brew over sparkling clarified melon juice.", "img": "coffee-melon.jpg"},
            {"name": "Oolong, pineapple, espresso", "desc": "Cold cups, finished with a dried pineapple flower.", "img": "pineapple-cups.jpg"},
        ],
    },
]


@app.route("/")
def index():
    return render_template("index.html", site=SITE, menu=MENU)


@app.route("/healthz")
def healthz():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

# superheroes.py
from flask import Blueprint, abort, render_template

# 'superheroes' is the blueprint's name used by url_for()
superheroes_bp = Blueprint('superheroes', __name__, url_prefix='/superheroes')

HEROES = [
    {
        "slug": "spider-man",
        "hero_name": "Spider-Man",
        "icon": "bi bi-buildings",
        "description": (
            "A Queens teenager bitten by a radioactive spider who gains "
            'wall-crawling agility, super strength, and a danger-warning "spider-sense."'
        ),
        "image_url": (
            "https://static.wikia.nocookie.net/marveldatabase/images/b/b6/"
            "Spider-Man_Brand_New_Day_poster_019_textless.jpg/revision/latest"
            "?cb=20260712184336"
        ),
    },
    {
        "slug": "thor",
        "hero_name": "Thor",
        "icon": "bi bi-hammer",
        "description": (
            "The Asgardian god of thunder who commands lightning and flight "
            "using his enchanted hammer, Mjolnir."
        ),
        "image_url": (
            "https://upload.wikimedia.org/wikipedia/en/3/3c/"
            "Chris_Hemsworth_as_Thor.jpg?utm_source=en.wikipedia.org"
            "&utm_campaign=index&utm_content=original"
        ),
    },
    {
        "slug": "iron-man",
        "hero_name": "Iron Man",
        "icon": "bi bi-robot",
        "description": (
            "A genius billionaire inventor who fights global threats inside "
            "a high-tech, weaponized suit of powered armor."
        ),
        "image_url": (
            "https://disney.images.edge.bamgrid.com/ripcut-delivery/v2/"
            "variant/disney/d5a2ec45-de78-4b8d-a838-542676817eac/compose"
            "?format=webp&width=2560"
        ),
    },
    {
        "slug": "captain-america",
        "hero_name": "Captain America",
        "icon": "bi bi-star",
        "description": (
            "A World War II soldier enhanced to peak human perfection by an "
            "experimental serum who wields an indestructible vibranium shield."
        ),
        "image_url": (
            "https://media.wired.com/photos/59270140f3e2356fd800b27f/"
            "4:3/w_929,h_697,c_limit/CAHP.jpg"
        ),
    },
    {
        "slug": "hulk",
        "hero_name": "Hulk",
        "icon": "bi bi-person-arms-up",
        "description": (
            "A brilliant physicist exposed to gamma radiation who transforms "
            "into a towering, nearly unstoppable green powerhouse whenever enraged."
        ),
        "image_url": (
            "https://static.wikia.nocookie.net/marvelcinematicuniverse/images/"
            "2/29/Hulk_Infobox.jpg/revision/latest?cb=20260925124237"
        ),
    },
]

@superheroes_bp.route('/', strict_slashes=False)
def index():
    return render_template("index.html", heroes=HEROES, is_detail=False)


@superheroes_bp.route("/<hero_slug>")
def hero_detail(hero_slug):
    hero = next((hero for hero in HEROES if hero["slug"] == hero_slug), None)
    if hero is None:
        abort(404)
    return render_template("index.html", heroes=[hero], is_detail=True)

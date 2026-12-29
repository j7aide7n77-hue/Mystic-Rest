import time
import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Mystic Rest", page_icon="🌿", layout="wide")

BACKDROP_SVGS = {
    "New England Autumn Woods": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs><linearGradient id="autSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#d35400"/><stop offset="55%" stop-color="#f39c12"/><stop offset="100%" stop-color="#fcf3cf"/></linearGradient></defs>
            <rect width="800" height="245" fill="url(#autSky)"/>
            <circle cx="650" cy="70" r="36" fill="#fff9db" opacity="0.9"/>
            <g opacity="0.92">
                <circle cx="30" cy="175" r="55" fill="#922b21"/><circle cx="95" cy="160" r="62" fill="#d35400"/><circle cx="170" cy="180" r="50" fill="#e67e22"/>
                <circle cx="245" cy="155" r="65" fill="#b03a2e"/><circle cx="325" cy="178" r="52" fill="#d68910"/><circle cx="485" cy="175" r="55" fill="#922b21"/>
                <circle cx="565" cy="160" r="65" fill="#d35400"/><circle cx="650" cy="178" r="54" fill="#e67e22"/><circle cx="730" cy="162" r="62" fill="#a04000"/>
            </g>
            <g fill="#fdfefe"><rect x="60" y="165" width="9" height="65"/><rect x="145" y="160" width="10" height="70"/><rect x="535" y="162" width="9" height="68"/><rect x="715" y="158" width="10" height="72"/></g>
            <rect y="225" width="800" height="255" fill="#5d8a3c"/>
            <path d="M0,255 Q260,215 530,260 T800,235 L800,480 L0,480 Z" fill="#4a752c"/>
            <path d="M0,310 Q220,285 410,305 T800,290 L800,328 Q600,342 410,322 T0,330 Z" fill="#3498db" opacity="0.75"/>
            <rect x="365" y="282" width="85" height="52" rx="6" fill="#8d6e63" stroke="#5d4037" stroke-width="3"/>
            <path d="M350,480 Q385,395 405,334 L425,334 Q445,395 485,480 Z" fill="#b89f7d" opacity="0.85"/>
        </svg>''',
    "Sunny Meadow": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs><linearGradient id="sunSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#2980b9"/><stop offset="50%" stop-color="#48dbfb"/><stop offset="100%" stop-color="#dff9fb"/></linearGradient></defs>
            <rect width="800" height="240" fill="url(#sunSky)"/>
            <circle cx="105" cy="65" r="36" fill="#ffeaa7"/>
            <g fill="#ffffff" opacity="0.92"><circle cx="230" cy="65" r="24"/><circle cx="258" cy="58" r="32"/><circle cx="560" cy="55" r="22"/><circle cx="588" cy="48" r="30"/></g>
            <path d="M0,215 Q190,145 400,205 T800,170 L800,245 L0,245 Z" fill="#7bed9f"/>
            <rect x="195" y="162" width="48" height="32" fill="#f5f6fa" stroke="#dcdde1" stroke-width="2"/><polygon points="188,162 219,138 250,162" fill="#e55039"/>
            <rect y="225" width="800" height="255" fill="#2ed573"/>
            <path d="M0,260 Q250,220 520,265 T800,240 L800,480 L0,480 Z" fill="#26af61"/>
            <ellipse cx="625" cy="365" rx="105" ry="42" fill="#48dbfb" stroke="#95a5a6" stroke-width="6"/>
        </svg>''',
    "Twilight Firefly Glade": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs><linearGradient id="twiSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#060c1f"/><stop offset="55%" stop-color="#1e3799"/><stop offset="100%" stop-color="#4a69bd"/></linearGradient></defs>
            <rect width="800" height="240" fill="url(#twiSky)"/>
            <circle cx="660" cy="65" r="30" fill="#f6e58d"/>
            <path d="M0,235 L55,130 L110,235 L165,115 L220,235 L275,140 L325,235 L485,235 L540,120 L595,235 L650,135 L705,235 L760,125 L800,235 Z" fill="#0c1836"/>
            <rect y="225" width="800" height="255" fill="#18222b"/>
            <path d="M0,255 Q300,225 580,260 T800,245 L800,480 L0,480 Z" fill="#212f3b"/>
            <g fill="#f9ca24"><circle cx="160" cy="275" r="4"/><circle cx="310" cy="245" r="3.5"/><circle cx="470" cy="290" r="4.5"/><circle cx="620" cy="260" r="4"/></g>
        </svg>''',
    "Castle Stone Cloister": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="235" fill="#82ccdd"/>
            <rect x="20" y="45" width="75" height="190" fill="#636e72"/><polygon points="12,45 57,10 102,45" fill="#b33939"/>
            <rect x="705" y="45" width="75" height="190" fill="#636e72"/><polygon points="698,45 743,10 788,45" fill="#b33939"/>
            <rect x="95" y="95" width="610" height="140" fill="#7f8fa6"/>
            <path d="M95,95 L95,70 L130,70 L130,95 L170,95 L170,70 L205,70 L205,95 L595,95 L595,70 L630,70 L630,95 L670,95 L670,70 L705,70 L705,95 Z" fill="#57606f"/>
            <rect x="335" y="115" width="130" height="120" rx="65" fill="#1e272e" stroke="#57606f" stroke-width="7"/>
            <rect y="225" width="800" height="255" fill="#4a6b48"/>
            <path d="M335,480 L360,235 L440,235 L465,480 Z" fill="#a4b0be"/>
            <path d="M0,335 L800,335 L800,375 L0,375 Z" fill="#95a5a6" opacity="0.85"/>
        </svg>''',
    "Misty Apothecary Clearing": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="235" fill="#829ab1"/>
            <path d="M0,210 Q180,115 390,185 T800,145 L800,235 L0,235 Z" fill="#486581" opacity="0.7"/>
            <ellipse cx="210" cy="212" rx="220" ry="24" fill="#f0f4f8" opacity="0.5"/><ellipse cx="600" cy="202" rx="240" ry="26" fill="#f0f4f8" opacity="0.5"/>
            <rect y="225" width="800" height="255" fill="#486b44"/>
            <ellipse cx="400" cy="365" rx="185" ry="66" fill="#53784e" stroke="#9fb3c8" stroke-width="6" stroke-dasharray="16,10"/>
            <rect x="635" y="212" width="85" height="32" rx="3" fill="#6e472b"/>
            <circle cx="655" cy="205" r="6" fill="#9b59b6"/><circle cx="678" cy="205" r="6" fill="#2ecc71"/><circle cx="700" cy="205" r="6" fill="#3498db"/>
        </svg>''',
    "Moonlit Ruins": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="235" fill="#090726"/>
            <circle cx="150" cy="68" r="38" fill="#dff9fb" opacity="0.9"/>
            <rect x="95" y="115" width="34" height="120" fill="#535c68"/><rect x="175" y="135" width="34" height="100" fill="#535c68"/><rect x="88" y="102" width="130" height="18" fill="#718093"/>
            <rect x="615" y="125" width="36" height="110" fill="#535c68"/><rect x="680" y="155" width="32" height="80" fill="#535c68"/>
            <path d="M102,120 Q130,165 112,215 M182,140 Q165,180 185,220" stroke="#2ecc71" stroke-width="4" fill="none" opacity="0.75"/>
            <rect y="225" width="800" height="255" fill="#1e272e"/>
            <path d="M0,260 Q320,230 600,265 T800,245 L800,480 L0,480 Z" fill="#182026"/>
        </svg>'''
}

CRAFT_RECIPES = [
    {"name": "🌟 Sun-Glass Prism", "cat": "Decor", "size": 46, "rate": 18, "m1": "🌻 Sunlit Pollen", "c1": 3, "m2": "🧱 Carved Stone", "c2": 2},
    {"name": "🌿 Verdant Trellis", "cat": "Flora", "size": 52, "rate": 24, "m1": "🌿 Lush Frond", "c1": 4, "m2": "🦋 Silk Dust", "c2": 2},
    {"name": "🔮 Arcane Ley-Stone", "cat": "Decor", "size": 56, "rate": 32, "m1": "🌱 Sage Leaf", "c1": 3, "m2": "🔥 Ember Ash", "c2": 3},
    {"name": "🧚 Meadow Sprite", "cat": "Wildlife", "size": 34, "rate": 42, "m1": "🌻 Sunlit Pollen", "c1": 4, "m2": "🦋 Silk Dust", "c2": 4},
    {"name": "⛲ Whispering Wellspring", "cat": "Decor", "size": 66, "rate": 58, "m1": "🧱 Carved Stone", "c1": 5, "m2": "🌾 Moonlit Grain", "c2": 4},
    {"name": "🐉✨ Astral Familiar", "cat": "Wildlife", "size": 50, "rate": 85, "m1": "🔥 Ember Ash", "c1": 5, "m2": "🦔 Silver Quill", "c2": 5}
]

NEIGHBORS = [
    {"id": "pip", "name": "🧑‍🌾 Pip the Seed-Gatherer", "lvl": 1, "land": "Sunlit Seedbed", "gift": "🌻 Sunlit Pollen", "req_mat": "🌿 Lush Frond", "req_qty": 2, "xp": 65, "rew": 55},
    {"id": "rowan", "name": "👷 Rowan the Stonewright", "lvl": 8, "land": "Quarry Terrace", "gift": "🧱 Carved Stone", "req_mat": "🌻 Sunlit Pollen", "req_qty": 3, "xp": 140, "rew": 120},
    {"id": "lyra", "name": "🧙‍♀️ Lyra the Apothecary", "lvl": 20, "land": "Misty Herb Hollow", "gift": "🌱 Sage Leaf", "req_mat": "🔥 Ember Ash", "req_qty": 4, "xp": 320, "rew": 280},
    {"id": "eldrin", "name": "🧝 Eldrin the Beast-Tamer", "lvl": 40, "land": "Starlight Menagerie", "gift": "🦋 Silk Dust", "req_mat": "🦔 Silver Quill", "req_qty": 5, "xp": 750, "rew": 680}
]

STORY_BY_WORLD = {
    "🌿 Enchanted Garden": [
        {"lvl": 1, "title": "Ch. I: Awaken the Spring", "story": "Balance starter Flora, Decor, and Wildlife to awaken 1.5x Harmony!", "req_item": "🌻 Sunflower", "flora": 2, "decor": 1, "wild": 1, "tends": 1, "xp": 120, "rew": 80},
        {"lvl": 5, "title": "Ch. II: Whispers in the Canopy", "story": "Plant a Tulip Patch (Lvl 4) to welcome new critters.", "req_item": "🌷 Tulip Patch", "flora": 4, "decor": 2, "wild": 2, "tends": 3, "xp": 260, "rew": 180},
        {"lvl": 15, "title": "Ch. III: The Songbird's Bath", "story": "Place a Birdbath (Lvl 10) and a Fairy Ring (Lvl 15).", "req_item": "🍄 Fairy Ring", "flora": 5, "decor": 4, "wild": 3, "tends": 6, "xp": 520, "rew": 400},
        {"lvl": 30, "title": "Ch. IV: Lanternglow Blossom", "story": "Illuminate a Stone Lantern (Lvl 28) at twilight.", "req_item": "🏮 Stone Lantern", "flora": 7, "decor": 6, "wild": 5, "tends": 10, "xp": 950, "rew": 800},
        {"lvl": 50, "title": "Ch. V: Willow & Fountain", "story": "Build a grand centerpiece with a Weeping Willow (Lvl 46).", "req_item": "🌳 Weeping Willow", "flora": 9, "decor": 8, "wild": 7, "tends": 15, "xp": 1600, "rew": 1450},
        {"lvl": 75, "title": "Ch. VI: Sovereign of the Glade", "story": "Build a Sun Gazebo (Lvl 70) to welcome rare visitors.", "req_item": "🏛️ Sun Gazebo", "flora": 12, "decor": 10, "wild": 9, "tends": 22, "xp": 2500, "rew": 2600},
        {"lvl": 100, "title": "Ch. VII: Golden Age of Mystic Rest", "story": "Crown your sanctuary with the Golden World Tree (Lvl 100)!", "req_item": "🌳✨ Golden World Tree", "flora": 15, "decor": 12, "wild": 12, "tends": 30, "xp": 5000, "rew": 5000}
    ],
    "🏰 Medieval Courtyard": [
        {"lvl": 1, "title": "Ch. I: Rekindle the Hearth", "story": "Balance starter Flora, Decor, and Wildlife to awaken 1.5x Harmony!", "req_item": "🌱 Herb Spiral", "flora": 2, "decor": 1, "wild": 1, "tends": 1, "xp": 120, "rew": 80},
        {"lvl": 5, "title": "Ch. II: Lavender & Torchlight", "story": "Plant Wild Lavender (Lvl 4) beside an Iron Brazier (Lvl 2).", "req_item": "🪻 Wild Lavender", "flora": 4, "decor": 2, "wild": 2, "tends": 3, "xp": 260, "rew": 180},
        {"lvl": 15, "title": "Ch. III: Forge & Banner", "story": "Set up a Blacksmith Anvil (Lvl 10) and raise a Knight Banner (Lvl 15).", "req_item": "🛡️ Knight Banner", "flora": 5, "decor": 4, "wild": 3, "tends": 6, "xp": 520, "rew": 400},
        {"lvl": 30, "title": "Ch. IV: The Mossy Sentinel", "story": "Carve a Mossy Statue (Lvl 28) beneath Whispering Pines.", "req_item": "🗿 Mossy Statue", "flora": 7, "decor": 6, "wild": 5, "tends": 10, "xp": 950, "rew": 800},
        {"lvl": 50, "title": "Ch. V: Ancient Oak & Well", "story": "Restore the Stone Well (Lvl 46) in the courtyard.", "req_item": "⛲ Stone Well", "flora": 9, "decor": 8, "wild": 7, "tends": 15, "xp": 1600, "rew": 1450},
        {"lvl": 75, "title": "Ch. VI: Unicorn's Obelisk", "story": "Raise a Runic Obelisk (Lvl 70) to attract a Silver Unicorn.", "req_item": "🔮 Runic Obelisk", "flora": 12, "decor": 10, "wild": 9, "tends": 22, "xp": 2500, "rew": 2600},
        {"lvl": 100, "title": "Ch. VII: Sovereign of the Citadel", "story": "Raise the Arcane Citadel (Lvl 100) to complete the Golden Age!", "req_item": "👑 Arcane Citadel", "flora": 15, "decor": 12, "wild": 12, "tends": 30, "xp": 5000, "rew": 5000}
    ]
}
THEMES = {
    "🌿 Enchanted Garden": {
        "save_key": "mystic_rest_v10_garden",
        "currency": "Dewdrops 💧",
        "starter_unlocked": ["🌻 Sunflower", "🌿 Lush Fern", "🧱 Brick Pile", "🦋 Monarch Butterfly"],
        "starter_items": [
            {"label": "🌻 Sunflower", "emoji": "🌻", "size": 44, "x": 28, "y": 62, "anim": False},
            {"label": "🦋 Monarch Butterfly", "emoji": "🦋", "size": 26, "x": 58, "y": 38, "anim": True}
        ],
        "backdrops": ["New England Autumn Woods", "Sunny Meadow", "Twilight Firefly Glade"],
        "items": {
            "Flora": {
                "🌻 Sunflower": (44, 1, 0, 2), "🌿 Lush Fern": (36, 1, 0, 2), "🌹 Rose Bush": (40, 2, 30, 4),
                "🌱 Meadow Sprout": (28, 3, 45, 5), "🌷 Tulip Patch": (34, 4, 65, 6), "🍀 Lucky Clover": (30, 5, 85, 7),
                "🌼 Daisy Cluster": (32, 7, 110, 9), "🌾 Golden Wheat": (38, 8, 130, 10), "🎃 Autumn Pumpkin": (34, 10, 160, 12),
                "🪻 Bluebell Tuft": (34, 12, 195, 14), "🍄 Fairy Ring": (36, 15, 240, 16), "🌻 Sunburst Bush": (44, 17, 280, 18),
                "🌺 Hibiscus Shrub": (42, 20, 340, 22), "🌵 Desert Prickly Pear": (40, 22, 390, 24), "🍁 Red Maple Sapling": (54, 25, 450, 27),
                "🌸 Cherry Blossom": (68, 28, 520, 30), "🌿 Mint & Thyme Bed": (34, 30, 580, 33), "🥀 Velvet Rose": (38, 33, 650, 36),
                "🎋 Bamboo Grove": (58, 36, 720, 40), "🌻 Giant Sunflower": (56, 38, 800, 43), "🌾 Silver Reed": (44, 40, 880, 46),
                "🍂 Amber Oak": (72, 43, 950, 50), "🌳 Weeping Willow": (76, 46, 1050, 55), "🌷 Royal Tulip": (38, 48, 1150, 59),
                "🌵 Saguaro Cactus": (56, 50, 1250, 64), "🌿 Hanging Ivy": (44, 52, 1320, 68), "🪷 Crystal Lotus": (44, 55, 1420, 72),
                "🌴 Coastal Coconut": (70, 58, 1550, 77), "🍄 Glowing Toadstool": (38, 60, 1680, 82), "🌸 Sakura Arch": (74, 62, 1800, 87),
                "🌲 Alpine Pine": (74, 65, 1950, 92), "🌺 Sunset Hibiscus": (46, 68, 2100, 97), "🌲 Giant Sequoia": (88, 70, 2250, 102),
                "🌿 Whispering Reed": (46, 72, 2400, 108), "🌻 Solar Daisy": (42, 75, 2580, 114), "🍁 Golden Birch": (72, 77, 2750, 120),
                "🪷 Starlight Lily": (46, 80, 2950, 126), "🎋 Jade Bamboo": (64, 82, 3150, 132), "🌴 Sunlit Palm": (72, 85, 3350, 138),
                "🌸 Moonlit Cherry": (76, 87, 3550, 144), "🍄 Astral Mushroom": (42, 90, 3750, 150), "🌳 Elder Banyan": (86, 92, 3950, 156),
                "🌺 Phoenix Flower": (48, 94, 4150, 162), "🌲 Frost Pine": (80, 96, 4350, 168), "🪷 Eternal Lotus": (50, 97, 4550, 172),
                "🌳 Spirit Willow": (84, 98, 4750, 176), "🌸 Celestial Sakura": (86, 99, 4950, 180), "🌳✨ Golden World Tree": (96, 100, 5500, 200),
                "🌿✨ Astral Fern": (52, 100, 5200, 190), "🌻✨ Sunburst Crown": (58, 100, 5350, 195)
            },
            "Decor": {
                "🧱 Brick Pile": (32, 1, 0, 2), "🪵 Picket Fence": (38, 2, 30, 4), "🪨 River Pebble": (28, 3, 45, 5),
                "🪨 Mossy Boulder": (40, 4, 60, 6), "🪵 Cedar Log": (38, 5, 80, 7), "🪴 Terracotta Planter": (34, 7, 105, 9),
                "🪣 Wooden Bucket": (30, 8, 125, 10), "🛁 Birdbath": (42, 10, 155, 12), "🕯️ Garden Candle": (28, 12, 190, 14),
                "🪧 Wooden Signpost": (38, 15, 230, 16), "🧺 Picnic Basket": (34, 17, 275, 18), "🪑 Garden Bench": (46, 20, 330, 22),
                "🎐 Wind Chime": (34, 22, 380, 24), "🛞 Wagon Wheel": (40, 25, 435, 27), "🏮 Stone Lantern": (40, 28, 495, 30),
                "🪴 Hanging Basket": (36, 30, 560, 33), "🪹 Woven Birdhouse": (38, 33, 630, 36), "🌉 Arch Footbridge": (64, 36, 700, 40),
                "🪨 Zen Rock Stack": (38, 38, 780, 43), "🫖 Tea Table": (44, 40, 860, 46), "🏮 Paper Lantern": (38, 43, 940, 50),
                "⛲ Marble Fountain": (60, 46, 1040, 55), "🪵 Swing Chair": (54, 48, 1140, 59), "🪞 Pond Mirror": (42, 50, 1240, 64),
                "🕰️ Mossy Sundial": (44, 52, 1340, 68), "🗿 Garden Gnome": (34, 55, 1450, 72), "🎐 Bamboo Fountain": (48, 58, 1580, 77),
                "🛋️ Vine Loveseat": (52, 60, 1700, 82), "🏺 Amphora Vase": (40, 62, 1820, 87), "🌉 Koi Pond Bridge": (68, 65, 1960, 92),
                "🕯️ Fairy Lamp": (38, 68, 2100, 97), "🏛️ Sun Gazebo": (78, 70, 2250, 102), "⛲ Tiered Cascade": (64, 72, 2400, 108),
                "🗿 Mossy Totem": (54, 75, 2580, 114), "🎐 Crystal Chime": (38, 77, 2750, 120), "🏛️ Marble Pergola": (80, 80, 2950, 126),
                "🏮 Golden Pagoda": (74, 82, 3150, 132), "⛩️ Spirit Torii Gate": (82, 85, 3350, 138), "⛲ Starlight Basin": (62, 87, 3550, 144),
                "🕰️ Celestial Clock": (52, 90, 3750, 150), "🏛️ Rose Pavillion": (82, 92, 3950, 156), "💎 Crystal Prism": (46, 94, 4150, 162),
                "⛩️ Jade Shrine": (78, 96, 4350, 168), "⛲ Astral Spring": (68, 97, 4550, 172), "🏛️ Elysian Arch": (84, 98, 4750, 176),
                "🏮 Sunlit Beacon": (60, 99, 4950, 180), "🔭 Astral Observatory": (88, 100, 5500, 200),
                "💎✨ Harmony Obelisk": (76, 100, 5200, 190), "🏛️✨ Sanctuary Temple": (92, 100, 5350, 195)
            },
            "Wildlife": {
                "🦋 Monarch Butterfly": (26, 1, 0, 3), "🐸 Garden Frog": (24, 2, 35, 5), "🐌 Mossy Snail": (20, 3, 50, 6),
                "🐝 Honeybee": (22, 4, 75, 7), "🐛 Fuzzy Caterpillar": (20, 5, 95, 8), "🐞 Lucky Ladybug": (20, 7, 120, 10),
                "🐜 Leafcutter Ant": (18, 8, 145, 12), "🐦 Songbird": (26, 10, 175, 14), "🦗 Cricket": (20, 12, 215, 16),
                "🐿️ Red Squirrel": (26, 15, 260, 18), "🦔 Garden Hedgehog": (24, 17, 310, 21), "🐇 Meadow Rabbit": (28, 20, 370, 24),
                "🐢 Pond Turtle": (26, 22, 425, 27), "🦋 Blue Morpho": (28, 25, 480, 30), "🦆 Pond Duck": (30, 28, 540, 33),
                "🦎 Sun Gecko": (24, 30, 610, 36), "🕊️ White Dove": (28, 33, 690, 40), "✨ Firefly": (22, 36, 780, 45),
                "🦫 Creek Beaver": (32, 38, 860, 49), "🦉 Twilight Owl": (30, 40, 950, 53), "🦦 River Otter": (32, 43, 1020, 56),
                "🦊 Woodland Fox": (36, 46, 1120, 60), "🦝 Bandit Raccoon": (32, 48, 1220, 65), "🦩 Pink Flamingo": (38, 50, 1320, 70),
                "🦡 Honey Badger": (32, 52, 1430, 75), "🦢 White Swan": (40, 55, 1550, 80), "🦌 Fawn": (34, 58, 1690, 86),
                "🦜 Sun Parakeet": (30, 60, 1830, 92), "🕊️ Turtle Dove": (30, 62, 1980, 98), "🦌 Meadow Doe": (40, 65, 2100, 102),
                "🦊 Silver Fox": (38, 68, 2250, 106), "🦚 Emerald Peacock": (44, 70, 2400, 110), "🦢 Black Swan": (42, 72, 2580, 116),
                "🦋 Luna Moth": (32, 75, 2760, 122), "🦉 Snow Owl": (34, 77, 2950, 128), "🐇 Moon Hare": (32, 80, 3150, 134),
                "🦊 Starlight Kitsune": (42, 82, 3350, 138), "🦌 Forest Spirit Deer": (48, 85, 3550, 144), "🦚 Royal White Peacock": (46, 87, 3750, 150),
                "🐢 Ancient Moss Tortoise": (44, 90, 3950, 156), "🦢 Astral Swan": (44, 92, 4150, 162), "🦋 Prism Butterfly": (36, 94, 4350, 168),
                "🦊 Nine-Tail Spirit": (48, 96, 4550, 174), "🦌 Elder Stag": (52, 97, 4750, 180), "🕊️ Halo Dove": (36, 98, 4950, 186),
                "🦚 Solar Peacock": (50, 99, 5150, 192), "🐦‍🔥 Celestial Phoenix": (54, 100, 5800, 210),
                "🦄✨ Garden Unicorn": (52, 100, 5500, 200), "🐉✨ Blossom Dragon": (56, 100, 5650, 205)
            }
        }
    },
    "🏰 Medieval Courtyard": {
        "save_key": "mystic_rest_v10_medieval",
        "currency": "Herbs 🌿",
        "starter_unlocked": ["🌱 Herb Spiral", "🌾 Moonlit Wheat", "🛢️ Oak Barrel", "🦔 Hedgehog"],
        "starter_items": [
            {"label": "🌱 Herb Spiral", "emoji": "🌱", "size": 42, "x": 32, "y": 64, "anim": False},
            {"label": "🦔 Hedgehog", "emoji": "🦔", "size": 24, "x": 62, "y": 72, "anim": True}
        ],
        "backdrops": ["Castle Stone Cloister", "Misty Apothecary Clearing", "Moonlit Ruins"],
        "items": {
            "Flora": {
                "🌱 Herb Spiral": (42, 1, 0, 2), "🌾 Moonlit Wheat": (38, 1, 0, 2), "🍄 Toadstool Ring": (32, 2, 30, 4),
                "🌿 Clover Patch": (30, 3, 45, 5), "🪻 Wild Lavender": (36, 4, 65, 6), "🌱 Bitter Mugwort": (32, 5, 85, 7),
                "🌿 Sage & Rosemary": (34, 7, 110, 9), "🌾 Barley Sheaf": (38, 8, 130, 10), "🥀 Thorny Briar": (36, 10, 160, 12),
                "🌼 Chamomile Tuft": (32, 12, 195, 14), "🎃 Harvest Gourd": (34, 15, 240, 16), "🍄 Red Cap Shroom": (32, 17, 280, 18),
                "🌿 Mandrake Root": (36, 20, 340, 22), "🌵 Spiny Thistle": (36, 22, 390, 24), "🌲 Young Fir": (54, 25, 450, 27),
                "🌲 Whispering Pine": (70, 28, 520, 30), "🌿 Wolfsbane": (36, 30, 580, 33), "🥀 Blood Rose": (38, 33, 650, 36),
                "🍇 Royal Vineyard": (52, 36, 720, 40), "🌾 Golden Rye": (42, 38, 800, 43), "🌿 Nightshade": (38, 40, 880, 46),
                "🍂 Russet Elm": (72, 43, 950, 50), "🌳 Ancient Oak": (78, 46, 1050, 55), "🪻 Dusk Lavender": (40, 48, 1150, 59),
                "🍄 Glowcap Cluster": (40, 50, 1250, 64), "🌿 Cloister Ivy": (44, 52, 1320, 68), "🌺 Moonflower": (42, 55, 1420, 72),
                "🌲 Dark Cypress": (72, 58, 1550, 77), "🌿 Silver Fern": (42, 60, 1680, 82), "🍇 Elderberry Bush": (48, 62, 1800, 87),
                "🌲 Ironwood Tree": (76, 65, 1950, 92), "🌺 Shadow Orchid": (44, 68, 2100, 97), "🌳 Eldertree": (86, 70, 2250, 102),
                "🌿 Ghost Mint": (42, 72, 2400, 108), "🍄 Fey Circle": (46, 75, 2580, 114), "🍂 Sentinel Ash": (74, 77, 2750, 120),
                "🌺 Starbloom": (46, 80, 2950, 126), "🌲 Rune Pine": (78, 82, 3150, 132), "🔮 Mana Crystal Bush": (52, 85, 3350, 138),
                "🌳 Whispering Willow": (80, 87, 3550, 144), "🍄 Void Shroom": (44, 90, 3750, 150), "🌳 Sovereign Oak": (88, 92, 3950, 156),
                "🌺 Dragonflower": (48, 94, 4150, 162), "🌲 Frostwood": (82, 96, 4350, 168), "🔮 Arcane Lotus": (50, 97, 4550, 172),
                "🌳 Astral Oak": (86, 98, 4750, 176), "🌺 Celestial Rose": (50, 99, 4950, 180), "🌳✨ Starlight Yggdrasil": (96, 100, 5500, 200),
                "🔮✨ Leyline Bush": (56, 100, 5200, 190), "🌿✨ Eternal Herb": (54, 100, 5350, 195)
            },
            "Decor": {
                "🛢️ Oak Barrel": (34, 1, 0, 2), "🔥 Iron Brazier": (40, 2, 30, 4), "🪵 Firewood Stack": (34, 3, 45, 5),
                "🪵 Chopping Block": (36, 4, 60, 6), "🪨 Cobble Cairn": (34, 5, 80, 7), "🕯️ Candelabra": (36, 7, 105, 9),
                "📦 Supply Crate": (34, 8, 125, 10), "⚒️ Blacksmith Anvil": (40, 10, 155, 12), "🪣 Iron Cauldron": (36, 12, 190, 14),
                "🛡️ Knight Banner": (48, 15, 230, 16), "⚔️ Weapon Rack": (44, 17, 275, 18), "🧪 Alchemy Table": (50, 20, 330, 22),
                "🧭 Brass Astrolabe": (38, 22, 380, 24), "🪑 Tavern Bench": (46, 25, 435, 27), "🗿 Mossy Statue": (52, 28, 495, 30),
                "🏺 Clay Amphora": (38, 30, 560, 33), "🕯️ Wall Torch": (36, 33, 630, 36), "📜 Scholar Lectern": (44, 36, 700, 40),
                "🎯 Archery Target": (44, 38, 780, 43), "⚖️ Apothecary Scale": (38, 40, 860, 46), "🛡️ Royal Crest": (46, 43, 940, 50),
                "⛲ Stone Well": (58, 46, 1040, 55), "🪵 Siege Cart": (54, 48, 1140, 59), "🪞 Scrying Mirror": (44, 50, 1240, 64),
                "⏳ Hourglass Stand": (40, 52, 1340, 68), "⚗️ Grand Cauldron": (54, 55, 1450, 72), "🗿 Gargoyle Perch": (50, 58, 1580, 77),
                "🛋️ Velvet Throne": (54, 60, 1700, 82), "🏺 Relic Urn": (42, 62, 1820, 87), "🌉 Drawbridge": (68, 65, 1960, 92),
                "🕯️ Ritual Brazier": (46, 68, 2100, 97), "🔮 Runic Obelisk": (70, 70, 2250, 102), "⛲ Lion Fountain": (64, 72, 2400, 108),
                "🗿 Knight Effigy": (56, 75, 2580, 114), "📜 Enchanted Tome": (40, 77, 2750, 120), "🏛️ Cloister Arch": (80, 80, 2950, 126),
                "🔮 Crystal Pedestal": (52, 82, 3150, 132), "🏰 Watchtower Keep": (84, 85, 3350, 138), "⛲ Mana Well": (64, 87, 3550, 144),
                "⏳ Chronos Pillar": (66, 90, 3750, 150), "🏰 Bastion Gate": (84, 92, 3950, 156), "💎 Soul Gem": (46, 94, 4150, 162),
                "🔮 Astral Altar": (68, 96, 4350, 168), "🏰 High Keep": (88, 97, 4550, 172), "🏛️ Grand Cathedral": (90, 98, 4750, 176),
                "🔥 Eternal Flame": (54, 99, 4950, 180), "👑 Arcane Citadel": (92, 100, 5500, 200),
                "🔮✨ Nexus Spire": (86, 100, 5200, 190), "🏰✨ Sovereign Fortress": (94, 100, 5350, 195)
            },
            "Wildlife": {
                "🦔 Hedgehog": (24, 1, 0, 3), "🐦‍⬛ Black Raven": (28, 2, 35, 5), "🐸 Toad": (24, 3, 50, 6),
                "🦇 Cave Bat": (26, 4, 75, 7), "🕷️ Cellar Spider": (20, 5, 95, 8), "🐀 Cloister Mouse": (22, 7, 120, 10),
                "🐌 Stone Snail": (20, 8, 145, 12), "🐈‍⬛ Courtyard Cat": (28, 10, 175, 14), "🦗 Hearth Cricket": (20, 12, 215, 16),
                "🦡 Badger": (30, 15, 260, 18), "🐿️ Pine Squirrel": (26, 17, 310, 21), "🦉 Barn Owl": (30, 20, 370, 24),
                "🐇 Hare": (28, 22, 425, 27), "🐦‍⬛ Rook": (28, 25, 480, 30), "🐗 Wild Boar": (36, 28, 540, 33),
                "🦎 Salamander": (26, 30, 610, 36), "🕊️ Castle Pigeon": (28, 33, 690, 40), "🔮 Forest Wisp": (24, 36, 780, 45),
                "🦊 Red Fox": (34, 38, 860, 49), "🦇 Dusk Bat": (28, 40, 950, 53), "🦦 Moat Otter": (32, 43, 1020, 56),
                "🦅 Royal Falcon": (36, 46, 1120, 60), "🦝 Night Raccoon": (32, 48, 1220, 65), "🦌 Forest Stag": (42, 50, 1320, 70),
                "🦡 Iron Badger": (34, 52, 1430, 75), "🐺 Dire Wolf": (42, 55, 1550, 80), "🦉 Great Horned Owl": (34, 58, 1690, 86),
                "🐈‍⬛ Familiar Cat": (30, 60, 1830, 92), "🐦‍⬛ Shadow Crow": (32, 62, 1980, 98), "🐺 Timber Wolf": (42, 65, 2100, 102),
                "🦅 Golden Eagle": (40, 68, 2250, 106), "🦄 Silver Unicorn": (48, 70, 2400, 110), "🐗 Tusked Boar": (40, 72, 2580, 116),
                "🔮 Arcane Wisp": (28, 75, 2760, 122), "🦉 Astral Owl": (36, 77, 2950, 128), "🐺 Frost Wolf": (44, 80, 3150, 134),
                "🦊 Ember Fox": (38, 82, 3350, 138), "🦁 Stone Griffin": (50, 85, 3550, 144), "🦅 Storm Hawk": (42, 87, 3750, 150),
                "🦎 Fire Drake": (42, 90, 3950, 156), "🦄 Starlight Unicorn": (50, 92, 4150, 162), "🦁 Royal Griffin": (52, 94, 4350, 168),
                "🐺 Fenrir Pup": (46, 96, 4550, 174), "🐉 Young Wyvern": (50, 97, 4750, 180), "🔮 Elder Wisp": (34, 98, 4950, 186),
                "🦅 Phoenix Guard": (52, 99, 5150, 192), "🐉 Ancient Dragon": (56, 100, 5800, 210),
                "🦄✨ Astral Pegasus": (54, 100, 5500, 200), "🦁✨ Celestial Chimera": (56, 100, 5650, 205)
            }
        }
    }
}
top_l, top_mid, top_r = st.columns([1.4, 0.8, 1.3])
with top_l:
    st.title("🌿 Mystic Rest")
with top_mid:
    st.write("")
    design_mode = st.toggle("🛠️ Design Mode", value=False, help="Toggle ON to edit backdrops, craft, visit neighbors, and shop!")
with top_r:
    active_theme_name = st.radio("World Profile (Separate Saves)", list(THEMES.keys()), horizontal=True)

theme = THEMES[active_theme_name]
currency_label = theme["currency"]
save_key = theme["save_key"]
world_stories = STORY_BY_WORLD[active_theme_name]

bg_state_key = f"backdrop_{save_key}"
if bg_state_key not in st.session_state or st.session_state[bg_state_key] not in theme["backdrops"]:
    st.session_state[bg_state_key] = theme["backdrops"][0]

unlocked_state_key = f"unlocked_{save_key}"
if unlocked_state_key not in st.session_state:
    st.session_state[unlocked_state_key] = list(theme["starter_unlocked"])

selected_state_key = f"selected_{save_key}"
if selected_state_key not in st.session_state:
    st.session_state[selected_state_key] = list(theme["items"]["Flora"].keys())[0]

catalog_flat = {}
for cat_name, cat_items in theme["items"].items():
    for item_label, stats in cat_items.items():
        catalog_flat[item_label] = {
            "emoji": item_label.split(" ")[0], "size": stats[0],
            "req_lvl": stats[1], "cost": stats[2], "rate": stats[3],
            "cat": cat_name, "anim": (cat_name == "Wildlife")
        }

for r in CRAFT_RECIPES:
    catalog_flat[r["name"]] = {
        "emoji": r["name"].split(" ")[0], "size": r["size"],
        "req_lvl": 1, "cost": 0, "rate": r["rate"],
        "cat": r["cat"], "anim": (r["cat"] == "Wildlife")
    }

if "action_cmd" not in st.session_state:
    st.session_state.action_cmd = ""

selected_item = st.session_state[selected_state_key]
if selected_item not in catalog_flat:
    selected_item = list(theme["items"]["Flora"].keys())[0]
    st.session_state[selected_state_key] = selected_item

active_size = catalog_flat[selected_item]["size"]

if design_mode:
    left_col, right_col = st.columns([1.3, 2.2])
    with left_col:
        tab_build, tab_shop, tab_craft, tab_npc, tab_plots = st.tabs(["🎨 Palette", "🏪 Shop", "⚒️ Craft", "🧑‍🌾 NPCs", "📐 Plots & Share"])

        with tab_build:
            st.session_state[bg_state_key] = st.selectbox(
                "Scenic Backdrop", theme["backdrops"],
                index=theme["backdrops"].index(st.session_state[bg_state_key])
            )
            category = st.radio("Category", ["Flora", "Decor", "Wildlife"], horizontal=True)
            st.caption("🟢 **Unlocked / Crafted** • 🔴 **Locked (Buy in Shop)**")

            with st.container(height=210):
                for item_label, stats in theme["items"][category].items():
                    req_lvl = stats[1]
                    is_unlk = item_label in st.session_state[unlocked_state_key]
                    color_tag = "green" if is_unlk else "red"
                    dot = "🟢" if is_unlk else "🔴"
                    prefix = "▶ " if (item_label == selected_item) else ""
                    if st.button(f"{prefix}{dot} :{color_tag}[{item_label} (Lvl {req_lvl})]", key=f"pick_{save_key}_{item_label}", use_container_width=True):
                        st.session_state[selected_state_key] = item_label
                        st.rerun()
                for r in CRAFT_RECIPES:
                    if r["cat"] == category and r["name"] in st.session_state[unlocked_state_key]:
                        prefix = "▶ " if (r["name"] == selected_item) else ""
                        if st.button(f"{prefix}🟢 :green[{r['name']} (Crafted)]", key=f"pick_{save_key}_{r['name']}", use_container_width=True):
                            st.session_state[selected_state_key] = r["name"]
                            st.rerun()

            scale = st.slider("Item Size", 0.6, 1.8, 1.0, 0.1)
            active_size = int(catalog_flat[selected_item]["size"] * scale)

            b1, b2 = st.columns(2)
            if b1.button("➕ Drop Center", use_container_width=True, type="primary"):
                st.session_state.action_cmd = f"drop_{time.time()}"
            if b2.button("✨ Tend (+15 XP)", use_container_width=True):
                st.session_state.action_cmd = f"tend_{time.time()}"

            b3, b4 = st.columns(2)
            if b3.button("↩️ Undo Last", use_container_width=True):
                st.session_state.action_cmd = f"undo_{time.time()}"
            if b4.button("🧹 Clear Plot", use_container_width=True):
                st.session_state.action_cmd = f"clear_{time.time()}"
top_l, top_mid, top_r = st.columns([1.4, 0.8, 1.3])
with top_l:
    st.title("🌿 Mystic Rest")
with top_mid:
    st.write("")
    design_mode = st.toggle("🛠️ Design Mode", value=False, help="Toggle ON to edit backdrops, craft items, visit neighbors, and shop!")
with top_r:
    active_theme_name = st.radio("World Profile (Separate Saves)", list(THEMES.keys()), horizontal=True)

theme = THEMES[active_theme_name]
currency_label = theme["currency"]
save_key = theme["save_key"]
world_stories = STORY_BY_WORLD[active_theme_name]

bg_state_key = f"backdrop_{save_key}"
if bg_state_key not in st.session_state or st.session_state[bg_state_key] not in theme["backdrops"]:
    st.session_state[bg_state_key] = theme["backdrops"][0]

unlocked_state_key = f"unlocked_{save_key}"
if unlocked_state_key not in st.session_state:
    st.session_state[unlocked_state_key] = list(theme["starter_unlocked"])

selected_state_key = f"selected_{save_key}"
if selected_state_key not in st.session_state:
    st.session_state[selected_state_key] = list(theme["items"]["Flora"].keys())[0]
catalog_flat = {}
for cat_name, cat_items in theme["items"].items():
    for item_label, stats in cat_items.items():
        catalog_flat[item_label] = {
            "emoji": item_label.split(" ")[0], "size": stats[0],
            "req_lvl": stats[1], "cost": stats[2], "rate": stats[3],
            "cat": cat_name, "anim": (cat_name == "Wildlife")
        }

for r in CRAFT_RECIPES:
    catalog_flat[r["name"]] = {
        "emoji": r["name"].split(" ")[0], "size": r["size"],
        "req_lvl": 1, "cost": 0, "rate": r["rate"],
        "cat": r["cat"], "anim": (r["cat"] == "Wildlife")
    }

if "action_cmd" not in st.session_state:
    st.session_state.action_cmd = ""

selected_item = st.session_state[selected_state_key]
if selected_item not in catalog_flat:
    selected_item = list(theme["items"]["Flora"].keys())[0]
    st.session_state[selected_state_key] = selected_item

active_size = catalog_flat[selected_item]["size"]

if design_mode:
    left_col, right_col = st.columns([1.3, 2.2])
    with left_col:
        tab_build, tab_shop, tab_craft, tab_npc = st.tabs(["🎨 Palette", "🏪 Shop", "⚒️ Craft & Trade", "🧑‍🌾 Neighbors"])

        with tab_build:
            st.session_state[bg_state_key] = st.selectbox(
                "Scenic Backdrop", theme["backdrops"],
                index=theme["backdrops"].index(st.session_state[bg_state_key])
            )
            category = st.radio("Category", ["Flora", "Decor", "Wildlife"], horizontal=True)
            st.caption("🟢 **Unlocked / Crafted** • 🔴 **Locked (Buy in Shop)**")

            with st.container(height=210):
                for item_label, stats in theme["items"][category].items():
                    req_lvl = stats[1]
                    is_unlk = item_label in st.session_state[unlocked_state_key]
                    color_tag = "green" if is_unlk else "red"
                    dot = "🟢" if is_unlk else "🔴"
                    prefix = "▶ " if (item_label == selected_item) else ""
                    if st.button(f"{prefix}{dot} :{color_tag}[{item_label} (Lvl {req_lvl})]", key=f"pick_{save_key}_{item_label}", use_container_width=True):
                        st.session_state[selected_state_key] = item_label
                        st.rerun()
                for r in CRAFT_RECIPES:
                    if r["cat"] == category and r["name"] in st.session_state[unlocked_state_key]:
                        prefix = "▶ " if (r["name"] == selected_item) else ""
                        if st.button(f"{prefix}🟢 :green[{r['name']} (Crafted)]", key=f"pick_{save_key}_{r['name']}", use_container_width=True):
                            st.session_state[selected_state_key] = r["name"]
                            st.rerun()

            scale = st.slider("Item Size", 0.6, 1.8, 1.0, 0.1)
            active_size = int(catalog_flat[selected_item]["size"] * scale)

            b1, b2 = st.columns(2)
            if b1.button("➕ Drop Center", use_container_width=True, type="primary"):
                st.session_state.action_cmd = f"drop_{time.time()}"
            if b2.button("✨ Tend (+15 XP)", use_container_width=True):
                st.session_state.action_cmd = f"tend_{time.time()}"

            b3, b4 = st.columns(2)
            if b3.button("↩️ Undo Last", use_container_width=True):
                st.session_state.action_cmd = f"undo_{time.time()}"
            if b4.button("🧹 Clear World", use_container_width=True):
                st.session_state.action_cmd = f"clear_{time.time()}"
        with tab_shop:
            st.caption(f"Buy with **Level + {currency_label}**, or **Sell** unlocked blueprints back for **85% refund**!")
            shop_cat = st.selectbox("Shop Category", ["Flora", "Decor", "Wildlife"])
            lvl_filter = st.selectbox("Filter Tier", ["All Levels (1–100)", "Lvl 1–20", "Lvl 21–50", "Lvl 51–80", "Lvl 81–100"])
            with st.container(height=320):
                for item_label, stats in theme["items"][shop_cat].items():
                    req_lvl, cost, rate = stats[1], stats[2], stats[3]
                    if lvl_filter == "Lvl 1–20" and req_lvl > 20: continue
                    if lvl_filter == "Lvl 21–50" and (req_lvl < 21 or req_lvl > 50): continue
                    if lvl_filter == "Lvl 51–80" and (req_lvl < 51 or req_lvl > 80): continue
                    if lvl_filter == "Lvl 81–100" and req_lvl < 81: continue
                    if cost == 0:
                        st.write(f"✅ :green[{item_label} (Lvl {req_lvl})] — *Starter* (+{rate}/min)")
                    else:
                        refund = int(cost * 0.85)
                        c_buy, c_sell = st.columns([2.2, 1.1])
                        if c_buy.button(f"🛒 {item_label} (Lvl {req_lvl} • {cost:,})", key=f"buy_{save_key}_{item_label}", use_container_width=True):
                            if item_label not in st.session_state[unlocked_state_key]:
                                st.session_state[unlocked_state_key].append(item_label)
                            st.session_state.action_cmd = f"buy|{item_label}|{time.time()}"
                        if c_sell.button(f"💰 +{refund:,}", key=f"sell_{save_key}_{item_label}", use_container_width=True):
                            if item_label in st.session_state[unlocked_state_key]:
                                st.session_state[unlocked_state_key].remove(item_label)
                            st.session_state.action_cmd = f"sell|{item_label}|{time.time()}"

        with tab_craft:
            st.markdown("**⚒️ Crafting Bench (Harvested Materials)**")
            for idx, r in enumerate(CRAFT_RECIPES):
                if st.button(f"🔨 Craft {r['name']} (+{r['rate']}/min) — Need {r['c1']}x {r['m1']} + {r['c2']}x {r['m2']}", key=f"craft_{save_key}_{idx}", use_container_width=True):
                    if r["name"] not in st.session_state[unlocked_state_key]:
                        st.session_state[unlocked_state_key].append(r["name"])
                    st.session_state.action_cmd = f"craft|{idx}|{time.time()}"
            st.markdown("**⚖️ Trade Market (Sell Harvested Goods)**")
            for mat_name in ["🌻 Sunlit Pollen", "🌿 Lush Frond", "🧱 Carved Stone", "🦋 Silk Dust", "🌱 Sage Leaf", "🌾 Moonlit Grain", "🔥 Ember Ash", "🦔 Silver Quill"]:
                if st.button(f"📦 Sell 1x {mat_name} (+25 {currency_label} • 2x if Hot Demand!)", key=f"mkt_{save_key}_{mat_name}", use_container_width=True):
                    st.session_state.action_cmd = f"sellmat|{mat_name}|{time.time()}"

        with tab_npc:
            st.markdown("**🧑‍🌾 Neighboring Lands (4 Helps/Day + Requests)**")
            for n in NEIGHBORS:
                with st.expander(f"{n['name']} (Req Lvl {n['lvl']} • {n['land']})", expanded=(n["lvl"] == 1)):
                    st.caption(f"Daily Visit Reward: **+1 ❤️ Heart, +12 XP & +1x {n['gift']}** (Max 4 helps/day)")
                    b_help, b_req = st.columns(2)
                    if b_help.button("🤝 Help Land (4/Day)", key=f"help_{save_key}_{n['id']}", use_container_width=True):
                        st.session_state.action_cmd = f"npchelp|{n['id']}|{time.time()}"
                    if b_req.button(f"🎁 Fill Request ({n['req_qty']}x {n['req_mat']})", key=f"npcreq_{save_key}_{n['id']}", use_container_width=True):
                        st.session_state.action_cmd = f"npcreq|{n['id']}|{time.time()}"
else:
    right_col = st.container()
with right_col:
    backdrop_name = st.session_state[bg_state_key]
    bg_svg = BACKDROP_SVGS[backdrop_name]
    cmd = st.session_state.action_cmd
    catalog_json = json.dumps(catalog_flat)
    story_json = json.dumps(world_stories)
    recipes_json = json.dumps(CRAFT_RECIPES)
    neighbors_json = json.dumps(NEIGHBORS)
    starter_unlocked_json = json.dumps(theme["starter_unlocked"])
    starter_items_json = json.dumps(theme["starter_items"])
    is_design_js = "true" if design_mode else "false"
    hud_hint = f"Active: <b>{selected_item}</b> (Click ground to place • Drag to move)" if design_mode else "<b>Sanctuary View</b> (Click ✨ sparkles to harvest materials • Toggle <b>🛠️ Design Mode</b> to craft/visit)"

    interactive_canvas = f'''
    <style>
        @keyframes flutter {{ 0%, 100% {{ transform: translate(-50%, -85%) translateY(0px) rotate(-4deg); }} 50% {{ transform: translate(-50%, -85%) translateY(-8px) rotate(4deg); }} }}
        @keyframes pulseGlow {{ 0%, 100% {{ transform: translate(-50%, -50%) scale(1); }} 50% {{ transform: translate(-50%, -50%) scale(1.25); }} }}
        .sprite {{ position: absolute; transform: translate(-50%, -85%); cursor: grab; user-select: none; touch-action: none; filter: drop-shadow(0px 6px 4px rgba(0,0,0,0.4)); }}
        .wildlife {{ animation: flutter 2.8s ease-in-out infinite; }}
        .harvest-orb {{ position: absolute; transform: translate(-50%, -50%); background: radial-gradient(circle, #fff9db 0%, #f1c40f 60%, transparent 100%); border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-size: 15px; cursor: pointer; z-index: 9998; box-shadow: 0 0 12px #f1c40f; animation: pulseGlow 1.4s ease-in-out infinite; }}
        .tut-bar {{ display: flex; justify-content: space-between; align-items: center; background: linear-gradient(90deg, #b33939, #cd6133); color: #fff9db; padding: 8px 16px; border-radius: 12px; font-family: sans-serif; font-size: 13px; margin-bottom: 8px; }}
        .hud-bar {{ display: flex; justify-content: space-between; align-items: center; background: #1e272e; color: white; padding: 9px 16px; border-radius: 12px 12px 0 0; font-family: sans-serif; font-size: 14px; }}
        .bag-bar {{ background: #182026; color: #dfe6e9; padding: 6px 16px; font-family: sans-serif; font-size: 12px; border-top: 1px solid #2f3640; }}
        .story-bar {{ display: flex; justify-content: space-between; align-items: center; background: #2c2c54; color: #f7f1e3; padding: 8px 16px; font-family: sans-serif; font-size: 13px; border-top: 1px solid #40407a; }}
        .daily-bar {{ display: flex; gap: 8px; flex-wrap: wrap; background: #2f3640; color: #f5f6fa; padding: 8px 14px; border-radius: 0 0 12px 12px; font-family: sans-serif; font-size: 12px; margin-bottom: 10px; border-top: 1px solid #353b48; }}
        .d-card {{ flex: 1; min-width: 180px; background: #1e272e; padding: 6px 10px; border-radius: 8px; border: 1px solid #485460; display: flex; justify-content: space-between; align-items: center; }}
        .claim-btn {{ background: #f1c40f; color: #1e272e; border: none; border-radius: 6px; padding: 4px 10px; font-weight: bold; cursor: pointer; font-size: 11px; }}
        .tend-btn {{ background: #2ecc71; color: #1e272e; border: none; border-radius: 8px; padding: 4px 12px; font-weight: bold; cursor: pointer; }}
        .xp-pill {{ background: #2ecc71; color: #1e272e; font-weight: bold; padding: 3px 10px; border-radius: 12px; }}
        .cur-pill {{ background: #3498db; color: white; font-weight: bold; padding: 3px 10px; border-radius: 12px; }}
        .harm-pill {{ background: #9b59b6; color: white; font-weight: bold; padding: 3px 8px; border-radius: 10px; font-size: 12px; margin-left: 6px; }}
        .toast {{ position: absolute; bottom: 16px; left: 50%; transform: translateX(-50%); background: rgba(0,0,0,0.9); color: #f1c40f; padding: 8px 18px; border-radius: 20px; font-family: sans-serif; font-size: 13px; font-weight: bold; z-index: 9999; pointer-events: none; transition: opacity 0.4s; opacity: 0; }}
    </style>

    <div id="tut-bar" class="tut-bar" style="display:none;">
        <div id="tut-text">🎓 <b>Caretaker Guide:</b> Loading...</div>
        <button id="tut-claim-btn" class="claim-btn" style="display:none;" onclick="claimTutorial()">🎁 Claim Boost!</button>
    </div>

    <div class="hud-bar">
        <div><span class="xp-pill" id="lvl-display">Level 1</span> <span id="xp-display" style="margin-left:8px;color:#d2dae2;">0 / 100 XP</span> <span class="harm-pill" id="harm-display">Harmony: 1.0x</span></div>
        <div><button class="tend-btn" onclick="quickTend()">✨ Tend</button> <span class="cur-pill" id="cur-display" style="margin-left:8px;">50 {currency_label}</span> <span id="rate-display" style="margin-left:6px;font-size:12px;color:#808e9b;">(+0/min)</span></div>
    </div>
    <div class="bag-bar" id="bag-display">🎒 <b>Harvest Bag:</b> Empty • <b>Hot Market (2x):</b> Loading...</div>
    <div class="story-bar">
        <div id="story-text">📖 <b>Story Quest:</b> Loading...</div>
        <button id="claim-story-btn" class="claim-btn" style="display:none;" onclick="claimStory()">✨ Complete Chapter!</button>
    </div>
    <div class="daily-bar" id="daily-bar"></div>

    <div id="garden" style="position:relative;width:100%;height:440px;border-radius:16px;border:3px solid #2f3640;overflow:hidden;cursor:{'crosshair' if design_mode else 'default'};">
        {bg_svg}
        <div style="position:absolute;top:12px;left:16px;z-index:9999;background:rgba(0,0,0,0.55);color:white;padding:6px 14px;border-radius:20px;font-family:sans-serif;font-size:13px;pointer-events:none;">
            {active_theme_name} • <b>{backdrop_name}</b> • {hud_hint}
        </div>
        <div id="toast" class="toast"></div>
        <div id="sprite-layer" style="position:absolute;inset:0;"></div>
        <div id="orb-layer" style="position:absolute;inset:0;pointer-events:none;"></div>
    </div>
    <script>
        const SAVE_KEY = '{save_key}';
        const CMD_KEY = '{save_key}_last_cmd';
        const catalog = {catalog_json};
        const storyChapters = {story_json};
        const recipes = {recipes_json};
        const neighbors = {neighbors_json};
        const activeLabel = "{selected_item}";
        const activeSize = {active_size};
        const currencyName = "{currency_label}";
        const incomingCmd = "{cmd}";
        const isDesignMode = {is_design_js};
        const todayStr = new Date().toDateString();

        const ALL_MATS = ["🌻 Sunlit Pollen", "🌿 Lush Frond", "🧱 Carved Stone", "🦋 Silk Dust", "🌱 Sage Leaf", "🌾 Moonlit Grain", "🔥 Ember Ash", "🦔 Silver Quill"];
        const hotMat = ALL_MATS[new Date().getDate() % ALL_MATS.length];

        function getMatForItem(lbl, cat) {{
            if (lbl.includes("Sunflower") || lbl.includes("Rose") || lbl.includes("Tulip") || lbl.includes("Daisy")) return "🌻 Sunlit Pollen";
            if (lbl.includes("Wheat") || lbl.includes("Rye") || lbl.includes("Barley")) return "🌾 Moonlit Grain";
            if (lbl.includes("Herb") || lbl.includes("Sage") || lbl.includes("Lavender") || lbl.includes("Mandrake")) return "🌱 Sage Leaf";
            if (lbl.includes("Brazier") || lbl.includes("Torch") || lbl.includes("Flame") || lbl.includes("Dragon") || lbl.includes("Phoenix")) return "🔥 Ember Ash";
            if (lbl.includes("Hedgehog") || lbl.includes("Wolf") || lbl.includes("Fox") || lbl.includes("Cat")) return "🦔 Silver Quill";
            if (cat === "Flora") return "🌿 Lush Frond";
            if (cat === "Decor") return "🧱 Carved Stone";
            return "🦋 Silk Dust";
        }}

        const TUTORIAL_STEPS = [
            {{ title: "Step 1/5 — Nurture Sanctuary", desc: "Click [✨ Tend] on the HUD bar to earn XP & currency.", xp: 45, rew: 30, check: (s, c) => s.totalTends >= 1 }},
            {{ title: "Step 2/5 — 1.5x Harmony", desc: "Toggle [🛠️ Design Mode] ON and place a 🟢 Decor item so Flora + Decor + Wildlife are all active!", xp: 55, rew: 40, check: (s, c) => (c.Flora > 0 && c.Decor > 0 && c.Wildlife > 0) }},
            {{ title: "Step 3/5 — Harvest Specific Materials", desc: "Click a glowing [✨] sparkle on your sanctuary to harvest its signature material!", xp: 55, rew: 40, check: (s, c) => s.totalHarvests >= 1 }},
            {{ title: "Step 4/5 — Help a Neighbor", desc: "Open [🧑‍🌾 Neighbors] in Design Mode and help Pip's land!", xp: 75, rew: 55, check: (s, c) => s.totalNpcHelps >= 1 }},
            {{ title: "Step 5/5 — Complete Chapter I", desc: "Complete Story Chapter I in the purple banner to graduate!", xp: 100, rew: 80, check: (s, c) => s.storyIdx >= 1 }}
        ];

        const defaultState = {{ xp: 0, currency: 50, totalTends: 0, totalHarvests: 0, totalNpcHelps: 0, tutStep: 0, storyIdx: 0, bag: {{}}, npcHearts: {{}}, npcHelpsToday: {{}}, dailyDate: todayStr, dailyTends: 0, dailyHarvests: 0, dailyPlaced: 0, dailyClaimed: [], unlocked: {starter_unlocked_json}, items: {starter_items_json} }};
        let raw = localStorage.getItem(SAVE_KEY);
        let state = raw ? JSON.parse(raw) : defaultState;
        if (!state.bag) state.bag = {{}};
        if (!state.npcHearts) state.npcHearts = {{}};
        if (!state.npcHelpsToday) state.npcHelpsToday = {{}};
        if (state.totalNpcHelps === undefined) state.totalNpcHelps = 0;
        if (state.dailyDate !== todayStr) {{ state.dailyDate = todayStr; state.dailyTends = 0; state.dailyHarvests = 0; state.dailyPlaced = 0; state.dailyClaimed = []; state.npcHelpsToday = {{}}; }}
        function getLevel(xp) {{ return Math.min(100, Math.floor(xp / 100) + 1); }}
        function getCounts() {{
            let c = {{ Flora: 0, Decor: 0, Wildlife: 0 }};
            state.items.forEach(it => {{ if (catalog[it.label]) c[catalog[it.label].cat]++; }});
            return c;
        }}
        function getHarmony() {{ const c = getCounts(); return (c.Flora > 0 && c.Decor > 0 && c.Wildlife > 0) ? 1.5 : 1.0; }}
        function getPassiveRate() {{
            const base = state.items.reduce((acc, it) => acc + (catalog[it.label] ? catalog[it.label].rate : 2), 0);
            return Math.round(base * getHarmony());
        }}
        function showToast(msg) {{ const t = document.getElementById('toast'); t.innerText = msg; t.style.opacity = '1'; setTimeout(() => {{ t.style.opacity = '0'; }}, 2900); }}

        window.claimTutorial = function() {{
            if (state.tutStep >= TUTORIAL_STEPS.length) return;
            const step = TUTORIAL_STEPS.at(state.tutStep);
            state.xp += step.xp; state.currency += step.rew; state.tutStep += 1;
            showToast("🎓 Tutorial Boost! +" + step.xp + " XP & +" + step.rew + " " + currencyName);
            saveState();
        }};

        function getDailies(lvl) {{
            return [
                {{ id: "t1", tier: "Tier I Daily (Lvl 1+)", desc: "Tend 2x (" + Math.min(2, state.dailyTends) + "/2)", done: state.dailyTends >= 2, req: 1, xp: 40, rew: 35 }},
                {{ id: "t2", tier: "Tier II Daily (Lvl 10+)", desc: "Harvest 3 ✨ (" + Math.min(3, state.dailyHarvests) + "/3)", done: state.dailyHarvests >= 3 && lvl >= 10, req: 10, xp: 110, rew: 95 }},
                {{ id: "t3", tier: "Tier III Daily (Lvl 25+)", desc: "Place 4 items (" + Math.min(4, state.dailyPlaced) + "/4)", done: state.dailyPlaced >= 4 && lvl >= 25, req: 25, xp: 250, rew: 220 }}
            ];
        }}

        window.claimDaily = function(id, xp, rew) {{
            if (state.dailyClaimed.includes(id)) return;
            state.dailyClaimed.push(id); state.xp += xp; state.currency += rew;
            showToast("📅 Daily Complete! +" + xp + " XP & +" + rew + " " + currencyName);
            saveState();
        }};

        window.claimStory = function() {{
            if (state.storyIdx >= storyChapters.length) return;
            const ch = storyChapters.at(state.storyIdx);
            state.xp += ch.xp; state.currency += ch.rew; state.storyIdx += 1;
            showToast("📖 " + ch.title + " Complete! +" + ch.xp + " XP & +" + ch.rew + " " + currencyName);
            saveState();
        }};

        function updateHUD() {{
            const lvl = getLevel(state.xp);
            const c = getCounts();
            document.getElementById('lvl-display').innerText = 'Level ' + lvl + (lvl === 100 ? ' (MAX)' : '');
            document.getElementById('xp-display').innerText = state.xp + ' / ' + (lvl * 100) + ' XP';
            document.getElementById('harm-display').innerText = 'Harmony: ' + getHarmony().toFixed(1) + 'x';
            document.getElementById('cur-display').innerText = Math.floor(state.currency).toLocaleString() + ' ' + currencyName;
            document.getElementById('rate-display').innerText = '(+' + getPassiveRate() + '/min)';

            const bagEntries = Object.entries(state.bag).filter(([k, v]) => v > 0).map(([k, v]) => `${{k}}: <b>${{v}}</b>`);
            document.getElementById('bag-display').innerHTML = `🎒 <b>Harvest Bag:</b> ${{bagEntries.length ? bagEntries.join(' • ') : 'Click ✨ sparkles to gather materials!'}} &nbsp;|&nbsp; 📈 <b>2x Market Demand:</b> ${{hotMat}}`;

            const tutBar = document.getElementById('tut-bar');
            if (state.tutStep < TUTORIAL_STEPS.length) {{
                const step = TUTORIAL_STEPS.at(state.tutStep);
                const done = step.check(state, c);
                tutBar.style.display = 'flex';
                document.getElementById('tut-text').innerHTML = `🎓 <b>${{step.title}}:</b> ${{step.desc}} <i>(+${{step.xp}} XP & +${{step.rew}})</i>`;
                document.getElementById('tut-claim-btn').style.display = done ? 'inline-block' : 'none';
            }} else tutBar.style.display = 'none';

            const sText = document.getElementById('story-text');
            const sBtn = document.getElementById('claim-story-btn');
            if (state.storyIdx >= storyChapters.length) {{
                sText.innerHTML = "👑 <b>All Story Chapters Complete!</b> Your sanctuary shines in the Golden Age of Mystic Rest.";
                sBtn.style.display = 'none';
            }} else {{
                const ch = storyChapters.at(state.storyIdx);
                const hasReqItem = state.items.some(it => it.label === ch.req_item);
                const ready = (lvl >= ch.lvl && hasReqItem && c.Flora >= ch.flora && c.Decor >= ch.decor && c.Wildlife >= ch.wild && state.totalTends >= ch.tends);
                const itemTag = hasReqItem ? `✅ ${{ch.req_item}}` : `❌ ${{ch.req_item}}`;
                sText.innerHTML = `📖 <b>${{ch.title}}</b> (Lvl ${{ch.lvl}}): ${{itemTag}} • Flora ${{c.Flora}}/${{ch.flora}} • Decor ${{c.Decor}}/${{ch.decor}} • Wild ${{c.Wildlife}}/${{ch.wild}} • Tends ${{state.totalTends}}/${{ch.tends}} → <i>+${{ch.xp}} XP & +${{ch.rew}}</i>`;
                sBtn.style.display = ready ? 'inline-block' : 'none';
            }}

            const dBar = document.getElementById('daily-bar');
            dBar.innerHTML = '';
            getDailies(lvl).forEach(d => {{
                const claimed = state.dailyClaimed.includes(d.id);
                let statusHtml = claimed ? '<span style="color:#2ecc71;font-weight:bold;">✅ Done</span>' : (lvl < d.req ? '<span style="color:#808e9b;">🔒 Lvl ' + d.req + '</span>' : (d.done ? `<button class="claim-btn" onclick="claimDaily('${{d.id}}',${{d.xp}},${{d.rew}})">+${{d.xp}}XP / +${{d.rew}}</button>` : `<span>${{d.desc}}</span>`));
                dBar.innerHTML += `<div class="d-card"><div><b>${{d.tier}}</b><br><span style="color:#d2dae2;">${{d.desc}}</span></div><div>${{statusHtml}}</div></div>`;
            }});
        }}
        window.quickTend = function() {{
            const b = Math.max(6, Math.floor(getPassiveRate() / 2));
            state.xp += 15; state.currency += b; state.dailyTends += 1; state.totalTends += 1;
            showToast('✨ Tended! +15 XP & +' + b + ' ' + currencyName);
            saveState();
        }};

        function saveState() {{ localStorage.setItem(SAVE_KEY, JSON.stringify(state)); updateHUD(); }}

        function tryPlaceItem(x, y) {{
            if (!isDesignMode) return;
            const info = catalog[activeLabel];
            if (!state.unlocked.includes(activeLabel)) {{ showToast('🔒 Locked! Buy or Craft ' + activeLabel + ' first!'); return; }}
            state.items.push({{ label: activeLabel, emoji: info.emoji, size: activeSize, x: x, y: y, anim: info.anim }});
            state.xp += 10; state.currency += 2; state.dailyPlaced += 1;
            saveState(); render();
        }}

        if (incomingCmd && localStorage.getItem(CMD_KEY) !== incomingCmd) {{
            localStorage.setItem(CMD_KEY, incomingCmd);
            const parts = incomingCmd.split('|');
            const lvl = getLevel(state.xp);
            if (incomingCmd.startsWith('drop_')) tryPlaceItem(50, 68);
            else if (incomingCmd.startsWith('tend_')) window.quickTend();
            else if (incomingCmd.startsWith('undo_')) {{ state.items.pop(); saveState(); }}
            else if (incomingCmd.startsWith('clear_')) {{ state.items = []; saveState(); }}
            else if (incomingCmd.startsWith('buy|')) {{
                const buyLabel = parts.at(1);
                const info = catalog[buyLabel];
                if (state.unlocked.includes(buyLabel)) showToast('✅ Already owned ' + buyLabel + '!');
                else if (lvl < info.req_lvl) showToast('⭐ Requires Level ' + info.req_lvl + '!');
                else if (state.currency < info.cost) showToast('💧 Need ' + info.cost.toLocaleString() + ' ' + currencyName + '!');
                else {{ state.currency -= info.cost; state.unlocked.push(buyLabel); state.xp += 30; showToast('🛒 Bought ' + buyLabel + '! Now 🟢 Unlocked (+30 XP)'); saveState(); }}
            }}
            else if (incomingCmd.startsWith('sell|')) {{
                const sellLabel = parts.at(1);
                const info = catalog[sellLabel];
                if (!state.unlocked.includes(sellLabel) || info.cost === 0) showToast('❌ No sellable blueprint for ' + sellLabel);
                else {{
                    const refund = Math.floor(info.cost * 0.85);
                    state.unlocked = state.unlocked.filter(u => u !== sellLabel);
                    state.items = state.items.filter(it => it.label !== sellLabel);
                    state.currency += refund;
                    showToast('💰 Sold ' + sellLabel + ' for +' + refund.toLocaleString() + ' ' + currencyName + '!');
                    saveState();
                }}
            }}
            else if (incomingCmd.startsWith('craft|')) {{
                const r = recipes.at(parseInt(parts.at(1)));
                const have1 = state.bag[r.m1] || 0;
                const have2 = state.bag[r.m2] || 0;
                if (have1 < r.c1 || have2 < r.c2) showToast(`⚒️ Need ${{r.c1}}x ${{r.m1}} & ${{r.c2}}x ${{r.m2}}!`);
                else {{
                    state.bag[r.m1] -= r.c1; state.bag[r.m2] -= r.c2;
                    if (!state.unlocked.includes(r.name)) state.unlocked.push(r.name);
                    state.xp += 50;
                    showToast(`🔨 Crafted ${{r.name}}! Now 🟢 Unlocked in Palette (+50 XP)`);
                    saveState();
                }}
            }}
            else if (incomingCmd.startsWith('sellmat|')) {{
                const m = parts.at(1);
                if ((state.bag[m] || 0) < 1) showToast(`❌ No ${{m}} in your Harvest Bag!`);
                else {{
                    state.bag[m] -= 1;
                    const pay = (m === hotMat) ? 50 : 25;
                    state.currency += pay;
                    showToast(`⚖️ Sold 1x ${{m}} for +${{pay}} ${{currencyName}}${{m === hotMat ? ' (2x HOT DEMAND!)' : ''}}`);
                    saveState();
                }}
            }}
            else if (incomingCmd.startsWith('npchelp|')) {{
                const n = neighbors.find(x => x.id === parts.at(1));
                const used = state.npcHelpsToday[n.id] || 0;
                if (lvl < n.lvl) showToast(`🔒 Requires Level ${{n.lvl}} to visit ${{n.name}}!`);
                else if (used >= 4) showToast(`⏳ Already helped ${{n.name}} 4/4 times today!`);
                else {{
                    state.npcHelpsToday[n.id] = used + 1;
                    state.npcHearts[n.id] = (state.npcHearts[n.id] || 0) + 1;
                    state.bag[n.gift] = (state.bag[n.gift] || 0) + 1;
                    state.xp += 15; state.totalNpcHelps += 1;
                    showToast(`🤝 Helped ${{n.name}} (${{used + 1}}/4)! +1 ❤️ (${{state.npcHearts[n.id]}}) & +1x ${{n.gift}}`);
                    saveState();
                }}
            }}
            else if (incomingCmd.startsWith('npcreq|')) {{
                const n = neighbors.find(x => x.id === parts.at(1));
                if (lvl < n.lvl) showToast(`🔒 Requires Level ${{n.lvl}} for ${{n.name}}!`);
                else if ((state.bag[n.req_mat] || 0) < n.req_qty) showToast(`❌ Need ${{n.req_qty}}x ${{n.req_mat}} for ${{n.name}}!`);
                else {{
                    state.bag[n.req_mat] -= n.req_qty;
                    state.npcHearts[n.id] = (state.npcHearts[n.id] || 0) + 2;
                    state.xp += n.xp; state.currency += n.rew;
                    showToast(`🎁 Filled ${{n.name}}'s Request! +${{n.xp}} XP, +${{n.rew}} ${{currencyName}} & +2 ❤️!`);
                    saveState();
                }}
            }}
        }}
        const orbLayer = document.getElementById('orb-layer');
        setInterval(() => {{
            const r = getPassiveRate();
            if (r > 0) {{ state.currency += r / 10; saveState(); }}
            if (state.items.length > 0 && orbLayer.children.length < 4) {{
                const pick = state.items[Math.floor(Math.random() * state.items.length)];
                const cat = catalog[pick.label] ? catalog[pick.label].cat : "Flora";
                const matDrop = getMatForItem(pick.label, cat);
                const orb = document.createElement('div');
                orb.className = 'harvest-orb'; orb.innerText = '✨';
                orb.style.left = pick.x + '%'; orb.style.top = Math.max(15, pick.y - 6) + '%'; orb.style.pointerEvents = 'auto';
                orb.title = `Click to harvest ${{matDrop}}!`;
                orb.addEventListener('pointerdown', (e) => {{
                    e.stopPropagation();
                    const bonus = Math.max(4, Math.round(4 * getHarmony()));
                    state.xp += 8; state.currency += bonus; state.dailyHarvests += 1; state.totalHarvests += 1;
                    state.bag[matDrop] = (state.bag[matDrop] || 0) + 1;
                    showToast(`✨ Harvested 1x ${{matDrop}} (+8 XP & +${{bonus}} ${{currencyName}})`);
                    orb.remove(); saveState();
                }});
                orbLayer.appendChild(orb);
            }}
        }}, 6000);

        const garden = document.getElementById('garden');
        const layer = document.getElementById('sprite-layer');
        let draggingIdx = null;

        function render() {{
            layer.innerHTML = '';
            state.items.forEach((it, idx) => {{
                const el = document.createElement('div');
                el.className = 'sprite' + (it.anim ? ' wildlife' : '');
                el.innerText = it.emoji;
                el.style.left = it.x + '%'; el.style.top = it.y + '%'; el.style.fontSize = it.size + 'px'; el.style.zIndex = Math.round(it.y * 10);
                el.addEventListener('pointerdown', (e) => {{ e.stopPropagation(); draggingIdx = idx; el.setPointerCapture(e.pointerId); }});
                el.addEventListener('pointermove', (e) => {{
                    if (draggingIdx !== idx) return;
                    const rect = garden.getBoundingClientRect();
                    it.x = Math.max(3, Math.min(97, Math.round(((e.clientX - rect.left) / rect.width) * 1000) / 10));
                    it.y = Math.max(15, Math.min(96, Math.round(((e.clientY - rect.top) / rect.height) * 1000) / 10));
                    el.style.left = it.x + '%'; el.style.top = it.y + '%'; el.style.zIndex = Math.round(it.y * 10);
                }});
                el.addEventListener('pointerup', () => {{ if (draggingIdx === idx) {{ draggingIdx = null; saveState(); render(); }} }});
                if (isDesignMode) {{ el.addEventListener('dblclick', (e) => {{ e.stopPropagation(); state.items.splice(idx, 1); saveState(); render(); }}); }}
                layer.appendChild(el);
            }});
        }}

        garden.addEventListener('pointerdown', (e) => {{
            if (!isDesignMode || draggingIdx !== null) return;
            const rect = garden.getBoundingClientRect();
            const nx = Math.max(3, Math.min(97, Math.round(((e.clientX - rect.left) / rect.width) * 1000) / 10));
            const ny = Math.max(25, Math.min(95, Math.round(((e.clientY - rect.top) / rect.height) * 1000) / 10));
            tryPlaceItem(nx, ny);
        }});

        updateHUD(); render();
    </script>
    '''
    components.html(interactive_canvas, height=665)

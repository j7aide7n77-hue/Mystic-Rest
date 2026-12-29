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
    {"name": "🌟 Sun-Glass Prism", "type": "item", "cat": "Decor", "size": 46, "rate": 18, "m1": "🌻 Sunlit Pollen", "c1": 2, "m2": "🧱 Carved Stone", "c2": 2},
    {"name": "🔮 Runic Cairn-Stone", "type": "item", "cat": "Decor", "size": 48, "rate": 18, "m1": "🌱 Sage Leaf", "c1": 2, "m2": "🧱 Carved Stone", "c2": 2},
    {"name": "🌿 Verdant Trellis", "type": "item", "cat": "Flora", "size": 52, "rate": 24, "m1": "🌿 Lush Frond", "c1": 3, "m2": "🦋 Silk Dust", "c2": 2},
    {"name": "🧪 Harmony Elixir (2x Rate)", "type": "elixir", "cat": "Elixir", "size": 32, "rate": 0, "m1": "🌻 Sunlit Pollen", "c1": 2, "m2": "🌱 Sage Leaf", "c2": 2},
    {"name": "🔮 Arcane Ley-Stone", "type": "item", "cat": "Decor", "size": 56, "rate": 35, "m1": "🌱 Sage Leaf", "c1": 3, "m2": "🔥 Ember Ash", "c2": 3},
    {"name": "🧚 Meadow Sprite", "type": "item", "cat": "Wildlife", "size": 34, "rate": 44, "m1": "🌻 Sunlit Pollen", "c1": 4, "m2": "🦋 Silk Dust", "c2": 3},
    {"name": "⚗️ Starlight Draught (+250 XP)", "type": "elixir", "cat": "Elixir", "size": 32, "rate": 0, "m1": "🌾 Moonlit Grain", "c1": 3, "m2": "🦔 Silver Quill", "c2": 2},
    {"name": "⛲ Whispering Wellspring", "type": "item", "cat": "Decor", "size": 66, "rate": 62, "m1": "🧱 Carved Stone", "c1": 5, "m2": "🌾 Moonlit Grain", "c2": 4},
    {"name": "🌸✨ Spirit Cherry Shrine", "type": "item", "cat": "Flora", "size": 76, "rate": 78, "m1": "🌿 Lush Frond", "c1": 5, "m2": "🌱 Sage Leaf", "c2": 4},
    {"name": "🐉✨ Astral Familiar", "type": "item", "cat": "Wildlife", "size": 52, "rate": 95, "m1": "🔥 Ember Ash", "c1": 5, "m2": "🦔 Silver Quill", "c2": 5}
]

ALL_MATERIALS = [
    "🌻 Sunlit Pollen", "🌿 Lush Frond", "🧱 Carved Stone", "🦋 Silk Dust",
    "🌱 Sage Leaf", "🌾 Moonlit Grain", "🔥 Ember Ash", "🦔 Silver Quill"
]
NEIGHBORS = [
    {"id": "pip", "name": "🧑‍🌾 Pip the Seed-Gatherer", "lvl": 1, "land": "Sunlit Seedbed", "gift": "🌻 Sunlit Pollen", "req_mat": "🌿 Lush Frond", "req_qty": 2, "xp": 95, "rew": 65, "unlock_reward": "🌼 Daisy Cluster"},
    {"id": "rowan", "name": "👷 Rowan the Stonewright", "lvl": 8, "land": "Quarry Terrace", "gift": "🧱 Carved Stone", "req_mat": "🌻 Sunlit Pollen", "req_qty": 3, "xp": 210, "rew": 140, "unlock_reward": "🪨 Zen Rock Stack"},
    {"id": "lyra", "name": "🧙‍♀️ Lyra the Apothecary", "lvl": 18, "land": "Misty Herb Hollow", "gift": "🌱 Sage Leaf", "req_mat": "🔥 Ember Ash", "req_qty": 3, "xp": 450, "rew": 300, "unlock_reward": "🧪 Alchemy Table"},
    {"id": "bram", "name": "👨‍🌾 Bram the Miller", "lvl": 30, "land": "Golden Windmill Ridge", "gift": "🌾 Moonlit Grain", "req_mat": "🧱 Carved Stone", "req_qty": 4, "xp": 820, "rew": 520, "unlock_reward": "🌾 Golden Rye"},
    {"id": "eldrin", "name": "🧝 Eldrin the Beast-Tamer", "lvl": 45, "land": "Starlight Menagerie", "gift": "🦋 Silk Dust", "req_mat": "🦔 Silver Quill", "req_qty": 4, "xp": 1400, "rew": 850, "unlock_reward": "🦊 Woodland Fox"},
    {"id": "seraphina", "name": "👸 Seraphina the Astral Sage", "lvl": 65, "land": "Celestial Spire", "gift": "🔥 Ember Ash", "req_mat": "🌱 Sage Leaf", "req_qty": 5, "xp": 2400, "rew": 1450, "unlock_reward": "🪷 Starlight Lily"}
]

PET_ROLES = [
    {"id": "collector", "name": "✨ Sparkle Gatherer", "req_bond_lvl": 1, "desc": "Automatically collects 1 ripe sparkle orb every 12 seconds!"},
    {"id": "tender", "name": "🌿 Auto-Tender", "req_bond_lvl": 4, "desc": "Automatically tends your sanctuary every 25 seconds (+Gardening & Pet XP)!"},
    {"id": "forager", "name": "🎒 Material Forager", "req_bond_lvl": 8, "desc": "Finds +1 random crafting material every 35 seconds!"}
]
STORY_BY_WORLD = {
    "🌿 Enchanted Garden": [
        {"lvl": 1, "title": "Ch. I: Awaken the Spring", "req_item": "🌻 Sunflower", "flora": 2, "decor": 1, "wild": 1, "tends": 1, "xp": 140, "rew": 90},
        {"lvl": 5, "title": "Ch. II: Whispers in the Canopy", "req_item": "🌷 Tulip Patch", "flora": 4, "decor": 2, "wild": 2, "tends": 3, "xp": 340, "rew": 210},
        {"lvl": 15, "title": "Ch. III: The Songbird's Bath", "req_item": "🍄 Fairy Ring", "flora": 5, "decor": 4, "wild": 3, "tends": 6, "xp": 750, "rew": 450},
        {"lvl": 30, "title": "Ch. IV: Lanternglow Blossom", "req_item": "🏮 Stone Lantern", "flora": 7, "decor": 6, "wild": 5, "tends": 10, "xp": 1500, "rew": 900},
        {"lvl": 50, "title": "Ch. V: Willow & Fountain", "req_item": "🌳 Weeping Willow", "flora": 9, "decor": 8, "wild": 7, "tends": 15, "xp": 2800, "rew": 1600},
        {"lvl": 75, "title": "Ch. VI: Sovereign of the Glade", "req_item": "🏛️ Sun Gazebo", "flora": 12, "decor": 10, "wild": 9, "tends": 22, "xp": 5200, "rew": 2900},
        {"lvl": 100, "title": "Ch. VII: Golden Age of Mystic Rest", "req_item": "🌳✨ Golden World Tree", "flora": 15, "decor": 12, "wild": 12, "tends": 30, "xp": 9500, "rew": 5500}
    ],
    "🏰 Medieval Courtyard": [
        {"lvl": 1, "title": "Ch. I: Rekindle the Hearth", "req_item": "🌱 Herb Spiral", "flora": 2, "decor": 1, "wild": 1, "tends": 1, "xp": 140, "rew": 90},
        {"lvl": 5, "title": "Ch. II: Lavender & Torchlight", "req_item": "🪻 Wild Lavender", "flora": 4, "decor": 2, "wild": 2, "tends": 3, "xp": 340, "rew": 210},
        {"lvl": 15, "title": "Ch. III: Forge & Banner", "req_item": "🛡️ Knight Banner", "flora": 5, "decor": 4, "wild": 3, "tends": 6, "xp": 750, "rew": 450},
        {"lvl": 30, "title": "Ch. IV: The Mossy Sentinel", "req_item": "🗿 Mossy Statue", "flora": 7, "decor": 6, "wild": 5, "tends": 10, "xp": 1500, "rew": 900},
        {"lvl": 50, "title": "Ch. V: Ancient Oak & Well", "req_item": "⛲ Stone Well", "flora": 9, "decor": 8, "wild": 7, "tends": 15, "xp": 2800, "rew": 1600},
        {"lvl": 75, "title": "Ch. VI: Unicorn's Obelisk", "req_item": "🔮 Runic Obelisk", "flora": 12, "decor": 10, "wild": 9, "tends": 22, "xp": 5200, "rew": 2900},
        {"lvl": 100, "title": "Ch. VII: Sovereign of the Citadel", "req_item": "👑 Arcane Citadel", "flora": 15, "decor": 12, "wild": 12, "tends": 30, "xp": 9500, "rew": 5500}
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
top_l, top_mid, top_r = st.columns([1.3, 0.9, 1.3])
with top_l:
    st.title("🌿 Mystic Rest")
with top_mid:
    st.write("")
    design_mode = st.toggle("🛠️ Design Mode", value=False, help="Toggle ON to place items, train skills, craft, visit neighbors, and claim Quests!")
with top_r:
    active_theme_name = st.radio("World Profile (Separate Saves)", list(THEMES.keys()), horizontal=True)

theme = THEMES[active_theme_name]
currency_label = theme["currency"]
save_key = theme["save_key"]
world_stories = STORY_BY_WORLD[active_theme_name]
ctrl1, ctrl2, ctrl3 = st.columns([1, 1, 1.2])
with ctrl1:
    plot_slot = st.selectbox("🏡 Sanctuary Plot Slot", ["Plot 1: Main Sanctuary", "Plot 2: Lakeside Retreat", "Plot 3: Secret Grove"])
with ctrl2:
    weather_mode = st.selectbox("🌦️ Ambient Weather", ["☀️ Sunlit Clear (+20% Currency)", "🌧️ Gentle Rain (+25% Faster Sparkles)", "🌙 Starlight Glow (+2x Wildlife)"])
with ctrl3:
    bg_state_key = f"backdrop_{save_key}_{plot_slot}"
    if bg_state_key not in st.session_state or st.session_state[bg_state_key] not in theme["backdrops"]:
        st.session_state[bg_state_key] = theme["backdrops"][0]
    st.session_state[bg_state_key] = st.selectbox(
        "🖼️ Scenic Backdrop", theme["backdrops"],
        index=theme["backdrops"].index(st.session_state[bg_state_key])
    )

plot_save_key = f"{save_key}_{plot_slot.split(':')[0].replace(' ', '_')}"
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
            "cat": cat_name, "anim": (cat_name == "Wildlife"), "crafted": False
        }

for r in CRAFT_RECIPES:
    if r["type"] == "item":
        catalog_flat[r["name"]] = {
            "emoji": r["name"].split(" ")[0], "size": r["size"],
            "req_lvl": 1, "cost": 0, "rate": r["rate"],
            "cat": r["cat"], "anim": (r["cat"] == "Wildlife"), "crafted": True
        }

if "action_cmd" not in st.session_state:
    st.session_state.action_cmd = ""

selected_item = st.session_state[selected_state_key]
if selected_item not in catalog_flat:
    selected_item = list(theme["items"]["Flora"].keys())[0]
    st.session_state[selected_state_key] = selected_item

active_size = catalog_flat[selected_item]["size"]
if design_mode:
    left_col, right_col = st.columns([1.45, 2.05])
    with left_col:
        tab_build, tab_shop, tab_craft, tab_npc, tab_skills, tab_quests, tab_guide = st.tabs([
            "🎨 Palette", "🏪 Shop", "⚒️ Craft", "🧑‍🌾 Neighbors", "⚔️ Skills & Pets", "📜 Quests", "📖 Guide"
        ])

        with tab_build:
            category = st.radio("Category", ["Flora", "Decor", "Wildlife"], horizontal=True)
            st.caption("🟢 **Unlocked / Crafted** • 🔴 **Locked (Buy in Shop or Craft)**")

            with st.container(height=230):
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
                    if r["type"] == "item" and r["cat"] == category and r["name"] in st.session_state[unlocked_state_key]:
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
        with tab_shop:
            st.caption(f"Buy blueprints with **Caretaker Level + {currency_label}** (+Construction XP), or **Sell** back for **85% refund**!")
            shop_cat = st.selectbox("Shop Category", ["Flora", "Decor", "Wildlife"])
            lvl_filter = st.selectbox("Filter Tier", ["All Levels (1–100)", "Lvl 1–20", "Lvl 21–50", "Lvl 51–80", "Lvl 81–100"])
            with st.container(height=310):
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
            st.markdown("**⚒️ Crafting Bench & Alchemy Elixirs**")
            st.caption("Crafted items unlock in **🎨 Palette** (+Construction XP)! Elixirs activate immediately.")
            with st.container(height=205):
                for idx, r in enumerate(CRAFT_RECIPES):
                    label_tag = f"+{r['rate']}/min • {r['cat']}" if r["type"] == "item" else "Instant Boost"
                    if st.button(f"🔨 {r['name']} ({label_tag}) — {r['c1']}x {r['m1']} + {r['c2']}x {r['m2']}", key=f"craft_{save_key}_{idx}", use_container_width=True):
                        if r["type"] == "item" and r["name"] not in st.session_state[unlocked_state_key]:
                            st.session_state[unlocked_state_key].append(r["name"])
                        st.session_state.action_cmd = f"craft|{idx}|{time.time()}"
            st.markdown("**⚖️ Trade Market (Sell Harvested Goods — +Trading XP)**")
            for mat_name in ALL_MATERIALS:
                if st.button(f"📦 Sell 1x {mat_name} (+25 {currency_label} • 2x if Hot Demand!)", key=f"mkt_{save_key}_{mat_name}", use_container_width=True):
                    st.session_state.action_cmd = f"sellmat|{mat_name}|{time.time()}"
        with tab_npc:
            st.markdown("**🧑‍🌾 Neighboring Lands (4 Helps/Day + Commissions)**")
            st.caption("Help neighbors up to **4 times/day** for **❤️ Hearts**, **🤝 Fellowship XP**, and specialty materials. Reach **5 ❤️** to unlock their exclusive blueprint!")
            for n in NEIGHBORS:
                with st.expander(f"{n['name']} (Req Lvl {n['lvl']} • {n['land']})", expanded=(n["lvl"] == 1)):
                    st.write(f"• **Daily Help Gift:** +1 ❤️, +20 Fellowship XP & +1x **{n['gift']}**")
                    st.write(f"• **5 ❤️ Friendship Reward:** Unlocks **{n['unlock_reward']}** in Palette!")
                    st.write(f"• **Commission Request:** Deliver **{n['req_qty']}x {n['req_mat']}** → **+{n['xp']} XP, +{n['rew']} {currency_label} & +2 ❤️**")
                    b_help, b_req = st.columns(2)
                    if b_help.button("🤝 Help Land (4/Day)", key=f"help_{save_key}_{n['id']}", use_container_width=True):
                        st.session_state.action_cmd = f"npchelp|{n['id']}|{time.time()}"
                    if b_req.button(f"🎁 Fill Request ({n['req_qty']}x)", key=f"npcreq_{save_key}_{n['id']}", use_container_width=True):
                        st.session_state.action_cmd = f"npcreq|{n['id']}|{time.time()}"
        with tab_skills:
            st.markdown("### ⚔️ Sanctuary Skills & Upgrades")
            st.caption("Every skill follows an **incremental RPG XP curve** (50% faster pacing). Leveling **🌿 Gardening** every 10 levels permanently increases **✨ Harvest Output** (`2x`, `3x`, `4x` drops)!")
            st.markdown("**⚡ Upgrade Global Harvest Speed (Max Lv. 10)**")
            st.write("Reduces sparkle cooldowns on **all** placed items by **8% per upgrade level**!")
            if st.button(f"⚡ Upgrade Harvest Speed (+8% Faster Sparkles)", key=f"upg_spd_{save_key}", use_container_width=True, type="primary"):
                st.session_state.action_cmd = f"upg_speed|{time.time()}"

            st.markdown("**🐾 Pet Caretaker Automation Roles**")
            st.caption("Pet your placed Wildlife in **Sanctuary View** to raise **🐾 Pet Bonding** & unlock automated caretakers:")
            for role in PET_ROLES:
                with st.expander(f"{role['name']} (Req Pet Bonding Lvl {role['req_bond_lvl']})", expanded=True):
                    st.write(role["desc"])
                    if st.button(f"✅ Toggle {role['name']}", key=f"role_{save_key}_{role['id']}", use_container_width=True):
                        st.session_state.action_cmd = f"toggle_role|{role['id']}|{time.time()}"
        with tab_quests:
            st.markdown("### 📜 Quests, Requests & Rewards Hub")
            q_sub = st.radio("Quest Log View", ["🎁 Claim All Ready", "📖 Story", "📅 Daily", "🗓️ Weekly", "🌙 Monthly"], horizontal=True)

            daily_quests = [
                {"id": "d1", "lvl": 1, "title": "Daily I: Morning Sanctuary Care", "task": "Tend your sanctuary 2 times today", "xp": 55, "rew": 45},
                {"id": "d2", "lvl": 5, "title": "Daily II: Sparkle Gatherer", "task": "Harvest 3 magic sparkles today", "xp": 115, "rew": 95},
                {"id": "d3", "lvl": 15, "title": "Daily III: Sanctuary Architect", "task": "Place 4 items across your plots today", "xp": 240, "rew": 200}
            ]
            weekly_quests = [
                {"id": "w1", "lvl": 1, "title": "Weekly I: Harvest Festival", "task": "Gather 15 magic sparkles total", "xp": 520, "rew": 450},
                {"id": "w2", "lvl": 10, "title": "Weekly II: Devoted Caretaker", "task": "Tend your sanctuary 12 times total", "xp": 420, "rew": 350}
            ]
            monthly_quests = [
                {"id": "m1", "lvl": 1, "title": "Monthly I: Grand Sanctuary Patron", "task": "Tend your sanctuary 50 times total", "xp": 1800, "rew": 1500},
                {"id": "m2", "lvl": 15, "title": "Monthly II: Master Material Collector", "task": "Harvest 60 magic sparkles total", "xp": 2400, "rew": 2000}
            ]

            if q_sub == "🎁 Claim All Ready":
                st.info("Click any **Claim** button below once you meet the quest requirements!")
                c_r1, c_r2 = st.columns(2)
                if c_r1.button("📖 Claim Story Chapter", key=f"q_story_{save_key}", use_container_width=True, type="primary"):
                    st.session_state.action_cmd = f"claim_story|{time.time()}"
                if c_r2.button("📅 Claim Daily I (Tend 2x)", key=f"q_d1_{save_key}", use_container_width=True):
                    st.session_state.action_cmd = f"claim_daily|d1|{time.time()}"
                c_r3, c_r4 = st.columns(2)
                if c_r3.button("📅 Claim Daily II (Harvest 3x)", key=f"q_d2_{save_key}", use_container_width=True):
                    st.session_state.action_cmd = f"claim_daily|d2|{time.time()}"
                if c_r4.button("📅 Claim Daily III (Place 4x)", key=f"q_d3_{save_key}", use_container_width=True):
                    st.session_state.action_cmd = f"claim_daily|d3|{time.time()}"
                c_r5, c_r6 = st.columns(2)
                if c_r5.button("🗓️ Claim Weekly I (15 Harvests)", key=f"q_w1_{save_key}", use_container_width=True):
                    st.session_state.action_cmd = f"claim_weekly|w1|{time.time()}"
                if c_r6.button("🗓️ Claim Weekly II (12 Tends)", key=f"q_w2_{save_key}", use_container_width=True):
                    st.session_state.action_cmd = f"claim_weekly|w2|{time.time()}"
                c_r7, c_r8 = st.columns(2)
                if c_r7.button("🌙 Claim Monthly I (50 Tends)", key=f"q_m1_{save_key}", use_container_width=True):
                    st.session_state.action_cmd = f"claim_monthly|m1|{time.time()}"
                if c_r8.button("🌙 Claim Monthly II (60 Harvests)", key=f"q_m2_{save_key}", use_container_width=True):
                    st.session_state.action_cmd = f"claim_monthly|m2|{time.time()}"

            elif q_sub == "📖 Story":
                for q in world_stories:
                    with st.expander(f"Lvl {q['lvl']}: {q['title']}", expanded=(q["lvl"] == 1)):
                        st.write(f"**Required Item:** {q['req_item']} | **Flora:** {q['flora']} | **Decor:** {q['decor']} | **Wildlife:** {q['wild']} | **Tends:** {q['tends']}")
                        st.success(f"**Reward:** +{q['xp']} XP & +{q['rew']} {currency_label}")
                        if st.button(f"✨ Claim {q['title']}", key=f"st_btn_{save_key}_{q['lvl']}", use_container_width=True):
                            st.session_state.action_cmd = f"claim_story|{time.time()}"

            elif q_sub == "📅 Daily":
                for dq in daily_quests:
                    with st.expander(f"Lvl {dq['lvl']}+ • {dq['title']}", expanded=True):
                        st.write(f"**Task:** {dq['task']}")
                        st.success(f"**Reward:** +{dq['xp']} XP & +{dq['rew']} {currency_label}")
                        if st.button(f"🎁 Claim {dq['title']}", key=f"btn_{save_key}_{dq['id']}", use_container_width=True):
                            st.session_state.action_cmd = f"claim_daily|{dq['id']}|{time.time()}"

            elif q_sub == "🗓️ Weekly":
                for wq in weekly_quests:
                    with st.expander(f"Lvl {wq['lvl']}+ • {wq['title']}", expanded=True):
                        st.write(f"**Task:** {wq['task']}")
                        st.success(f"**Reward:** +{wq['xp']} XP & +{wq['rew']} {currency_label}")
                        if st.button(f"🎁 Claim {wq['title']}", key=f"btn_{save_key}_{wq['id']}", use_container_width=True):
                            st.session_state.action_cmd = f"claim_weekly|{wq['id']}|{time.time()}"

            elif q_sub == "🌙 Monthly":
                for mq in monthly_quests:
                    with st.expander(f"Lvl {mq['lvl']}+ • {mq['title']}", expanded=True):
                        st.write(f"**Task:** {mq['task']}")
                        st.success(f"**Reward:** +{mq['xp']} XP & +{mq['rew']} {currency_label}")
                        if st.button(f"🎁 Claim {mq['title']}", key=f"btn_{save_key}_{mq['id']}", use_container_width=True):
                            st.session_state.action_cmd = f"claim_monthly|{mq['id']}|{time.time()}"
        with tab_guide:
            st.markdown("### 📖 Sanctuary Field Guide")
            total_items = sum(len(v) for v in theme["items"].values())
            owned_count = len(st.session_state[unlocked_state_key])
            st.progress(min(1.0, owned_count / total_items), text=f"Collection Progress: {owned_count} / {total_items} Discovered")
            st.markdown("**⚔️ Incremental Sanctuary Skills:**")
            st.write("• **5 Core Skills:** **🌿 Gardening**, **🔨 Construction**, **⚖️ Trading**, **🐾 Pet Bonding**, and **🤝 Fellowship** all level incrementally on a balance RPG curve.")
            st.write("• **Item Mastery:** Harvesting any item repeatedly raises its **Species Mastery Level**, permanently increasing its passive currency rate!")
            st.write("• **Harvest Output & Speed:** Every 10 Gardening levels boosts harvest drops (`2x`, `3x`, `4x`), and **⚡ Harvest Speed Upgrades** cut sparkle wait times.")
            st.write("• **Pet Caretakers:** Bond with Wildlife to activate **Auto-Gatherers, Auto-Tenders & Foragers** in **⚔️ Skills & Pets**!")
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
    pet_roles_json = json.dumps(PET_ROLES)
    starter_unlocked_json = json.dumps(theme["starter_unlocked"])
    starter_items_json = json.dumps(theme["starter_items"])
    starter_decor_name = "🧱 Brick Pile" if "Enchanted" in active_theme_name else "🛢️ Oak Barrel"
    first_craft_name = "🌟 Sun-Glass Prism" if "Enchanted" in active_theme_name else "🔮 Runic Cairn-Stone"
    is_design_js = "true" if design_mode else "false"
    active_cat_js = catalog_flat[selected_item]["cat"]
    weather_code = "rain" if "Rain" in weather_mode else ("star" if "Starlight" in weather_mode else "sun")
    hud_hint = f"Active: <b>{selected_item}</b> (Click ground to place • Drag to move)" if design_mode else "<b>Sanctuary View</b> (Click ✨ sparkles to harvest & raise Mastery • Click 🐾 wildlife to pet!)"
    interactive_canvas = f'''
    <style>
        @keyframes flutter {{ 0%, 100% {{ transform: translate(-50%, -85%) translateY(0px) rotate(-4deg); }} 50% {{ transform: translate(-50%, -85%) translateY(-8px) rotate(4deg); }} }}
        @keyframes pulseGlow {{ 0%, 100% {{ transform: translate(-50%, -50%) scale(1); }} 50% {{ transform: translate(-50%, -50%) scale(1.25); }} }}
        @keyframes floatUp {{ 0% {{ opacity: 1; transform: translate(-50%, -50%) scale(1); }} 100% {{ opacity: 0; transform: translate(-50%, -140%) scale(1.3); }} }}
        @keyframes bounceHand {{ 0%, 100% {{ transform: translateY(0px) scale(1); }} 50% {{ transform: translateY(-9px) scale(1.3); }} }}
        @keyframes spotlightRing {{ 0%, 100% {{ box-shadow: 0 0 0 4px #f1c40f, 0 0 22px #f1c40f; }} 50% {{ box-shadow: 0 0 0 9px #ff9f43, 0 0 38px #ff9f43; }} }}
        .tut-pointer {{ display: inline-block; font-size: 24px; animation: bounceHand 0.72s ease-in-out infinite; filter: drop-shadow(0 3px 5px rgba(0,0,0,0.85)); }}
        .tut-highlight {{ animation: spotlightRing 0.9s ease-in-out infinite !important; border-radius: 10px; }}
        .ground-guide {{ position: absolute; left: 50%; top: 68%; transform: translate(-50%, -50%); background: rgba(241, 196, 15, 0.45); border: 4px dashed #fff9db; border-radius: 50%; width: 175px; height: 96px; display: none; align-items: center; justify-content: center; flex-direction: column; color: #ffffff; font-family: sans-serif; font-size: 13px; font-weight: bold; z-index: 9997; pointer-events: none; text-shadow: 0 2px 5px black; animation: spotlightRing 0.9s ease-in-out infinite; }}
        .sprite {{ position: absolute; transform: translate(-50%, -85%); cursor: grab; user-select: none; touch-action: none; filter: drop-shadow(0px 6px 4px rgba(0,0,0,0.4)); }}
        .wildlife {{ animation: flutter 2.8s ease-in-out infinite; cursor: pointer; }}
        .float-heart {{ position: absolute; pointer-events: none; font-size: 18px; z-index: 9999; animation: floatUp 1.1s ease-out forwards; }}
        .harvest-orb {{ position: absolute; transform: translate(-50%, -50%); background: radial-gradient(circle, #fff9db 0%, #f1c40f 60%, transparent 100%); border-radius: 50%; width: 34px; height: 34px; display: flex; align-items: center; justify-content: center; font-size: 17px; cursor: pointer; z-index: 9998; box-shadow: 0 0 16px #f1c40f; animation: pulseGlow 1.2s ease-in-out infinite; }}
        .tut-bar {{ display: flex; justify-content: space-between; align-items: center; background: linear-gradient(90deg, #b33939, #cd6133); color: #fff9db; padding: 10px 16px; border-radius: 12px; font-family: sans-serif; font-size: 13px; margin-bottom: 8px; border: 2px solid #f1c40f; }}
        .hud-bar {{ display: flex; justify-content: space-between; align-items: center; background: #1e272e; color: white; padding: 9px 16px; border-radius: 12px 12px 0 0; font-family: sans-serif; font-size: 14px; }}
        .skill-bar {{ display: flex; gap: 6px; flex-wrap: wrap; background: #141a1f; color: #f5f6fa; padding: 6px 14px; font-family: sans-serif; font-size: 11.5px; border-top: 1px solid #2f3640; }}
        .sk-pill {{ background: #222f3e; border: 1px solid #34495e; padding: 2px 8px; border-radius: 8px; }}
        .bag-bar {{ background: #182026; color: #dfe6e9; padding: 6px 16px; font-family: sans-serif; font-size: 12px; border-top: 1px solid #2f3640; }}
        .story-bar {{ display: flex; justify-content: space-between; align-items: center; background: #2c2c54; color: #f7f1e3; padding: 8px 16px; font-family: sans-serif; font-size: 13px; border-radius: 0 0 12px 12px; margin-bottom: 10px; border-top: 1px solid #40407a; }}
        .claim-btn {{ background: #f1c40f; color: #1e272e; border: none; border-radius: 6px; padding: 6px 14px; font-weight: bold; cursor: pointer; font-size: 12px; }}
        .tend-btn {{ background: #2ecc71; color: #1e272e; border: none; border-radius: 8px; padding: 5px 12px; font-weight: bold; cursor: pointer; position: relative; }}
        .xp-pill {{ background: #2ecc71; color: #1e272e; font-weight: bold; padding: 3px 10px; border-radius: 12px; }}
        .cur-pill {{ background: #3498db; color: white; font-weight: bold; padding: 3px 10px; border-radius: 12px; }}
        .harm-pill {{ background: #9b59b6; color: white; font-weight: bold; padding: 3px 8px; border-radius: 10px; font-size: 12px; margin-left: 6px; }}
        .toast {{ position: absolute; bottom: 16px; left: 50%; transform: translateX(-50%); background: rgba(0,0,0,0.92); color: #f1c40f; padding: 8px 18px; border-radius: 20px; font-family: sans-serif; font-size: 13px; font-weight: bold; z-index: 9999; pointer-events: none; transition: opacity 0.4s; opacity: 0; }}
    </style>
    <div id="tut-bar" class="tut-bar" style="display:none;">
        <div id="tut-text">🎓 <b>Caretaker Guide:</b> Loading...</div>
        <button id="tut-claim-btn" class="claim-btn tut-highlight" style="display:none;" onclick="claimTutorial()">👆 Claim Boost!</button>
    </div>

    <div class="hud-bar">
        <div><span class="xp-pill" id="lvl-display">Caretaker Lvl 1</span> <span id="xp-display" style="margin-left:8px;color:#d2dae2;">0 / 41 XP</span> <span class="harm-pill" id="harm-display">Harmony: 1.0x</span></div>
        <div><span id="tend-hand" class="tut-pointer" style="display:none;margin-right:6px;">👉</span><button id="tend-btn" class="tend-btn" onclick="quickTend()">✨ Tend</button> <span class="cur-pill" id="cur-display" style="margin-left:8px;">65 {currency_label}</span> <span id="rate-display" style="margin-left:6px;font-size:12px;color:#808e9b;">(+0/min)</span></div>
    </div>
    <div class="skill-bar" id="skill-bar">⚔️ Loading 5 Sanctuary Skills...</div>
    <div class="bag-bar" id="bag-display">🎒 <b>Harvest Bag:</b> Empty • <b>Hot Market (2x):</b> Loading...</div>
    <div class="story-bar">
        <div id="story-text">📖 <b>Active Quest Tracker:</b> Loading...</div>
        <button id="claim-story-btn" class="claim-btn tut-highlight" style="display:none;" onclick="claimStory()">👆 Claim Chapter Reward!</button>
    </div>

    <div id="garden" style="position:relative;width:100%;height:455px;border-radius:16px;border:3px solid #2f3640;overflow:hidden;cursor:{'crosshair' if design_mode else 'default'};">
        {bg_svg}
        <div style="position:absolute;inset:0;pointer-events:none;background:{'rgba(41,128,185,0.16)' if weather_code=='rain' else ('rgba(15,12,41,0.24)' if weather_code=='star' else 'transparent')};"></div>
        <div style="position:absolute;top:12px;left:16px;z-index:9999;background:rgba(0,0,0,0.58);color:white;padding:6px 14px;border-radius:20px;font-family:sans-serif;font-size:13px;pointer-events:none;">
            {plot_slot.split(':')[0]} • <b>{backdrop_name}</b> • {hud_hint}
        </div>
        <div id="ground-guide" class="ground-guide"><span class="tut-pointer">👇</span>CLICK GROUND HERE!</div>
        <div id="toast" class="toast"></div>
        <div id="sprite-layer" style="position:absolute;inset:0;"></div>
        <div id="orb-layer" style="position:absolute;inset:0;pointer-events:none;"></div>
    </div>
    <script>
        window.onerror = function(msg, url, line) {{
            document.getElementById('story-text').innerHTML = "⚠️ JS Error (Line " + line + "): " + msg;
        }};
    </script>
        <script>
        const ACCOUNT_KEY = '{save_key}_account';
        const PLOT_KEY = '{plot_save_key}_layout';
        const CMD_KEY = '{save_key}_last_cmd';
        const catalog = {catalog_json};
        const storyChapters = {story_json};
        const recipes = {recipes_json};
        const neighbors = {neighbors_json};
        const petRoles = {pet_roles_json};
        const activeLabel = "{selected_item}";
        const activeCat = "{active_cat_js}";
        const starterDecorName = "{starter_decor_name}";
        const firstCraftName = "{first_craft_name}";
        const activeSize = {active_size};
        const currencyName = "{currency_label}";
        const incomingCmd = "{cmd}";
        const isDesignMode = {is_design_js};
        const weatherCode = "{weather_code}";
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

        function clearParentSpotlights() {{
            try {{
                const pDoc = window.parent.document;
                if (!pDoc) return;
                pDoc.querySelectorAll('.mystic-spotlight').forEach(el => el.classList.remove('mystic-spotlight'));
                pDoc.querySelectorAll('.mystic-badge').forEach(el => el.remove());
            }} catch (e) {{}}
        }}

        function addParentSpotlight(matchText, badgeLabel) {{
            try {{
                const pDoc = window.parent.document;
                if (!pDoc) return;
                let styleEl = pDoc.getElementById('mystic-tut-css');
                if (!styleEl) {{
                    styleEl = pDoc.createElement('style');
                    styleEl.id = 'mystic-tut-css';
                    styleEl.innerHTML = `
                        @keyframes mysticPulse {{ 0%, 100% {{ box-shadow: 0 0 0 4px #f1c40f, 0 0 24px #f1c40f !important; transform: scale(1); }} 50% {{ box-shadow: 0 0 0 9px #ff9f43, 0 0 38px #ff9f43 !important; transform: scale(1.03); }} }}
                        @keyframes mysticFinger {{ 0%, 100% {{ transform: translateX(0px); }} 50% {{ transform: translateX(6px); }} }}
                        .mystic-spotlight {{ animation: mysticPulse 0.85s infinite !important; border: 3px solid #f1c40f !important; border-radius: 10px !important; position: relative !important; z-index: 9999 !important; }}
                        .mystic-badge {{ background: #f1c40f; color: #1e272e; font-weight: 900; font-size: 12px; padding: 3px 9px; border-radius: 8px; margin-left: 8px; box-shadow: 0 3px 8px rgba(0,0,0,0.6); display: inline-block; animation: mysticFinger 0.7s infinite; }}
                    `;
                    pDoc.head.appendChild(styleEl);
                }}
                if (!matchText) return;
                const candidates = Array.from(pDoc.querySelectorAll('button, label, [role="tab"]'));
                for (const el of candidates) {{
                    if (el.innerText && el.innerText.includes(matchText) && !el.classList.contains('mystic-spotlight')) {{
                        el.classList.add('mystic-spotlight');
                        const b = pDoc.createElement('span');
                        b.className = 'mystic-badge';
                        b.innerText = badgeLabel;
                        el.appendChild(b);
                        break;
                    }}
                }}
            }} catch (e) {{}}
        }}

        const XP_TABLE = new Array(2);
        XP_TABLE[0] = 0;
        XP_TABLE[1] = 0;
        (function buildXpTable() {{
            let pts = 0;
            for (let lvl = 1; lvl <= 100; lvl++) {{
                pts += Math.floor(lvl + 300 * Math.pow(2, lvl / 7.0));
                XP_TABLE.push(Math.floor((pts / 4) * 0.50));
            }}
        }})();

        function getSkillLevel(xpVal) {{
            let lvl = 1;
            for (let i = 2; i <= 100; i++) {{
                if ((xpVal || 0) >= XP_TABLE[i]) lvl = i;
                else break;
            }}
            return lvl;
        }}

        function getNextSkillXp(lvl) {{
            return lvl >= 100 ? XP_TABLE[100] : XP_TABLE[lvl + 1];
        }}

        function grantSkillXp(skillKey, amount) {{
            if (!acct.skills) acct.skills = {{ gardening: 0, construction: 0, trading: 0, bonding: 0, fellowship: 0 }};
            const oldLvl = getSkillLevel(acct.skills[skillKey] || 0);
            acct.skills[skillKey] = (acct.skills[skillKey] || 0) + amount;
            acct.xp += Math.round(amount * 0.6);
            const newLvl = getSkillLevel(acct.skills[skillKey]);
            if (newLvl > oldLvl) {{
                playChime(783.99, 0.45);
                showToast(`🎉 LEVEL UP! ${{skillKey.toUpperCase()}} reached Level ${{newLvl}}!`);
            }}
        }}

        const defaultAcct = {{
            xp: 0, currency: 65, elixirUntil: 0,
            skills: {{ gardening: 0, construction: 0, trading: 0, bonding: 0, fellowship: 0 }},
            mastery: {{}},
            speedUpgradeLvl: 0,
            activeRoles: {{ collector: false, tender: false, forager: false }},
            totalTends: 0, totalHarvests: 0, totalCrafted: 0, totalNpcHelps: 0,
            tutStep: 0, storyIdx: 0,
            bag: {{ "🌻 Sunlit Pollen": 1, "🧱 Carved Stone": 1, "🌱 Sage Leaf": 1 }},
            npcHearts: {{}}, npcHelpsToday: {{}},
            dailyDate: todayStr, dailyTends: 0, dailyHarvests: 0, dailyPlaced: 0,
            dailyClaimed: new Array(), weeklyClaimed: new Array(), monthlyClaimed: new Array(),
            unlocked: {starter_unlocked_json}
        }};
        let rawAcct = localStorage.getItem(ACCOUNT_KEY);
        let acct = rawAcct ? JSON.parse(rawAcct) : defaultAcct;
        if (!acct.skills) acct.skills = {{ gardening: 0, construction: 0, trading: 0, bonding: 0, fellowship: 0 }};
        if (!acct.mastery) acct.mastery = {{}};
        if (acct.speedUpgradeLvl === undefined) acct.speedUpgradeLvl = 0;
        if (!acct.activeRoles) acct.activeRoles = {{ collector: false, tender: false, forager: false }};
        if (!acct.bag) acct.bag = {{}};
        if (!acct.npcHearts) acct.npcHearts = {{}};
        if (!acct.npcHelpsToday) acct.npcHelpsToday = {{}};
        if (!acct.weeklyClaimed) acct.weeklyClaimed = new Array();
        if (!acct.monthlyClaimed) acct.monthlyClaimed = new Array();
        if (acct.totalCrafted === undefined) acct.totalCrafted = 0;
        if (acct.elixirUntil === undefined) acct.elixirUntil = 0;
        if (acct.totalNpcHelps === undefined) acct.totalNpcHelps = 0;
        if (acct.dailyDate !== todayStr) {{
            acct.dailyDate = todayStr; acct.dailyTends = 0; acct.dailyHarvests = 0; acct.dailyPlaced = 0;
            acct.dailyClaimed = new Array(); acct.npcHelpsToday = {{}};
        }}

        let rawPlot = localStorage.getItem(PLOT_KEY);
        let plotItems = rawPlot ? JSON.parse(rawPlot) : (PLOT_KEY.includes("Plot_1") ? {starter_items_json} : new Array());

        const TUTORIAL_STEPS = [
            {{ title: "Step 1/14 — Tend Your Sanctuary", desc: "Follow the 👉 finger and click the glowing [✨ Tend] button on the HUD bar!", xp: 35, rew: 25, check: (s, c) => s.totalTends >= 1 }},
            {{ title: "Step 2/14 — Open Design Mode", desc: "Follow the gold spotlight above and toggle [🛠️ Design Mode] ON to open your tools!", xp: 35, rew: 25, check: (s, c) => isDesignMode }},
            {{ title: "Step 3/14 — Place Decor (1.5x Harmony)", desc: "Click [Decor] -> select [" + starterDecorName + "] -> click the glowing 👇 circle on the ground!", xp: 50, rew: 40, check: (s, c) => (c.Flora > 0 && c.Decor > 0 && c.Wildlife > 0) }},
            {{ title: "Step 4/14 — Switch to Sanctuary View", desc: "Toggle [🛠️ Design Mode] OFF above so you can pet animals and harvest sparkles!", xp: 35, rew: 25, check: (s, c) => !isDesignMode }},
            {{ title: "Step 5/14 — Pet & Bond With Wildlife", desc: "Click your placed animal (" + (starterDecorName.includes("Brick") ? "🦋" : "🦔") + ") to raise its Bond Level & Pet Bonding skill!", xp: 45, rew: 35, check: (s, c) => (s.skills.bonding || 0) > 0 }},
            {{ title: "Step 6/14 — Harvest Magic Sparkles", desc: "Click a glowing [✨] sparkle orb (with the 👇 pointer) to gather materials & raise Item Mastery!", xp: 50, rew: 40, check: (s, c) => s.totalHarvests >= 1 }},
            {{ title: "Step 7/14 — Unlock a Level 2 Blueprint", desc: "Turn Design Mode ON -> open [🏪 Shop] -> buy any Level 2 item (+Construction XP)!", xp: 60, rew: 45, check: (s, c) => s.unlocked.length > 4 }},
            {{ title: "Step 8/14 — Place Your New Shop Item", desc: "Open [🎨 Palette], click your new 🟢 Level 2 item, and click the ground to place it!", xp: 60, rew: 45, check: (s, c) => plotItems.length >= 4 }},
            {{ title: "Step 9/14 — Sell Goods on the Market", desc: "Open [⚒️ Craft] -> scroll to [⚖️ Trade Market] and sell 1 material (+Trading XP)!", xp: 65, rew: 55, check: (s, c) => (s.skills.trading || 0) > 0 }},
            {{ title: "Step 10/14 — Craft Your 1st Masterpiece", desc: "In [⚒️ Craft], craft [" + firstCraftName + "] using your harvested materials!", xp: 80, rew: 65, check: (s, c) => s.unlocked.includes(firstCraftName) }},
            {{ title: "Step 11/14 — Place Your Crafted Item", desc: "Open [🎨 Palette], select your 🟢 green [" + firstCraftName + "], and place it on the ground!", xp: 80, rew: 65, check: (s, c) => plotItems.some(it => catalog[it.label] && catalog[it.label].crafted) }},
            {{ title: "Step 12/14 — Upgrade Speed & Pet Caretaker", desc: "Open [⚔️ Skills & Pets] -> click [⚡ Upgrade Harvest Speed] AND toggle ON [✨ Sparkle Gatherer]!", xp: 90, rew: 75, check: (s, c) => (s.speedUpgradeLvl >= 1 && s.activeRoles.collector) }},
            {{ title: "Step 13/14 — Help a Neighboring Land", desc: "Open [🧑‍🌾 Neighbors] tab and click [🤝 Help Land] on Pip's land (+Fellowship XP & ❤️)!", xp: 95, rew: 80, check: (s, c) => s.totalNpcHelps >= 1 }},
            {{ title: "Step 14/14 — Claim Chapter I & Graduate!", desc: "Click [👆 Claim Chapter Reward!] (or open [📜 Quests]) to complete Chapter I & hide this guide!", xp: 150, rew: 120, check: (s, c) => s.storyIdx >= 1 }}
        ];

        function getItemMasteryLevel(itemLabel) {{
            const harvests = acct.mastery[itemLabel] || 0;
            return Math.min(50, Math.floor(harvests / 3) + 1);
        }}

        function getHarvestOutputCount(itemLabel) {{
            const gardLvl = getSkillLevel(acct.skills.gardening || 0);
            const itemMast = getItemMasteryLevel(itemLabel);
            return 1 + Math.floor(gardLvl / 10) + Math.floor(itemMast / 6);
        }}

        function getItemHarvestCooldownMs(itemLabel) {{
            const info = catalog[itemLabel];
            const reqLvl = info ? info.req_lvl : 1;
            const gardLvl = getSkillLevel(acct.skills.gardening || 0);
            let baseSec = 32;
            let minSec = 20;
            if (reqLvl >= 65) {{ baseSec = 16; minSec = 9; }}
            else if (reqLvl >= 35 || (info && info.crafted)) {{ baseSec = 21; minSec = 12; }}
            else if (reqLvl >= 12) {{ baseSec = 26; minSec = 16; }}

            const gardReduction = Math.floor(gardLvl / 12);
            const speedBonusMult = Math.max(0.25, 1.0 - (acct.speedUpgradeLvl * 0.08));
            let finalSec = Math.max(minSec, Math.round((baseSec - gardReduction) * speedBonusMult));
            if (weatherCode === "rain") finalSec = Math.max(7, Math.round(finalSec * 0.75));
            return finalSec * 1000;
        }}

        let audioCtx = null;
        function playChime(freq, duration) {{
            try {{
                if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.type = 'sine';
                osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
                osc.frequency.exponentialRampToValueAtTime(freq * 1.5, audioCtx.currentTime + duration);
                gain.gain.setValueAtTime(0.08, audioCtx.currentTime);
                gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + duration);
                osc.connect(gain);
                gain.connect(audioCtx.destination);
                osc.start();
                osc.stop(audioCtx.currentTime + duration);
            }} catch (e) {{}}
        }}

        function runTutorialSpotlights(c) {{
            const tendBtn = document.getElementById('tend-btn');
            const tendHand = document.getElementById('tend-hand');
            const groundGuide = document.getElementById('ground-guide');

            tendBtn.classList.remove('tut-highlight');
            tendHand.style.display = 'none';
            groundGuide.style.display = 'none';
            clearParentSpotlights();

            if (acct.tutStep >= TUTORIAL_STEPS.length) return;
            const step = TUTORIAL_STEPS.at(acct.tutStep);
            if (step.check(acct, c)) return;

            if (acct.tutStep === 0) {{
                tendBtn.classList.add('tut-highlight');
                tendHand.style.display = 'inline-block';
            }} else if (acct.tutStep === 1) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 CLICK TO OPEN');
            }} else if (acct.tutStep === 2) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else {{
                    addParentSpotlight('Palette', '👉 TAB');
                    addParentSpotlight('Decor', '👉 2. CLICK DECOR');
                }}
            }} else if (acct.tutStep === 3) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else if (activeCat !== 'Decor') addParentSpotlight('Decor', '👉 1. CLICK DECOR');
                else if (!acct.unlocked.includes(activeLabel)) addParentSpotlight(starterDecorName, '👉 2. PICK ITEM');
                else groundGuide.style.display = 'flex';
            }} else if (acct.tutStep === 4 || acct.tutStep === 5) {{
                if (isDesignMode) addParentSpotlight('Design Mode', '👉 TOGGLE OFF');
            }} else if (acct.tutStep === 7) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else {{
                    addParentSpotlight('Shop', '👉 2. CLICK SHOP');
                    setTimeout(() => addParentSpotlight('Lvl 2 •', '👉 3. BUY LVL 2'), 120);
                }}
            }} else if (acct.tutStep === 8) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else {{
                    addParentSpotlight('Palette', '👉 2. CLICK PALETTE');
                    if (acct.unlocked.includes(activeLabel) && activeLabel !== "🌻 Sunflower" && activeLabel !== "🌱 Herb Spiral") {{
                        groundGuide.style.display = 'flex';
                    }} else {{
                        setTimeout(() => addParentSpotlight('(Lvl 2)', '👉 3. PICK LVL 2'), 120);
                    }}
                }}
            }} else if (acct.tutStep === 9) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else {{
                    addParentSpotlight('Craft', '👉 2. CLICK CRAFT');
                    setTimeout(() => addParentSpotlight('Sell 1x', '👉 3. SELL 1 GOOD'), 120);
                }}
            }} else if (acct.tutStep === 10) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else {{
                    addParentSpotlight('Craft', '👉 2. CLICK CRAFT');
                    setTimeout(() => addParentSpotlight(firstCraftName, '👉 3. FORGE THIS'), 120);
                }}
            }} else if (acct.tutStep === 11) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else {{
                    addParentSpotlight('Palette', '👉 2. CLICK PALETTE');
                    if (catalog[activeLabel] && catalog[activeLabel].crafted) {{
                        groundGuide.style.display = 'flex';
                    }} else {{
                        setTimeout(() => addParentSpotlight('(Crafted)', '👉 3. PICK RELIC'), 120);
                    }}
                }}
            }} else if (acct.tutStep === 12) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else {{
                    addParentSpotlight('Skills & Pets', '👉 2. CLICK SKILLS');
                    setTimeout(() => addParentSpotlight('Upgrade Harvest Speed', '👉 3. UPGRADE SPEED'), 120);
                }}
            }} else if (acct.tutStep === 13) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else {{
                    addParentSpotlight('Skills & Pets', '👉 2. CLICK SKILLS');
                    setTimeout(() => addParentSpotlight('Sparkle Gatherer', '👉 3. ENABLE PET'), 120);
                }}
            }} else if (acct.tutStep === 14) {{
                if (!isDesignMode) addParentSpotlight('Design Mode', '👉 1. OPEN DESIGN');
                else {{
                    addParentSpotlight('Neighbors', '👉 2. CLICK TAB');
                    setTimeout(() => addParentSpotlight('Help Land', '👉 3. HELP PIP'), 120);
                }}
            }}
        }}



        function getCounts() {{
            let c = {{ Flora: 0, Decor: 0, Wildlife: 0 }};
            plotItems.forEach(it => {{ if (catalog[it.label]) c[catalog[it.label].cat]++; }});
            return c;
        }}

        function getHarmony() {{
            const c = getCounts();
            return (c.Flora > 0 && c.Decor > 0 && c.Wildlife > 0) ? 1.5 : 1.0;
        }}

        function getPassiveRate() {{
            let base = 0;
            plotItems.forEach(it => {{
                const info = catalog[it.label];
                if (!info) return;
                const itemMast = getItemMasteryLevel(it.label);
                let itemRate = info.rate + (it.bond || 0) + Math.floor((itemMast - 1) * 1.5);
                if (weatherCode === "star" && info.cat === "Wildlife") itemRate *= 2;
                base += itemRate;
            }});
            let mult = getHarmony();
            if (weatherCode === "sun") mult *= 1.2;
            if (Date.now() < acct.elixirUntil) mult *= 2.0;
            return Math.round(base * mult);
        }}

        function showToast(msg) {{
            const t = document.getElementById('toast');
            t.innerText = msg;
            t.style.opacity = '1';
            setTimeout(() => {{ t.style.opacity = '0'; }}, 3100);
        }}

        function getCounts() {{
            let c = {{ Flora: 0, Decor: 0, Wildlife: 0 }};
            plotItems.forEach(it => {{ if (catalog[it.label]) c[catalog[it.label].cat]++; }});
            return c;
        }}

        function getHarmony() {{
            const c = getCounts();
            return (c.Flora > 0 && c.Decor > 0 && c.Wildlife > 0) ? 1.5 : 1.0;
        }}

        function getPassiveRate() {{
            let base = 0;
            plotItems.forEach(it => {{
                const info = catalog[it.label];
                if (!info) return;
                const itemMast = getItemMasteryLevel(it.label);
                let itemRate = info.rate + (it.bond || 0) + Math.floor((itemMast - 1) * 1.5);
                if (weatherCode === "star" && info.cat === "Wildlife") itemRate *= 2;
                base += itemRate;
            }});
            let mult = getHarmony();
            if (weatherCode === "sun") mult *= 1.2;
            if (Date.now() < acct.elixirUntil) mult *= 2.0;
            return Math.round(base * mult);
        }}

        function showToast(msg) {{
            const t = document.getElementById('toast');
            t.innerText = msg;
            t.style.opacity = '1';
            setTimeout(() => {{ t.style.opacity = '0'; }}, 3100);
        }}

        window.claimTutorial = function() {{
            if (acct.tutStep >= TUTORIAL_STEPS.length) return;
            const step = TUTORIAL_STEPS.at(acct.tutStep);
            acct.xp += step.xp;
            acct.currency += step.rew;
            acct.tutStep += 1;
            playChime(523.25, 0.35);
            if (acct.tutStep >= TUTORIAL_STEPS.length) {{
                clearParentSpotlights();
                showToast(step.storyEvent + " (Tutorial Complete!)");
            }} else {{
                showToast(step.storyEvent + " (+" + step.xp + " XP & +" + step.rew + ")");
            }}
            saveAll();
        }};

        window.claimStory = function() {{
            if (acct.storyIdx >= storyChapters.length) return;
            const ch = storyChapters.at(acct.storyIdx);
            const lvl = getSkillLevel(acct.xp);
            const c = getCounts();
            const hasReqItem = plotItems.some(it => it.label === ch.req_item);
            const ready = (lvl >= ch.lvl && hasReqItem && c.Flora >= ch.flora && c.Decor >= ch.decor && c.Wildlife >= ch.wild && acct.totalTends >= ch.tends);
            if (!ready) {{
                showToast("🔒 Story Chapter requirements not met yet!");
                return;
            }}
            acct.xp += ch.xp;
            acct.currency += ch.rew;
            acct.storyIdx += 1;
            playChime(659.25, 0.45);
            showToast("📖 " + ch.title + " Complete! +" + ch.xp + " XP & +" + ch.rew + " " + currencyName);
            saveAll();
        }};
        function updateHUD() {{
            const lvl = getSkillLevel(acct.xp);
            const nextXp = getNextSkillXp(lvl);
            const c = getCounts();
            const elixirTag = (Date.now() < acct.elixirUntil) ? " • 🧪 2x ELIXIR!" : "";
            document.getElementById('lvl-display').innerText = 'Caretaker Lvl ' + lvl + (lvl === 100 ? ' (MAX)' : '');
            document.getElementById('xp-display').innerText = acct.xp.toLocaleString() + ' / ' + nextXp.toLocaleString() + ' XP';
            document.getElementById('harm-display').innerText = 'Harmony: ' + getHarmony().toFixed(1) + 'x' + elixirTag;
            document.getElementById('cur-display').innerText = Math.floor(acct.currency).toLocaleString() + ' ' + currencyName;
            document.getElementById('rate-display').innerText = '(+' + getPassiveRate() + '/min)';

            const gLvl = getSkillLevel(acct.skills.gardening || 0);
            const cLvl = getSkillLevel(acct.skills.construction || 0);
            const tLvl = getSkillLevel(acct.skills.trading || 0);
            const bLvl = getSkillLevel(acct.skills.bonding || 0);
            const fLvl = getSkillLevel(acct.skills.fellowship || 0);
            const totalSkillLvl = gLvl + cLvl + tLvl + bLvl + fLvl;
            const outBonus = 1 + Math.floor(gLvl / 10);

            document.getElementById('skill-bar').innerHTML = `
                <span class="sk-pill">🌿 Gardening <b>Lv.${{gLvl}}</b> (${{outBonus}}x Drops)</span>
                <span class="sk-pill">🔨 Construction <b>Lv.${{cLvl}}</b></span>
                <span class="sk-pill">⚖️ Trading <b>Lv.${{tLvl}}</b></span>
                <span class="sk-pill">🐾 Bonding <b>Lv.${{bLvl}}</b></span>
                <span class="sk-pill">🤝 Fellowship <b>Lv.${{fLvl}}</b></span>
                <span class="sk-pill">⚡ Speed <b>Lv.${{acct.speedUpgradeLvl}}/10</b></span>
                <span class="sk-pill" style="border-color:#f1c40f;color:#f1c40f;">Total Skill: <b>${{totalSkillLvl}}</b></span>
            `;

            const bagEntries = Object.entries(acct.bag).filter(([k, v]) => v > 0).map(([k, v]) => `${{k}}: <b>${{v}}</b>`);
            document.getElementById('bag-display').innerHTML = `🎒 <b>Harvest Bag:</b> ${{bagEntries.length ? bagEntries.join(' • ') : 'Wait for ✨ sparkles to gather materials!'}} &nbsp;|&nbsp; 📈 <b>2x Hot Demand:</b> ${{hotMat}}`;

            const tutBar = document.getElementById('tut-bar');
            if (acct.tutStep < TUTORIAL_STEPS.length) {{
                const step = TUTORIAL_STEPS.at(acct.tutStep);
                const done = step.check(acct, c);
                tutBar.style.display = 'flex';
                document.getElementById('tut-text').innerHTML = `🎓 <b>${{step.title}}:</b> ${{step.desc}} <i>(+${{step.xp}} XP & +${{step.rew}})</i>`;
                document.getElementById('tut-claim-btn').style.display = done ? 'inline-block' : 'none';
            }} else {{
                tutBar.style.display = 'none';
                clearParentSpotlights();
            }}

            runTutorialSpotlights(c);

            const sText = document.getElementById('story-text');
            const sBtn = document.getElementById('claim-story-btn');
            if (acct.storyIdx >= storyChapters.length) {{
                sText.innerHTML = "👑 <b>All Story Chapters Complete!</b> Your sanctuary shines in the Golden Age of Mystic Rest.";
                sBtn.style.display = 'none';
            }} else {{
                const ch = storyChapters.at(acct.storyIdx);
                const hasReqItem = plotItems.some(it => it.label === ch.req_item);
                const ready = (lvl >= ch.lvl && hasReqItem && c.Flora >= ch.flora && c.Decor >= ch.decor && c.Wildlife >= ch.wild && acct.totalTends >= ch.tends);
                const itemTag = hasReqItem ? `✅ ${{ch.req_item}}` : `❌ ${{ch.req_item}}`;
                sText.innerHTML = `📖 <b>${{ch.title}}</b> (Lvl ${{ch.lvl}}): ${{itemTag}} • Flora ${{c.Flora}}/${{ch.flora}} • Decor ${{c.Decor}}/${{ch.decor}} • Wild ${{c.Wildlife}}/${{ch.wild}} • Tends ${{acct.totalTends}}/${{ch.tends}} → <i>+${{ch.xp}} XP & +${{ch.rew}}</i>`;
                sBtn.style.display = ready ? 'inline-block' : 'none';
            }}
        }}
        window.quickTend = function() {{
            const b = Math.max(6, Math.floor(getPassiveRate() / 2));
            grantSkillXp('gardening', 22);
            acct.currency += b;
            acct.dailyTends += 1;
            acct.totalTends += 1;
            playChime(440, 0.25);
            showToast('✨ Tended! +22 Gardening XP & +' + b + ' ' + currencyName);
            saveAll();
        }};

        function saveAll() {{
            localStorage.setItem(ACCOUNT_KEY, JSON.stringify(acct));
            localStorage.setItem(PLOT_KEY, JSON.stringify(plotItems));
            updateHUD();
        }}

        function tryPlaceItem(x, y) {{
            if (!isDesignMode) return;
            const info = catalog[activeLabel];
            if (!acct.unlocked.includes(activeLabel)) {{
                showToast('🔒 Locked! Buy or Craft ' + activeLabel + ' first!');
                return;
            }}
            plotItems.push({{ label: activeLabel, emoji: info.emoji, size: activeSize, x: x, y: y, anim: info.anim, bond: 0, lastHarvest: Date.now() }});
            grantSkillXp(info.cat === 'Decor' ? 'construction' : (info.cat === 'Wildlife' ? 'bonding' : 'gardening'), 18);
            acct.currency += 2;
            acct.dailyPlaced += 1;
            playChime(392, 0.2);
            saveAll();
            render();
        }}
        if (incomingCmd && localStorage.getItem(CMD_KEY) !== incomingCmd) {{
            localStorage.setItem(CMD_KEY, incomingCmd);
            const parts = incomingCmd.split('|');
            const lvl = getSkillLevel(acct.xp);
            if (incomingCmd.startsWith('drop_')) tryPlaceItem(50, 68);
            else if (incomingCmd.startsWith('tend_')) window.quickTend();
            else if (incomingCmd.startsWith('undo_')) {{ plotItems.pop(); saveAll(); }}
            else if (incomingCmd.startsWith('clear_')) {{ plotItems = []; saveAll(); }}
            else if (incomingCmd.startsWith('buy|')) {{
                const buyLabel = parts.at(1);
                const info = catalog[buyLabel];
                if (acct.unlocked.includes(buyLabel)) showToast('✅ Already owned ' + buyLabel + '!');
                else if (lvl < info.req_lvl) showToast('⭐ Requires Caretaker Level ' + info.req_lvl + '!');
                else if (acct.currency < info.cost) showToast('💧 Need ' + info.cost.toLocaleString() + ' ' + currencyName + '!');
                else {{
                    acct.currency -= info.cost;
                    acct.unlocked.push(buyLabel);
                    grantSkillXp('construction', 35);
                    playChime(523.25, 0.3);
                    showToast('🛒 Bought ' + buyLabel + '! +35 Construction XP');
                    saveAll();
                }}
            }}
            else if (incomingCmd.startsWith('sell|')) {{
                const sellLabel = parts.at(1);
                const info = catalog[sellLabel];
                if (!acct.unlocked.includes(sellLabel) || info.cost === 0) showToast('❌ No sellable blueprint for ' + sellLabel);
                else {{
                    const refund = Math.floor(info.cost * 0.85);
                    acct.unlocked = acct.unlocked.filter(u => u !== sellLabel);
                    plotItems = plotItems.filter(it => it.label !== sellLabel);
                    acct.currency += refund;
                    playChime(392, 0.25);
                    showToast('💰 Sold ' + sellLabel + ' for +' + refund.toLocaleString() + ' ' + currencyName + '!');
                    saveAll();
                }}
            }}
            else if (incomingCmd.startsWith('craft|')) {{
                const r = recipes.at(parseInt(parts.at(1)));
                const have1 = acct.bag[r.m1] || 0;
                const have2 = acct.bag[r.m2] || 0;
                if (have1 < r.c1 || have2 < r.c2) showToast(`⚒️ Need ${{r.c1}}x ${{r.m1}} & ${{r.c2}}x ${{r.m2}}!`);
                else {{
                    acct.bag[r.m1] -= r.c1;
                    acct.bag[r.m2] -= r.c2;
                    grantSkillXp('construction', 60);
                    playChime(659.25, 0.35);
                    if (r.type === "elixir") {{
                        if (r.name.includes("XP")) {{
                            acct.xp += 250;
                            showToast("⚗️ Drank Starlight Draught! +250 Caretaker XP & +60 Construction XP!");
                        }} else {{
                            acct.elixirUntil = Date.now() + 300000;
                            showToast("🧪 Harmony Elixir Active! 2x Rate for 5 mins (+60 Construction XP)!");
                        }}
                    }} else {{
                        if (!acct.unlocked.includes(r.name)) acct.unlocked.push(r.name);
                        acct.totalCrafted += 1;
                        showToast(`🔨 Crafted ${{r.name}}! Now 🟢 Unlocked in Palette (+60 Construction XP)`);
                    }}
                    saveAll();
                }}
            }}
            else if (incomingCmd.startsWith('sellmat|')) {{
                const m = parts.at(1);
                if ((acct.bag[m] || 0) < 1) showToast(`❌ No ${{m}} in your Harvest Bag!`);
                else {{
                    acct.bag[m] -= 1;
                    const tLvl = getSkillLevel(acct.skills.trading || 0);
                    const tradeBonus = 1 + (tLvl * 0.02);
                    const basePay = (m === hotMat) ? 50 : 25;
                    const pay = Math.round(basePay * tradeBonus);
                    acct.currency += pay;
                    grantSkillXp('trading', 28);
                    playChime(493.88, 0.25);
                    showToast(`⚖️ Sold 1x ${{m}} for +${{pay}} ${{currencyName}} (+28 Trading XP)`);
                    saveAll();
                }}
            }}
            else if (incomingCmd.startsWith('npchelp|')) {{
                const n = neighbors.find(x => x.id === parts.at(1));
                const used = acct.npcHelpsToday[n.id] || 0;
                if (lvl < n.lvl) showToast(`🔒 Requires Caretaker Level ${{n.lvl}} to visit ${{n.name}}!`);
                else if (used >= 4) showToast(`⏳ Already helped ${{n.name}} 4/4 times today!`);
                else {{
                    acct.npcHelpsToday[n.id] = used + 1;
                    acct.npcHearts[n.id] = (acct.npcHearts[n.id] || 0) + 1;
                    acct.bag[n.gift] = (acct.bag[n.gift] || 0) + 1;
                    acct.totalNpcHelps += 1;
                    grantSkillXp('fellowship', 32);
                    playChime(587.33, 0.3);
                    if (acct.npcHearts[n.id] >= 5 && !acct.unlocked.includes(n.unlock_reward)) {{
                        acct.unlocked.push(n.unlock_reward);
                        showToast(`💖 5 ❤️ with ${{n.name}}! Unlocked ${{n.unlock_reward}} (+32 Fellowship XP)!`);
                    }} else {{
                        showToast(`🤝 Helped ${{n.name}} (${{used + 1}}/4)! +1 ❤️ (${{acct.npcHearts[n.id]}}) & +1x ${{n.gift}}`);
                    }}
                    saveAll();
                }}
            }}
            else if (incomingCmd.startsWith('npcreq|')) {{
                const n = neighbors.find(x => x.id === parts.at(1));
                if (lvl < n.lvl) showToast(`🔒 Requires Caretaker Level ${{n.lvl}} for ${{n.name}}!`);
                else if ((acct.bag[n.req_mat] || 0) < n.req_qty) showToast(`❌ Need ${{n.req_qty}}x ${{n.req_mat}} for ${{n.name}}!`);
                else {{
                    acct.bag[n.req_mat] -= n.req_qty;
                    acct.npcHearts[n.id] = (acct.npcHearts[n.id] || 0) + 2;
                    acct.currency += n.rew;
                    grantSkillXp('trading', Math.round(n.xp * 0.6));
                    grantSkillXp('fellowship', Math.round(n.xp * 0.6));
                    playChime(659.25, 0.35);
                    showToast(`🎁 Filled ${{n.name}}'s Request! +${{n.rew}} ${{currencyName}}, +2 ❤️ & Trading/Fellowship XP!`);
                    saveAll();
                }}
            }}
            else if (incomingCmd.startsWith('upg_speed|')) {{
                if (acct.speedUpgradeLvl >= 10) {{
                    showToast("⚡ Harvest Speed is already MAX Level 10!");
                }} else {{
                    const upgCost = (acct.speedUpgradeLvl + 1) * 40;
                    if (acct.currency < upgCost) {{
                        showToast(`⚡ Need ${{upgCost}} ${{currencyName}} for Speed Lv.${{acct.speedUpgradeLvl + 1}}!`);
                    }} else {{
                        acct.currency -= upgCost;
                        acct.speedUpgradeLvl += 1;
                        grantSkillXp('gardening', 40);
                        playChime(659.25, 0.3);
                        showToast(`⚡ Upgraded Harvest Speed to Lv.${{acct.speedUpgradeLvl}}/10 (-${{acct.speedUpgradeLvl * 8}}% Timer)!`);
                        saveAll();
                    }}
                }}
            }}
            else if (incomingCmd.startsWith('toggle_role|')) {{
                const roleId = parts.at(1);
                const roleObj = petRoles.find(r => r.id === roleId);
                const bondLvl = getSkillLevel(acct.skills.bonding || 0);
                if (bondLvl < roleObj.req_bond_lvl) {{
                    showToast(`🔒 Requires 🐾 Pet Bonding Level ${{roleObj.req_bond_lvl}}! Pet your animals first!`);
                }} else {{
                    acct.activeRoles[roleId] = !acct.activeRoles[roleId];
                    playChime(587.33, 0.25);
                    showToast(`${{roleObj.name}} is now ${{acct.activeRoles[roleId] ? '✅ ACTIVE' : '⏸️ PAUSED'}}!`);
                    saveAll();
                }}
            }}
            else if (incomingCmd.startsWith('claim_story|')) {{
                window.claimStory();
            }}
            else if (incomingCmd.startsWith('claim_daily|')) {{
                const did = parts.at(1);
                if (acct.dailyClaimed.includes(did)) showToast("✅ Already claimed today!");
                else if (did === 'd1' && acct.dailyTends >= 2) {{ acct.dailyClaimed.push('d1'); acct.xp += 55; acct.currency += 45; showToast("📅 Daily I Claimed! +55 XP & +45"); saveAll(); }}
                else if (did === 'd2' && lvl >= 5 && acct.dailyHarvests >= 3) {{ acct.dailyClaimed.push('d2'); acct.xp += 115; acct.currency += 95; showToast("📅 Daily II Claimed! +115 XP & +95"); saveAll(); }}
                else if (did === 'd3' && lvl >= 15 && acct.dailyPlaced >= 4) {{ acct.dailyClaimed.push('d3'); acct.xp += 240; acct.currency += 200; showToast("📅 Daily III Claimed! +240 XP & +200"); saveAll(); }}
                else showToast("🔒 Daily requirements not met yet!");
            }}
            else if (incomingCmd.startsWith('claim_weekly|')) {{
                const wid = parts.at(1);
                if (acct.weeklyClaimed.includes(wid)) showToast("✅ Weekly already claimed!");
                else if (wid === 'w1' && acct.totalHarvests >= 15) {{ acct.weeklyClaimed.push('w1'); acct.xp += 520; acct.currency += 450; showToast("🗓️ Weekly I Claimed! +520 XP & +450"); saveAll(); }}
                else if (wid === 'w2' && lvl >= 10 && acct.totalTends >= 12) {{ acct.weeklyClaimed.push('w2'); acct.xp += 420; acct.currency += 350; showToast("🗓️ Weekly II Claimed! +420 XP & +350"); saveAll(); }}
                else showToast("🔒 Weekly requirements not met yet!");
            }}
            else if (incomingCmd.startsWith('claim_monthly|')) {{
                const mid = parts.at(1);
                if (acct.monthlyClaimed.includes(mid)) showToast("✅ Monthly already claimed!");
                else if (mid === 'm1' && acct.totalTends >= 50) {{ acct.monthlyClaimed.push('m1'); acct.xp += 1800; acct.currency += 1500; showToast("🌙 Monthly I Claimed! +1,800 XP & +1,500"); saveAll(); }}
                else if (mid === 'm2' && lvl >= 15 && acct.totalHarvests >= 60) {{ acct.monthlyClaimed.push('m2'); acct.xp += 2400; acct.currency += 2000; showToast("🌙 Monthly II Claimed! +2,400 XP & +2,000"); saveAll(); }}
                else showToast("🔒 Monthly requirements not met yet!");
            }}
        }}
        const orbLayer = document.getElementById('orb-layer');

        function harvestSpecificOrb(it, idx, orbEl) {{
            it.lastHarvest = Date.now();
            const cat = catalog[it.label] ? catalog[it.label].cat : "Flora";
            const matDrop = getMatForItem(it.label, cat);

            const oldMast = getItemMasteryLevel(it.label);
            acct.mastery[it.label] = (acct.mastery[it.label] || 0) + 1;
            const newMast = getItemMasteryLevel(it.label);

            const dropQty = getHarvestOutputCount(it.label);
            const bonus = Math.max(4, Math.round(4 * getHarmony()));
            grantSkillXp('gardening', 18 + (newMast * 2));
            acct.currency += bonus;
            acct.dailyHarvests += 1;
            acct.totalHarvests += 1;
            acct.bag[matDrop] = (acct.bag[matDrop] || 0) + dropQty;

            playChime(783.99, 0.25);
            const mastNote = (newMast > oldMast) ? ` ⭐ ${{it.label}} Mastery Lv.${{newMast}}!` : ` (Mastery Lv.${{newMast}})`;
            showToast(`✨ +${{dropQty}}x ${{matDrop}}${{mastNote}}`);
            if (orbEl) orbEl.remove();
            saveAll();
        }}

        function checkTieredSparkles() {{
            const now = Date.now();
            const r = getPassiveRate();
            if (r > 0) {{
                acct.currency += r / 30;
                saveAll();
            }}

            plotItems.forEach((it, idx) => {{
                if (!it.lastHarvest) it.lastHarvest = now - 18000;
                const cooldownMs = getItemHarvestCooldownMs(it.label);
                const existingOrb = document.getElementById('orb-item-' + idx);
                if (!existingOrb && (now - it.lastHarvest) >= cooldownMs) {{
                    const cat = catalog[it.label] ? catalog[it.label].cat : "Flora";
                    const matDrop = getMatForItem(it.label, cat);
                    const orb = document.createElement('div');
                    orb.id = 'orb-item-' + idx;
                    orb.className = 'harvest-orb';
                    const showHand = (acct.tutStep === 6 && acct.totalHarvests === 0);
                    orb.innerHTML = showHand ? '✨<span class="tut-pointer" style="position:absolute;top:-26px;">👇</span>' : '✨';
                    orb.style.left = it.x + '%';
                    orb.style.top = Math.max(15, it.y - 6) + '%';
                    orb.style.pointerEvents = 'auto';
                    orb.title = `Ready! Click to harvest ${{matDrop}} (${{Math.round(cooldownMs/1000)}}s timer)`;
                    orb.addEventListener('pointerdown', (e) => {{
                        e.stopPropagation();
                        harvestSpecificOrb(it, idx, orb);
                    }});
                    orbLayer.appendChild(orb);
                }}
            }});
        }}

        setInterval(checkTieredSparkles, 2000);
        setInterval(() => {{
            const hasWildlife = plotItems.some(it => it.anim);
            if (!hasWildlife) return;

            if (acct.activeRoles.collector) {{
                const ripeOrbs = Array.from(orbLayer.children);
                if (ripeOrbs.length > 0) {{
                    const targetOrb = ripeOrbs[0];
                    const idx = parseInt(targetOrb.id.replace('orb-item-', ''));
                    if (!isNaN(idx) && plotItems[idx]) {{
                        harvestSpecificOrb(plotItems[idx], idx, targetOrb);
                    }}
                }}
            }}
        }}, 12000);

        setInterval(() => {{
            const hasWildlife = plotItems.some(it => it.anim);
            if (!hasWildlife || !acct.activeRoles.tender) return;
            const autoBonus = Math.max(4, Math.floor(getPassiveRate() / 3));
            grantSkillXp('gardening', 12);
            grantSkillXp('bonding', 10);
            acct.currency += autoBonus;
            acct.totalTends += 1;
            showToast(`🐾 Pet Auto-Tender tended your sanctuary! +${{autoBonus}} ${{currencyName}}`);
            saveAll();
        }}, 25000);

        setInterval(() => {{
            const hasWildlife = plotItems.some(it => it.anim);
            if (!hasWildlife || !acct.activeRoles.forager) return;
            const foundMat = ALL_MATS[Math.floor(Math.random() * ALL_MATS.length)];
            acct.bag[foundMat] = (acct.bag[foundMat] || 0) + 1;
            grantSkillXp('bonding', 14);
            showToast(`🎒 Pet Forager brought back +1x ${{foundMat}}!`);
            saveAll();
        }}, 35000);
        const garden = document.getElementById('garden');
        const layer = document.getElementById('sprite-layer');
        let draggingIdx = null;
        let movedDuringDrag = false;

        function spawnHeart(x, y) {{
            const h = document.createElement('div');
            h.className = 'float-heart';
            h.innerText = '❤️';
            h.style.left = x + '%';
            h.style.top = Math.max(12, y - 8) + '%';
            garden.appendChild(h);
            setTimeout(() => h.remove(), 1100);
        }}

        function render() {{
            layer.innerHTML = '';
            plotItems.forEach((it, idx) => {{
                const el = document.createElement('div');
                el.className = 'sprite' + (it.anim ? ' wildlife' : '');
                el.innerText = it.emoji;
                el.style.left = it.x + '%';
                el.style.top = it.y + '%';
                el.style.fontSize = it.size + 'px';
                el.style.zIndex = Math.round(it.y * 10);
                el.style.cursor = isDesignMode ? 'grab' : (it.anim ? 'pointer' : 'default');

                const itemMast = getItemMasteryLevel(it.label);
                const cdSec = Math.round(getItemHarvestCooldownMs(it.label) / 1000);
                if (it.anim) {{
                    el.title = `${{it.label}} • Bond Lvl ${{it.bond || 0}} • Mastery Lv.${{itemMast}} (${{cdSec}}s timer) — Click to pet!`;
                }} else {{
                    el.title = `${{it.label}} • Species Mastery Lv.${{itemMast}} • Harvest Timer: ${{cdSec}}s`;
                }}

                el.addEventListener('pointerdown', (e) => {{
                    e.stopPropagation();
                    if (!isDesignMode) {{
                        if (it.anim) {{
                            it.bond = Math.min(25, (it.bond || 0) + 1);
                            grantSkillXp('bonding', 24);
                            acct.currency += 3;
                            playChime(659.25, 0.2);
                            spawnHeart(it.x, it.y);
                            showToast(`🐾 Petted ${{it.label}}! Bond Lvl ${{it.bond}} (+24 Bonding XP & +${{it.bond}}/min rate)`);
                            saveAll();
                            render();
                        }}
                        return;
                    }}
                    draggingIdx = idx;
                    movedDuringDrag = false;
                    el.setPointerCapture(e.pointerId);
                }});

                el.addEventListener('pointermove', (e) => {{
                    if (!isDesignMode || draggingIdx !== idx) return;
                    movedDuringDrag = true;
                    const rect = garden.getBoundingClientRect();
                    it.x = Math.max(3, Math.min(97, Math.round(((e.clientX - rect.left) / rect.width) * 1000) / 10));
                    it.y = Math.max(15, Math.min(96, Math.round(((e.clientY - rect.top) / rect.height) * 1000) / 10));
                    el.style.left = it.x + '%';
                    el.style.top = it.y + '%';
                    el.style.zIndex = Math.round(it.y * 10);
                }});

                el.addEventListener('pointerup', () => {{
                    if (!isDesignMode) return;
                    if (draggingIdx === idx) {{
                        draggingIdx = null;
                        saveAll();
                        render();
                    }}
                }});

                if (isDesignMode) {{
                    el.addEventListener('dblclick', (e) => {{
                        e.stopPropagation();
                        plotItems.splice(idx, 1);
                        orbLayer.innerHTML = '';
                        saveAll();
                        render();
                    }});
                }}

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

        updateHUD();
        render();
    </script>
    '''
    components.html(interactive_canvas, height=685)

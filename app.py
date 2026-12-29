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

STORY_CHAPTERS = [
    (1, "Chapter I: The Awakening Glade", "Long ago, the twin sanctuaries of Mystic Rest fell into quiet slumber. As the new Caretaker, every seed you plant and stone you place rekindles the ancient Dewdrop and Herb springs."),
    (10, "Chapter II: Whispers in the Canopy", "Wildlife has begun returning to your sanctuaries! Monarch butterflies and hedgehogs carry seeds between the Enchanted Garden and the Old Keep."),
    (25, "Chapter III: The Alchemist's Pact", "You uncovered an old journal in the Misty Clearing: the Garden Druids and Keep Masons once worked together to build Wonder-Gardens fueled by Harmony."),
    (45, "Chapter IV: Lanternglow & Starlight", "At twilight, fireflies and forest wisps now gather around your lanterns and braziers, illuminating hidden ley-lines beneath the soil."),
    (65, "Chapter V: Echoes of the Astral Spire", "Rare mythical creatures—swans, dire wolves, and celestial stags—have chosen your sanctuary as their permanent home."),
    (85, "Chapter VI: Sovereign of the Twin Realms", "Your sanctuaries are whispered about across distant lands. Even baby wyverns and phoenixes nest safely among your masterwork architecture."),
    (100, "Chapter VII: Master of Mystic Rest (Lvl 100)", "You have restored Mystic Rest to its legendary Golden Age! Both realms pulse with eternal harmony, peace, and boundless life.")
]
THEMES = {
    "🌿 Enchanted Garden": {
        "save_key": "mystic_rest_v4_garden",
        "currency": "Dewdrops 💧",
        "starter_unlocked": ["🌻 Sunflower", "🌿 Lush Fern", "🧱 Brick Pile", "🦋 Monarch Butterfly"],
        "starter_items": [
            {"label": "🌻 Sunflower", "emoji": "🌻", "size": 44, "x": 28, "y": 62, "anim": False},
            {"label": "🦋 Monarch Butterfly", "emoji": "🦋", "size": 26, "x": 58, "y": 38, "anim": True}
        ],
        "backdrops": ["New England Autumn Woods", "Sunny Meadow", "Twilight Firefly Glade"],
        "items": {
            "Flora": {
                "🌻 Sunflower": (44, 1, 0, 2), "🌿 Lush Fern": (36, 1, 0, 2), "🌹 Rose Bush": (40, 2, 35, 4),
                "🌷 Tulip Patch": (34, 4, 65, 6), "🌼 Daisy Cluster": (32, 7, 110, 9), "🎃 Autumn Pumpkin": (34, 10, 160, 12),
                "🍄 Fairy Ring": (36, 15, 240, 16), "🌺 Hibiscus Shrub": (42, 20, 340, 22), "🌸 Cherry Blossom": (68, 28, 500, 30),
                "🎋 Bamboo Grove": (58, 36, 720, 40), "🌳 Weeping Willow": (76, 45, 1000, 55), "🪷 Crystal Lotus": (44, 55, 1400, 72),
                "🌲 Giant Sequoia": (88, 70, 2000, 95), "🌴 Sunlit Palm": (72, 85, 2800, 125), "🌳✨ Golden World Tree": (96, 100, 4000, 175)
            },
            "Props": {
                "🧱 Brick Pile": (32, 1, 0, 2), "🪵 Picket Fence": (38, 2, 30, 4), "🪨 Mossy Boulder": (40, 4, 60, 6),
                "🪴 Terracotta Planter": (34, 7, 105, 9), "🛁 Birdbath": (42, 10, 155, 12), "🪧 Wooden Signpost": (38, 15, 230, 16),
                "🪑 Garden Bench": (46, 20, 330, 22), "🏮 Stone Lantern": (40, 28, 480, 30), "🌉 Arch Footbridge": (64, 36, 700, 40),
                "⛲ Marble Fountain": (60, 45, 980, 55), "🕰️ Mossy Sundial": (44, 55, 1380, 72), "🏛️ Sun Gazebo": (78, 70, 1950, 95),
                "⛩️ Spirit Torii Gate": (82, 85, 2750, 125), "🔭 Astral Observatory": (88, 100, 3900, 175)
            },
            "Wildlife": {
                "🦋 Monarch Butterfly": (26, 1, 0, 3), "🐸 Garden Frog": (24, 2, 40, 5), "🐝 Honeybee": (22, 4, 75, 7),
                "🐞 Lucky Ladybug": (20, 7, 120, 10), "🐦 Songbird": (26, 10, 175, 14), "🐿️ Red Squirrel": (26, 15, 260, 18),
                "🐇 Meadow Rabbit": (28, 20, 370, 24), "🦆 Pond Duck": (30, 28, 540, 33), "✨ Firefly": (22, 36, 780, 45),
                "🦊 Woodland Fox": (36, 45, 1100, 60), "🦢 White Swan": (40, 55, 1550, 80), "🦚 Emerald Peacock": (44, 70, 2200, 105),
                "🦌 Forest Spirit Deer": (48, 85, 3100, 140), "🐦‍🔥 Celestial Phoenix": (54, 100, 4500, 200)
            }
        }
    },
    "🏰 Medieval Courtyard": {
        "save_key": "mystic_rest_v4_medieval",
        "currency": "Herbs 🌿",
        "starter_unlocked": ["🌱 Herb Spiral", "🌾 Moonlit Wheat", "🛢️ Oak Barrel", "🦔 Hedgehog"],
        "starter_items": [
            {"label": "🌱 Herb Spiral", "emoji": "🌱", "size": 42, "x": 32, "y": 64, "anim": False},
            {"label": "🦔 Hedgehog", "emoji": "🦔", "size": 24, "x": 62, "y": 72, "anim": True}
        ],
        "backdrops": ["Castle Stone Cloister", "Misty Apothecary Clearing", "Moonlit Ruins"],
        "items": {
            "Flora": {
                "🌱 Herb Spiral": (42, 1, 0, 2), "🌾 Moonlit Wheat": (38, 1, 0, 2), "🍄 Toadstool Ring": (32, 2, 35, 4),
                "🪻 Wild Lavender": (36, 4, 65, 6), "🌿 Sage & Rosemary": (34, 7, 110, 9), "🥀 Thorny Briar": (36, 10, 160, 12),
                "🎃 Harvest Gourd": (34, 15, 240, 16), "🌿 Mandrake Root": (36, 20, 340, 22), "🌲 Whispering Pine": (70, 28, 500, 30),
                "🍇 Royal Vineyard": (52, 36, 720, 40), "🌳 Ancient Oak": (78, 45, 1000, 55), "🌺 Moonflower": (42, 55, 1400, 72),
                "🌳 Eldertree": (86, 70, 2000, 95), "🔮 Mana Crystal Bush": (52, 85, 2800, 125), "🌳✨ Starlight Yggdrasil": (96, 100, 4000, 175)
            },
            "Props": {
                "🛢️ Oak Barrel": (34, 1, 0, 2), "🔥 Iron Brazier": (40, 2, 30, 4), "🪵 Chopping Block": (36, 4, 60, 6),
                "🕯️ Candelabra": (36, 7, 105, 9), "⚒️ Blacksmith Anvil": (40, 10, 155, 12), "🛡️ Knight Banner": (48, 15, 230, 16),
                "🧪 Alchemy Table": (50, 20, 330, 22), "🗿 Mossy Statue": (52, 28, 480, 30), "📜 Scholar Lectern": (44, 36, 700, 40),
                "⛲ Stone Well": (58, 45, 980, 55), "⚗️ Grand Cauldron": (54, 55, 1380, 72), "🔮 Runic Obelisk": (70, 70, 1950, 95),
                "🏰 Watchtower Keep": (84, 85, 2750, 125), "👑 Arcane Citadel": (92, 100, 3900, 175)
            },
            "Wildlife": {
                "🦔 Hedgehog": (24, 1, 0, 3), "🐦‍⬛ Black Raven": (28, 2, 40, 5), "🦇 Cave Bat": (26, 4, 75, 7),
                "🐀 Cloister Mouse": (22, 7, 120, 10), "🐈‍⬛ Courtyard Cat": (28, 10, 175, 14), "🦡 Badger": (30, 15, 260, 18),
                "🦉 Barn Owl": (30, 20, 370, 24), "🐗 Wild Boar": (36, 28, 540, 33), "🔮 Forest Wisp": (24, 36, 780, 45),
                "🦅 Royal Falcon": (36, 45, 1100, 60), "🐺 Dire Wolf": (42, 55, 1550, 80), "🦄 Silver Unicorn": (48, 70, 2200, 105),
                "🦁 Stone Griffin": (50, 85, 3100, 140), "🐉 Ancient Dragon": (56, 100, 4500, 200)
            }
        }
    }
}
top_l, top_mid, top_r = st.columns([1.4, 0.8, 1.3])
with top_l:
    st.title("🌿 Mystic Rest")
with top_mid:
    st.write("")
    design_mode = st.toggle("🛠️ Design Mode", value=False, help="Toggle ON to edit backdrops, place items, and browse the Level 1–100 Shop!")
with top_r:
    active_theme_name = st.radio("World Profile (Separate Saves)", list(THEMES.keys()), horizontal=True)

theme = THEMES[active_theme_name]
currency_label = theme["currency"]
save_key = theme["save_key"]

bg_state_key = f"backdrop_{save_key}"
if bg_state_key not in st.session_state or st.session_state[bg_state_key] not in theme["backdrops"]:
    st.session_state[bg_state_key] = theme["backdrops"][0]

catalog_flat = {}
for cat_name, cat_items in theme["items"].items():
    for item_label, stats in cat_items.items():
        catalog_flat[item_label] = {
            "emoji": item_label.split(" ")[0], "size": stats[0],
            "req_lvl": stats[1], "cost": stats[2], "rate": stats[3],
            "cat": cat_name, "anim": (cat_name == "Wildlife")
        }

if "action_cmd" not in st.session_state:
    st.session_state.action_cmd = ""

selected_item = list(theme["items"]["Flora"].keys())[0]
active_size = catalog_flat[selected_item]["size"]

if design_mode:
    left_col, right_col = st.columns([1.2, 2.3])
    with left_col:
        tab_build, tab_shop, tab_story = st.tabs(["🎨 Palette", "🏪 Shop (Lvl 1–100)", "📖 Story"])

        with tab_build:
            st.session_state[bg_state_key] = st.selectbox(
                "Scenic Backdrop", theme["backdrops"],
                index=theme["backdrops"].index(st.session_state[bg_state_key])
            )
            category = st.radio("Category", ["Flora", "Props", "Wildlife"], horizontal=True)
            selected_item = st.selectbox("Select Item", list(theme["items"][category].keys()))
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
            lvl_filter = st.selectbox("Filter Tier", ["All Levels (1–100)", "Early (Lvl 1–15)", "Mid (Lvl 20–45)", "Master (Lvl 55–100)"])
            for cat_name, cat_items in theme["items"].items():
                st.markdown(f"**{cat_name}**")
                for item_label, stats in cat_items.items():
                    req_lvl, cost, rate = stats[1], stats[2], stats[3]
                    if lvl_filter == "Early (Lvl 1–15)" and req_lvl > 15: continue
                    if lvl_filter == "Mid (Lvl 20–45)" and (req_lvl < 20 or req_lvl > 45): continue
                    if lvl_filter == "Master (Lvl 55–100)" and req_lvl < 55: continue
                    if cost == 0:
                        st.write(f"✅ {item_label} — *Starter* (+{rate}/min)")
                    else:
                        if st.button(f"🔓 {item_label} (Lvl {req_lvl} • {cost:,} {currency_label} • +{rate}/min)", key=f"buy_{save_key}_{item_label}", use_container_width=True):
                            st.session_state.action_cmd = f"buy|{item_label}|{time.time()}"

        with tab_story:
            st.markdown("### 📖 Chronicles of Mystic Rest")
            for req_l, title, body in STORY_CHAPTERS:
                with st.expander(f"Lvl {req_l}: {title}", expanded=(req_l == 1)):
                    st.write(body)
else:
    right_col = st.container()
with right_col:
    backdrop_name = st.session_state[bg_state_key]
    bg_svg = BACKDROP_SVGS[backdrop_name]
    cmd = st.session_state.action_cmd
    catalog_json = json.dumps(catalog_flat)
    starter_unlocked_json = json.dumps(theme["starter_unlocked"])
    starter_items_json = json.dumps(theme["starter_items"])
    is_design_js = "true" if design_mode else "false"
    hud_hint = f"Active: <b>{selected_item}</b> (Click ground to place • Drag to move)" if design_mode else "<b>Sanctuary View</b> (Click ✨ sparkles to harvest • Toggle <b>🛠️ Design Mode</b> to edit)"

    interactive_canvas = f'''
    <style>
        @keyframes flutter {{ 0%, 100% {{ transform: translate(-50%, -85%) translateY(0px) rotate(-4deg); }} 50% {{ transform: translate(-50%, -85%) translateY(-8px) rotate(4deg); }} }}
        @keyframes pulseGlow {{ 0%, 100% {{ transform: translate(-50%, -50%) scale(1); }} 50% {{ transform: translate(-50%, -50%) scale(1.25); }} }}
        .sprite {{ position: absolute; transform: translate(-50%, -85%); cursor: grab; user-select: none; touch-action: none; filter: drop-shadow(0px 6px 4px rgba(0,0,0,0.4)); }}
        .wildlife {{ animation: flutter 2.8s ease-in-out infinite; }}
        .harvest-orb {{ position: absolute; transform: translate(-50%, -50%); background: radial-gradient(circle, #fff9db 0%, #f1c40f 60%, transparent 100%); border-radius: 50%; width: 28px; height: 28px; display: flex; align-items: center; justify-content: center; font-size: 15px; cursor: pointer; z-index: 9998; box-shadow: 0 0 12px #f1c40f; animation: pulseGlow 1.4s ease-in-out infinite; }}
        .hud-bar {{ display: flex; justify-content: space-between; align-items: center; background: #1e272e; color: white; padding: 10px 16px; border-radius: 12px 12px 0 0; font-family: sans-serif; font-size: 14px; }}
        .daily-bar {{ display: flex; gap: 8px; flex-wrap: wrap; background: #2f3640; color: #f5f6fa; padding: 8px 14px; border-radius: 0 0 12px 12px; font-family: sans-serif; font-size: 12px; margin-bottom: 10px; border-top: 1px solid #353b48; }}
        .d-card {{ flex: 1; min-width: 180px; background: #1e272e; padding: 6px 10px; border-radius: 8px; border: 1px solid #485460; display: flex; justify-content: space-between; align-items: center; }}
        .claim-btn {{ background: #f1c40f; color: #1e272e; border: none; border-radius: 6px; padding: 3px 8px; font-weight: bold; cursor: pointer; font-size: 11px; }}
        .tend-btn {{ background: #2ecc71; color: #1e272e; border: none; border-radius: 8px; padding: 4px 12px; font-weight: bold; cursor: pointer; }}
        .xp-pill {{ background: #2ecc71; color: #1e272e; font-weight: bold; padding: 3px 10px; border-radius: 12px; }}
        .cur-pill {{ background: #3498db; color: white; font-weight: bold; padding: 3px 10px; border-radius: 12px; }}
        .harm-pill {{ background: #9b59b6; color: white; font-weight: bold; padding: 3px 8px; border-radius: 10px; font-size: 12px; margin-left: 6px; }}
        .toast {{ position: absolute; bottom: 16px; left: 50%; transform: translateX(-50%); background: rgba(0,0,0,0.88); color: #f1c40f; padding: 8px 18px; border-radius: 20px; font-family: sans-serif; font-size: 13px; font-weight: bold; z-index: 9999; pointer-events: none; transition: opacity 0.4s; opacity: 0; }}
    </style>

    <div class="hud-bar">
        <div><span class="xp-pill" id="lvl-display">Level 1</span> <span id="xp-display" style="margin-left:8px;color:#d2dae2;">0 / 100 XP</span> <span class="harm-pill" id="harm-display">Harmony: 1.0x</span></div>
        <div><button class="tend-btn" onclick="quickTend()">✨ Tend</button> <span class="cur-pill" id="cur-display" style="margin-left:8px;">50 {currency_label}</span> <span id="rate-display" style="margin-left:6px;font-size:12px;color:#808e9b;">(+0/min)</span></div>
    </div>
    <div class="daily-bar" id="daily-bar"></div>

    <div id="garden" style="position:relative;width:100%;height:480px;border-radius:16px;border:3px solid #2f3640;overflow:hidden;cursor:{'crosshair' if design_mode else 'default'};">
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
        const activeLabel = "{selected_item}";
        const activeSize = {active_size};
        const currencyName = "{currency_label}";
        const incomingCmd = "{cmd}";
        const isDesignMode = {is_design_js};
        const todayStr = new Date().toDateString();

        const defaultState = {{ xp: 0, currency: 50, dailyDate: todayStr, dailyTends: 0, dailyHarvests: 0, dailyPlaced: 0, dailyClaimed: [], unlocked: {starter_unlocked_json}, items: {starter_items_json} }};
        let raw = localStorage.getItem(SAVE_KEY);
        let state = raw ? JSON.parse(raw) : defaultState;
        if (state.dailyDate !== todayStr) {{ state.dailyDate = todayStr; state.dailyTends = 0; state.dailyHarvests = 0; state.dailyPlaced = 0; state.dailyClaimed = []; }}

        function getLevel(xp) {{ return Math.min(100, Math.floor(xp / 100) + 1); }}
        function getHarmony() {{
            let c = {{ Flora: 0, Props: 0, Wildlife: 0 }};
            state.items.forEach(it => {{ if (catalog[it.label]) c[catalog[it.label].cat]++; }});
            return (c.Flora > 0 && c.Props > 0 && c.Wildlife > 0) ? 1.5 : 1.0;
        }}
        function getPassiveRate() {{
            const base = state.items.reduce((acc, it) => acc + (catalog[it.label] ? catalog[it.label].rate : 2), 0);
            return Math.round(base * getHarmony());
        }}
        function showToast(msg) {{ const t = document.getElementById('toast'); t.innerText = msg; t.style.opacity = '1'; setTimeout(() => {{ t.style.opacity = '0'; }}, 2600); }}

        function getDailies(lvl) {{
            return [
                {{ id: "t1", tier: "Tier I (Lvl 1+)", desc: "Tend 2x (" + Math.min(2, state.dailyTends) + "/2)", done: state.dailyTends >= 2, req: 1, xp: 40, rew: 35 }},
                {{ id: "t2", tier: "Tier II (Lvl 10+)", desc: "Harvest 3 ✨ (" + Math.min(3, state.dailyHarvests) + "/3)", done: state.dailyHarvests >= 3 && lvl >= 10, req: 10, xp: 110, rew: 95 }},
                {{ id: "t3", tier: "Tier III (Lvl 25+)", desc: "Place 4 items (" + Math.min(4, state.dailyPlaced) + "/4)", done: state.dailyPlaced >= 4 && lvl >= 25, req: 25, xp: 250, rew: 220 }}
            ];
        }}

        window.claimDaily = function(id, xp, rew) {{
            if (state.dailyClaimed.includes(id)) return;
            state.dailyClaimed.push(id); state.xp += xp; state.currency += rew;
            showToast("📅 Daily Complete! +" + xp + " XP & +" + rew + " " + currencyName);
            saveState();
        }};

        function updateHUD() {{
            const lvl = getLevel(state.xp);
            document.getElementById('lvl-display').innerText = 'Level ' + lvl + (lvl === 100 ? ' (MAX)' : '');
            document.getElementById('xp-display').innerText = state.xp + ' / ' + (lvl * 100) + ' XP';
            document.getElementById('harm-display').innerText = 'Harmony: ' + getHarmony().toFixed(1) + 'x';
            document.getElementById('cur-display').innerText = Math.floor(state.currency).toLocaleString() + ' ' + currencyName;
            document.getElementById('rate-display').innerText = '(+' + getPassiveRate() + '/min)';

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
            state.xp += 15; state.currency += b; state.dailyTends += 1;
            showToast('✨ Tended! +15 XP & +' + b + ' ' + currencyName);
            saveState();
        }};

        function saveState() {{ localStorage.setItem(SAVE_KEY, JSON.stringify(state)); updateHUD(); }}

        function tryPlaceItem(x, y) {{
            if (!isDesignMode) return;
            const info = catalog[activeLabel];
            if (!state.unlocked.includes(activeLabel)) {{ showToast('🔒 Locked! Unlock ' + activeLabel + ' in 🏪 Shop (Lvl ' + info.req_lvl + ')'); return; }}
            state.items.push({{ label: activeLabel, emoji: info.emoji, size: activeSize, x: x, y: y, anim: info.anim }});
            state.xp += 10; state.currency += 2; state.dailyPlaced += 1;
            saveState(); render();
        }}

        if (incomingCmd && localStorage.getItem(CMD_KEY) !== incomingCmd) {{
            localStorage.setItem(CMD_KEY, incomingCmd);
            if (incomingCmd.startsWith('drop_')) tryPlaceItem(50, 68);
            else if (incomingCmd.startsWith('tend_')) window.quickTend();
            else if (incomingCmd.startsWith('undo_')) {{ state.items.pop(); saveState(); }}
            else if (incomingCmd.startsWith('clear_')) {{ state.items = []; saveState(); }}
            else if (incomingCmd.startsWith('buy|')) {{
                const parts = incomingCmd.split('|');
                const buyLabel = parts[1];
                const info = catalog[buyLabel];
                const lvl = getLevel(state.xp);
                if (state.unlocked.includes(buyLabel)) showToast('✅ Already unlocked ' + buyLabel + '!');
                else if (lvl < info.req_lvl) showToast('⭐ Requires Level ' + info.req_lvl + ' (You are Level ' + lvl + ')');
                else if (state.currency < info.cost) showToast('💧 Need ' + info.cost + ' ' + currencyName + '!');
                else {{ state.currency -= info.cost; state.unlocked.push(buyLabel); state.xp += 30; showToast('🎉 Unlocked ' + buyLabel + '! (+30 XP)'); saveState(); }}
            }}
        }}

        const orbLayer = document.getElementById('orb-layer');
        setInterval(() => {{
            const r = getPassiveRate();
            if (r > 0) {{ state.currency += r / 10; saveState(); }}
            if (state.items.length > 0 && orbLayer.children.length < 4) {{
                const pick = state.items[Math.floor(Math.random() * state.items.length)];
                const orb = document.createElement('div');
                orb.className = 'harvest-orb'; orb.innerText = '✨';
                orb.style.left = pick.x + '%'; orb.style.top = Math.max(15, pick.y - 6) + '%'; orb.style.pointerEvents = 'auto';
                orb.addEventListener('pointerdown', (e) => {{
                    e.stopPropagation();
                    const bonus = Math.max(4, Math.round(4 * getHarmony()));
                    state.xp += 8; state.currency += bonus; state.dailyHarvests += 1;
                    showToast('✨ Harvested! +8 XP & +' + bonus + ' ' + currencyName);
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
    components.html(interactive_canvas, height=585)

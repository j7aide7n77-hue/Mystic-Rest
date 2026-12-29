import time
import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Mystic Rest", page_icon="🌿", layout="wide")

BACKDROP_SVGS = {
    "New England Autumn Woods": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="autSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#d35400"/><stop offset="55%" stop-color="#f39c12"/><stop offset="100%" stop-color="#fcf3cf"/>
                </linearGradient>
                <radialGradient id="sunGlow" cx="78%" cy="18%" r="35%">
                    <stop offset="0%" stop-color="#fff9db" stop-opacity="0.9"/><stop offset="100%" stop-color="#f39c12" stop-opacity="0"/>
                </radialGradient>
            </defs>
            <rect width="800" height="245" fill="url(#autSky)"/>
            <rect width="800" height="245" fill="url(#sunGlow)"/>
            <path d="M0,205 Q160,135 360,185 T800,155 L800,245 L0,245 Z" fill="#a04000" opacity="0.45"/>
            <g opacity="0.92">
                <circle cx="30" cy="175" r="55" fill="#922b21"/><circle cx="95" cy="160" r="62" fill="#d35400"/>
                <circle cx="170" cy="180" r="50" fill="#e67e22"/><circle cx="245" cy="155" r="65" fill="#b03a2e"/>
                <circle cx="325" cy="178" r="52" fill="#d68910"/><circle cx="485" cy="175" r="55" fill="#922b21"/>
                <circle cx="565" cy="160" r="65" fill="#d35400"/><circle cx="650" cy="178" r="54" fill="#e67e22"/>
                <circle cx="730" cy="162" r="62" fill="#a04000"/><circle cx="790" cy="180" r="50" fill="#d68910"/>
            </g>
            <g fill="#fdfefe">
                <rect x="60" y="165" width="9" height="65"/><rect x="145" y="160" width="10" height="70"/>
                <rect x="235" y="165" width="8" height="65"/><rect x="535" y="162" width="9" height="68"/>
                <rect x="625" y="168" width="8" height="62"/><rect x="715" y="158" width="10" height="72"/>
            </g>
            <rect y="225" width="800" height="255" fill="#5d8a3c"/>
            <path d="M0,255 Q260,215 530,260 T800,235 L800,480 L0,480 Z" fill="#4a752c"/>
            <path d="M0,310 Q220,285 410,305 T800,290 L800,328 Q600,342 410,322 T0,330 Z" fill="#3498db" opacity="0.75"/>
            <rect x="365" y="282" width="85" height="52" rx="6" fill="#8d6e63" stroke="#5d4037" stroke-width="3"/>
            <path d="M350,480 Q385,395 405,334 L425,334 Q445,395 485,480 Z" fill="#b89f7d" opacity="0.85"/>
        </svg>''',
    "Sunny Meadow": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="sunSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#2980b9"/><stop offset="50%" stop-color="#48dbfb"/><stop offset="100%" stop-color="#dff9fb"/>
                </linearGradient>
            </defs>
            <rect width="800" height="240" fill="url(#sunSky)"/>
            <circle cx="105" cy="65" r="36" fill="#ffeaa7"/>
            <g fill="#ffffff" opacity="0.92">
                <circle cx="230" cy="65" r="24"/><circle cx="258" cy="58" r="32"/><circle cx="288" cy="66" r="22"/>
                <circle cx="560" cy="55" r="22"/><circle cx="588" cy="48" r="30"/><circle cx="618" cy="56" r="20"/>
            </g>
            <path d="M0,210 L140,125 L290,210 L460,115 L640,210 L800,135 L800,240 L0,240 Z" fill="#82ccdd" opacity="0.55"/>
            <path d="M0,215 Q190,145 400,205 T800,170 L800,245 L0,245 Z" fill="#7bed9f"/>
            <rect x="195" y="162" width="48" height="32" fill="#f5f6fa" stroke="#dcdde1" stroke-width="2"/>
            <polygon points="188,162 219,138 250,162" fill="#e55039"/>
            <rect y="225" width="800" height="255" fill="#2ed573"/>
            <path d="M0,260 Q250,220 520,265 T800,240 L800,480 L0,480 Z" fill="#26af61"/>
            <ellipse cx="625" cy="365" rx="105" ry="42" fill="#48dbfb" stroke="#95a5a6" stroke-width="6"/>
            <ellipse cx="595" cy="362" rx="15" ry="6" fill="#2ecc71"/><ellipse cx="658" cy="372" rx="13" ry="5" fill="#2ecc71"/>
        </svg>''',
    "Twilight Firefly Glade": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="twiSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#060c1f"/><stop offset="55%" stop-color="#1e3799"/><stop offset="100%" stop-color="#4a69bd"/>
                </linearGradient>
            </defs>
            <rect width="800" height="240" fill="url(#twiSky)"/>
            <circle cx="660" cy="65" r="30" fill="#f6e58d"/>
            <g fill="#ffffff" opacity="0.85">
                <circle cx="95" cy="40" r="2"/><circle cx="185" cy="80" r="1.5"/><circle cx="290" cy="35" r="2.5"/><circle cx="410" cy="65" r="2"/>
            </g>
            <path d="M0,235 L55,130 L110,235 L165,115 L220,235 L275,140 L325,235 L485,235 L540,120 L595,235 L650,135 L705,235 L760,125 L800,235 Z" fill="#0c1836"/>
            <rect y="225" width="800" height="255" fill="#18222b"/>
            <path d="M0,255 Q300,225 580,260 T800,245 L800,480 L0,480 Z" fill="#212f3b"/>
            <g fill="#f9ca24">
                <circle cx="160" cy="275" r="4"/><circle cx="310" cy="245" r="3.5"/><circle cx="470" cy="290" r="4.5"/><circle cx="620" cy="260" r="4"/>
            </g>
        </svg>''',
    "Castle Stone Cloister": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="casSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#60a3bc"/><stop offset="100%" stop-color="#dff9fb"/>
                </linearGradient>
            </defs>
            <rect width="800" height="235" fill="url(#casSky)"/>
            <rect x="20" y="45" width="75" height="190" fill="#636e72"/><polygon points="12,45 57,10 102,45" fill="#b33939"/>
            <rect x="705" y="45" width="75" height="190" fill="#636e72"/><polygon points="698,45 743,10 788,45" fill="#b33939"/>
            <rect x="95" y="95" width="610" height="140" fill="#7f8fa6"/>
            <path d="M95,95 L95,70 L130,70 L130,95 L170,95 L170,70 L205,70 L205,95 L245,95 L245,70 L280,70 L280,95 L520,95 L520,70 L555,70 L555,95 L595,95 L595,70 L630,70 L630,95 L670,95 L670,70 L705,70 L705,95 Z" fill="#57606f"/>
            <rect x="335" y="115" width="130" height="120" rx="65" fill="#1e272e" stroke="#57606f" stroke-width="7"/>
            <polygon points="275,110 305,110 305,175 290,162 275,175" fill="#b33939"/>
            <polygon points="495,110 525,110 525,175 510,162 495,175" fill="#b33939"/>
            <rect y="225" width="800" height="255" fill="#4a6b48"/>
            <path d="M335,480 L360,235 L440,235 L465,480 Z" fill="#a4b0be"/>
            <path d="M0,335 L800,335 L800,375 L0,375 Z" fill="#95a5a6" opacity="0.85"/>
        </svg>''',
    "Misty Apothecary Clearing": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="235" fill="#829ab1"/>
            <path d="M0,210 Q180,115 390,185 T800,145 L800,235 L0,235 Z" fill="#486581" opacity="0.7"/>
            <ellipse cx="210" cy="212" rx="220" ry="24" fill="#f0f4f8" opacity="0.5"/>
            <ellipse cx="600" cy="202" rx="240" ry="26" fill="#f0f4f8" opacity="0.5"/>
            <rect y="225" width="800" height="255" fill="#486b44"/>
            <path d="M0,265 Q260,230 550,270 T800,245 L800,480 L0,480 Z" fill="#385735"/>
            <ellipse cx="400" cy="365" rx="185" ry="66" fill="#53784e" stroke="#9fb3c8" stroke-width="6" stroke-dasharray="16,10"/>
            <rect x="635" y="212" width="85" height="32" rx="3" fill="#6e472b"/>
            <circle cx="655" cy="205" r="6" fill="#9b59b6"/><circle cx="678" cy="205" r="6" fill="#2ecc71"/><circle cx="700" cy="205" r="6" fill="#3498db"/>
        </svg>''',
    "Moonlit Ruins": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="235" fill="#090726"/>
            <circle cx="150" cy="68" r="38" fill="#dff9fb" opacity="0.9"/>
            <rect x="95" y="115" width="34" height="120" fill="#535c68"/><rect x="175" y="135" width="34" height="100" fill="#535c68"/>
            <rect x="88" y="102" width="130" height="18" fill="#718093"/>
            <rect x="615" y="125" width="36" height="110" fill="#535c68"/><rect x="680" y="155" width="32" height="80" fill="#535c68"/>
            <path d="M102,120 Q130,165 112,215 M182,140 Q165,180 185,220" stroke="#2ecc71" stroke-width="4" fill="none" opacity="0.75"/>
            <rect y="225" width="800" height="255" fill="#1e272e"/>
            <path d="M0,260 Q320,230 600,265 T800,245 L800,480 L0,480 Z" fill="#182026"/>
        </svg>'''
}

THEMES = {
    "🌿 Enchanted Garden": {
        "save_key": "mystic_rest_profile_garden",
        "currency": "Dewdrops 💧",
        "starter_unlocked": ["🌻 Sunflower", "🌿 Lush Fern", "🧱 Brick Pile", "🦋 Monarch Butterfly"],
        "starter_items": [
            {"label": "🌻 Sunflower", "emoji": "🌻", "size": 44, "x": 28, "y": 62, "anim": False},
            {"label": "🦋 Monarch Butterfly", "emoji": "🦋", "size": 26, "x": 58, "y": 38, "anim": True}
        ],
        "backdrops": ["New England Autumn Woods", "Sunny Meadow", "Twilight Firefly Glade"],
        "items": {
            "Flora": {
                "🌻 Sunflower": (44, 1, 0, 2),
                "🌿 Lush Fern": (36, 1, 0, 2),
                "🌹 Rose Bush": (40, 2, 40, 4),
                "🎃 Autumn Pumpkin": (30, 3, 80, 6),
                "🌳 Weeping Willow": (74, 4, 150, 10)
            },
            "Props": {
                "🧱 Brick Pile": (32, 1, 0, 2),
                "🪵 Picket Fence": (38, 2, 35, 4),
                "🛁 Birdbath": (42, 3, 75, 6),
                "🪑 Garden Bench": (46, 3, 90, 7),
                "🏮 Stone Lantern": (38, 4, 140, 10)
            },
            "Wildlife": {
                "🦋 Monarch Butterfly": (26, 1, 0, 3),
                "🐸 Garden Frog": (24, 2, 50, 5),
                "🐦 Songbird": (26, 3, 95, 8),
                "✨ Firefly": (22, 5, 200, 15)
            }
        }
    },
    "🏰 Medieval Courtyard": {
        "save_key": "mystic_rest_profile_medieval",
        "currency": "Herbs 🌿",
        "starter_unlocked": ["🌱 Herb Spiral", "🌾 Moonlit Wheat", "🛢️ Oak Barrel", "🦔 Hedgehog"],
        "starter_items": [
            {"label": "🌱 Herb Spiral", "emoji": "🌱", "size": 42, "x": 32, "y": 64, "anim": False},
            {"label": "🦔 Hedgehog", "emoji": "🦔", "size": 24, "x": 62, "y": 72, "anim": True}
        ],
        "backdrops": ["Castle Stone Cloister", "Misty Apothecary Clearing", "Moonlit Ruins"],
        "items": {
            "Flora": {
                "🌱 Herb Spiral": (42, 1, 0, 2),
                "🌾 Moonlit Wheat": (38, 1, 0, 2),
                "🍄 Toadstool Ring": (32, 2, 45, 4),
                "🥀 Thorny Briar": (36, 3, 85, 6),
                "🌲 Ancient Oak": (76, 4, 160, 10)
            },
            "Props": {
                "🛢️ Oak Barrel": (34, 1, 0, 2),
                "🔥 Iron Brazier": (40, 2, 55, 5),
                "⚒️ Blacksmith Anvil": (38, 3, 90, 7),
                "🗿 Mossy Statue": (50, 4, 135, 9),
                "⛲ Stone Well": (56, 5, 220, 15)
            },
            "Wildlife": {
                "🦔 Hedgehog": (24, 1, 0, 3),
                "🐦‍⬛ Black Raven": (28, 2, 60, 5),
                "🐈‍⬛ Courtyard Cat": (28, 3, 100, 8),
                "🔮 Forest Wisp": (24, 5, 210, 15)
            }
        }
    }
}
top_l, top_r = st.columns([1.8, 1.2])
with top_l:
    st.title("🌿 Mystic Rest")
with top_r:
    active_theme_name = st.radio("Active World Profile (Separate Saves)", list(THEMES.keys()), horizontal=True)

theme = THEMES[active_theme_name]
currency_label = theme["currency"]
save_key = theme["save_key"]

catalog_flat = {}
for cat_name, cat_items in theme["items"].items():
    for item_label, stats in cat_items.items():
        catalog_flat[item_label] = {
            "emoji": item_label.split(" ")[0], "size": stats[0],
            "req_lvl": stats[1], "cost": stats[2], "rate": stats[3],
            "anim": (cat_name == "Wildlife")
        }

left_col, right_col = st.columns([1.15, 2.35])

with left_col:
    tab_build, tab_shop, tab_guide = st.tabs(["🎨 Palette", "🏪 Shop", "📜 Guide"])

    with tab_build:
        backdrop_name = st.selectbox("Scenic Backdrop", theme["backdrops"])
        category = st.radio("Category", ["Flora", "Props", "Wildlife"], horizontal=True)
        selected_item = st.selectbox("Select Item", list(theme["items"][category].keys()))
        scale = st.slider("Item Size", 0.6, 1.8, 1.0, 0.1)

        item_stats = catalog_flat[selected_item]
        active_size = int(item_stats["size"] * scale)

        if "action_cmd" not in st.session_state:
            st.session_state.action_cmd = ""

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
        st.caption(f"Unlock rare items for **{active_theme_name}** using **{currency_label}**!")
        for cat_name, cat_items in theme["items"].items():
            st.markdown(f"**{cat_name}**")
            for item_label, stats in cat_items.items():
                req_lvl, cost, rate = stats[1], stats[2], stats[3]
                if cost == 0:
                    st.write(f"✅ {item_label} — *Starter* (+{rate}/min)")
                else:
                    if st.button(f"🔓 {item_label} (Lvl {req_lvl} • {cost} {currency_label} • +{rate}/min)", key=f"buy_{save_key}_{item_label}", use_container_width=True):
                        st.session_state.action_cmd = f"buy|{item_label}|{time.time()}"

    with tab_guide:
        st.markdown(f"""
        **How {active_theme_name} Works:**
        1. **Click the ground** (or **Drop Center**) to place starter items (+10 XP & +2 {currency_label}).
        2. **Click ✨ Tend** anytime to nurture your sanctuary (+15 XP & bonus {currency_label}).
        3. **Every placed item** generates passive {currency_label} every minute while you relax.
        4. **Open the 🏪 Shop tab** once you hit Level 2+ to permanently unlock rarer flora, props, and wildlife!
        5. **Separate Worlds:** Your **Enchanted Garden** and **Medieval Courtyard** save their own independent Levels, XP, and Currency.
        """)
with right_col:
    bg_svg = BACKDROP_SVGS[backdrop_name]
    cmd = st.session_state.action_cmd
    catalog_json = json.dumps(catalog_flat)
    starter_unlocked_json = json.dumps(theme["starter_unlocked"])
    starter_items_json = json.dumps(theme["starter_items"])

    interactive_canvas = f'''
    <style>
        @keyframes flutter {{
            0%, 100% {{ transform: translate(-50%, -85%) translateY(0px) rotate(-4deg); }}
            50% {{ transform: translate(-50%, -85%) translateY(-8px) rotate(4deg); }}
        }}
        .sprite {{ position: absolute; transform: translate(-50%, -85%); cursor: grab; user-select: none; touch-action: none; filter: drop-shadow(0px 6px 4px rgba(0,0,0,0.4)); }}
        .sprite:active {{ cursor: grabbing; }}
        .wildlife {{ animation: flutter 2.8s ease-in-out infinite; }}
        .hud-bar {{ display: flex; justify-content: space-between; align-items: center; background: #1e272e; color: white; padding: 10px 16px; border-radius: 12px 12px 0 0; font-family: sans-serif; font-size: 14px; }}
        .goal-bar {{ background: #2f3640; color: #f5f6fa; padding: 7px 16px; border-radius: 0 0 12px 12px; font-family: sans-serif; font-size: 13px; margin-bottom: 10px; border-top: 1px solid #353b48; }}
        .xp-pill {{ background: #2ecc71; color: #1e272e; font-weight: bold; padding: 3px 10px; border-radius: 12px; }}
        .cur-pill {{ background: #3498db; color: white; font-weight: bold; padding: 3px 10px; border-radius: 12px; }}
        .toast {{ position: absolute; bottom: 16px; left: 50%; transform: translateX(-50%); background: rgba(0,0,0,0.85); color: #f1c40f; padding: 8px 18px; border-radius: 20px; font-family: sans-serif; font-size: 13px; font-weight: bold; z-index: 9999; pointer-events: none; transition: opacity 0.4s; opacity: 0; }}
    </style>

    <div class="hud-bar">
        <div><span class="xp-pill" id="lvl-display">Level 1</span> <span id="xp-display" style="margin-left:8px;color:#d2dae2;">0 / 100 XP</span></div>
        <div><span class="cur-pill" id="cur-display">50 {currency_label}</span> <span id="rate-display" style="margin-left:8px;font-size:12px;color:#808e9b;">(+0/min)</span></div>
    </div>
    <div class="goal-bar" id="goal-display">🧭 <b>Next Goal:</b> Loading sanctuary milestones...</div>

    <div id="garden" style="position:relative;width:100%;height:450px;border-radius:16px;border:3px solid #2f3640;overflow:hidden;cursor:crosshair;">
        {bg_svg}
        <div style="position:absolute;top:12px;left:16px;z-index:9999;background:rgba(0,0,0,0.55);color:white;padding:6px 14px;border-radius:20px;font-family:sans-serif;font-size:13px;pointer-events:none;">
            {active_theme_name} • <b>{backdrop_name}</b> • Active: <b>{selected_item}</b>
        </div>
        <div id="toast" class="toast"></div>
        <div id="sprite-layer" style="position:absolute;inset:0;"></div>
    </div>

    <script>
        const SAVE_KEY = '{save_key}';
        const CMD_KEY = '{save_key}_last_cmd';
        const catalog = {catalog_json};
        const activeLabel = "{selected_item}";
        const activeSize = {active_size};
        const currencyName = "{currency_label}";
        const incomingCmd = "{cmd}";

        const defaultState = {{
            xp: 0,
            currency: 50,
            unlocked: {starter_unlocked_json},
            items: {starter_items_json}
        }};

        let raw = localStorage.getItem(SAVE_KEY);
        let state = raw ? JSON.parse(raw) : defaultState;

        function getLevel(xp) {{ return Math.floor(xp / 100) + 1; }}
        function getPassiveRate() {{ return state.items.reduce((acc, it) => acc + (catalog[it.label] ? catalog[it.label].rate : 2), 0); }}
        function showToast(msg) {{ const t = document.getElementById('toast'); t.innerText = msg; t.style.opacity = '1'; setTimeout(() => {{ t.style.opacity = '0'; }}, 2600); }}

        function getNextGoal(lvl) {{
            if (state.items.length < 5) return "Click anywhere on the ground to place " + (5 - state.items.length) + " more starter items (+10 XP each)!";
            if (lvl === 1) return "Keep placing or click ✨ Tend Sanctuary to reach Level 2 (100 XP) and unlock Tier 2 Shop items!";
            const nextLocked = Object.entries(catalog).find(([lbl, info]) => !state.unlocked.includes(lbl) && info.req_lvl <= lvl);
            if (nextLocked) {{
                const [lbl, info] = nextLocked;
                if (state.currency >= info.cost) return "Open the 🏪 Shop tab and unlock " + lbl + " (" + info.cost + " " + currencyName + ")!";
                return "Gather " + Math.ceil(info.cost - state.currency) + " more " + currencyName + " to unlock " + lbl + " in the Shop!";
            }}
            if (lvl < 5) return "Reach Level " + (lvl + 1) + " (" + (lvl * 100) + " XP) to unlock the next tier of rare sanctuary pieces!";
            return "All tiers unlocked! Design your dream sanctuary and collect rare wildlife.";
        }}

        function updateHUD() {{
            const lvl = getLevel(state.xp);
            document.getElementById('lvl-display').innerText = 'Level ' + lvl;
            document.getElementById('xp-display').innerText = state.xp + ' / ' + (lvl * 100) + ' XP';
            document.getElementById('cur-display').innerText = Math.floor(state.currency) + ' ' + currencyName;
            document.getElementById('rate-display').innerText = '(+' + getPassiveRate() + '/min)';
            document.getElementById('goal-display').innerHTML = '🧭 <b>Next Goal:</b> ' + getNextGoal(lvl);
        }}
        function saveState() {{ localStorage.setItem(SAVE_KEY, JSON.stringify(state)); updateHUD(); }}

        function tryPlaceItem(x, y) {{
            const info = catalog[activeLabel];
            if (!state.unlocked.includes(activeLabel)) {{
                showToast('🔒 Locked! Unlock ' + activeLabel + ' in 🏪 Shop (Requires Lvl ' + info.req_lvl + ')');
                return;
            }}
            state.items.push({{ label: activeLabel, emoji: info.emoji, size: activeSize, x: x, y: y, anim: info.anim }});
            state.xp += 10; state.currency += 2;
            saveState(); render();
        }}

        if (incomingCmd && localStorage.getItem(CMD_KEY) !== incomingCmd) {{
            localStorage.setItem(CMD_KEY, incomingCmd);
            if (incomingCmd.startsWith('drop_')) tryPlaceItem(50, 68);
            else if (incomingCmd.startsWith('tend_')) {{ const b = Math.max(5, Math.floor(getPassiveRate() / 2)); state.xp += 15; state.currency += b; showToast('✨ Tended! +15 XP & +' + b + ' ' + currencyName); saveState(); }}
            else if (incomingCmd.startsWith('undo_')) {{ state.items.pop(); saveState(); }}
            else if (incomingCmd.startsWith('clear_')) {{ state.items = []; saveState(); }}
            else if (incomingCmd.startsWith('buy|')) {{
                const buyLabel = incomingCmd.split('|')[1];
                const info = catalog[buyLabel];
                const lvl = getLevel(state.xp);
                if (state.unlocked.includes(buyLabel)) showToast('✅ Already unlocked ' + buyLabel + '!');
                else if (lvl < info.req_lvl) showToast('⭐ Requires Level ' + info.req_lvl + ' (You are Level ' + lvl + ')');
                else if (state.currency < info.cost) showToast('💧 Need ' + info.cost + ' ' + currencyName + '!');
                else {{ state.currency -= info.cost; state.unlocked.push(buyLabel); state.xp += 25; showToast('🎉 Unlocked ' + buyLabel + '! (+25 XP)'); saveState(); }}
            }}
        }}

        setInterval(() => {{ const r = getPassiveRate(); if (r > 0) {{ state.currency += r / 10; saveState(); }} }}, 6000);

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
                el.addEventListener('dblclick', (e) => {{ e.stopPropagation(); state.items.splice(idx, 1); saveState(); render(); }});
                layer.appendChild(el);
            }});
        }}

        garden.addEventListener('pointerdown', (e) => {{
            if (draggingIdx !== null) return;
            const rect = garden.getBoundingClientRect();
            const nx = Math.max(3, Math.min(97, Math.round(((e.clientX - rect.left) / rect.width) * 1000) / 10));
            const ny = Math.max(25, Math.min(95, Math.round(((e.clientY - rect.top) / rect.height) * 1000) / 10));
            tryPlaceItem(nx, ny);
        }});

        updateHUD(); render();
    </script>
    '''
    components.html(interactive_canvas, height=555)

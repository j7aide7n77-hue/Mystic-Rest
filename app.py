import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="GreenSpot: Cozy Diorama Studio", page_icon="🌿", layout="wide")

BACKDROP_SVGS = {
    "New England Autumn Woods": """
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
            <!-- Distant misty ridge -->
            <path d="M0,205 Q160,135 360,185 T800,155 L800,245 L0,245 Z" fill="#a04000" opacity="0.45"/>
            <!-- Dense layered autumn canopy -->
            <g opacity="0.92">
                <circle cx="30" cy="175" r="55" fill="#922b21"/><circle cx="95" cy="160" r="62" fill="#d35400"/>
                <circle cx="170" cy="180" r="50" fill="#e67e22"/><circle cx="245" cy="155" r="65" fill="#b03a2e"/>
                <circle cx="325" cy="178" r="52" fill="#d68910"/><circle cx="485" cy="175" r="55" fill="#922b21"/>
                <circle cx="565" cy="160" r="65" fill="#d35400"/><circle cx="650" cy="178" r="54" fill="#e67e22"/>
                <circle cx="730" cy="162" r="62" fill="#a04000"/><circle cx="790" cy="180" r="50" fill="#d68910"/>
            </g>
            <!-- Birch tree trunks with bark markings -->
            <g fill="#fdfefe">
                <rect x="60" y="165" width="9" height="65"/><rect x="145" y="160" width="10" height="70"/>
                <rect x="235" y="165" width="8" height="65"/><rect x="535" y="162" width="9" height="68"/>
                <rect x="625" y="168" width="8" height="62"/><rect x="715" y="158" width="10" height="72"/>
            </g>
            <g stroke="#2c3e50" stroke-width="2">
                <line x1="60" y1="185" x2="66" y2="185"/><line x1="148" y1="195" x2="155" y2="195"/>
                <line x1="535" y1="190" x2="541" y2="190"/><line x1="718" y1="182" x2="725" y2="182"/>
            </g>
            <!-- Mossy forest floor & hills -->
            <rect y="225" width="800" height="255" fill="#5d8a3c"/>
            <path d="M0,255 Q260,215 530,260 T800,235 L800,480 L0,480 Z" fill="#4a752c"/>
            <path d="M0,345 Q310,310 620,355 T800,335 L800,480 L0,480 Z" fill="#3b6120" opacity="0.6"/>
            <!-- Wooden footbridge & creek -->
            <path d="M0,310 Q220,285 410,305 T800,290 L800,328 Q600,342 410,322 T0,330 Z" fill="#3498db" opacity="0.75"/>
            <rect x="365" y="282" width="85" height="52" rx="6" fill="#8d6e63" stroke="#5d4037" stroke-width="3"/>
            <line x1="365" y1="295" x2="450" y2="295" stroke="#5d4037" stroke-width="2"/>
            <line x1="365" y1="310" x2="450" y2="310" stroke="#5d4037" stroke-width="2"/>
            <line x1="365" y1="324" x2="450" y2="324" stroke="#5d4037" stroke-width="2"/>
            <!-- Rustic split-rail fence & pumpkins -->
            <g stroke="#6e472b" stroke-width="5">
                <line x1="25" y1="205" x2="25" y2="245"/><line x1="115" y1="205" x2="115" y2="245"/><line x1="205" y1="205" x2="205" y2="245"/>
                <line x1="15" y1="216" x2="215" y2="216"/><line x1="15" y1="232" x2="215" y2="232"/>
            </g>
            <!-- Winding stepping-stone trail -->
            <path d="M350,480 Q385,395 405,334 L425,334 Q445,395 485,480 Z" fill="#b89f7d" opacity="0.85"/>
            <ellipse cx="415" cy="435" rx="24" ry="10" fill="#8d7352"/><ellipse cx="405" cy="380" rx="19" ry="8" fill="#8d7352"/>
            <!-- Foreground corner autumn branches & drifting leaves -->
            <path d="M0,0 L140,0 Q80,55 0,95 Z" fill="#a04000" opacity="0.85"/>
            <path d="M800,0 L660,0 Q720,55 800,95 Z" fill="#b03a2e" opacity="0.85"/>
            <g fill="#e67e22">
                <ellipse cx="140" cy="270" rx="5" ry="3"/><ellipse cx="175" cy="365" rx="5" ry="3" fill="#c0392b"/>
                <ellipse cx="640" cy="265" rx="5" ry="3" fill="#f1c40f"/><ellipse cx="685" cy="390" rx="5" ry="3"/>
            </g>
        </svg>""",
    "Sunny Meadow": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="sunSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#2980b9"/><stop offset="50%" stop-color="#48dbfb"/><stop offset="100%" stop-color="#dff9fb"/>
                </linearGradient>
            </defs>
            <rect width="800" height="240" fill="url(#sunSky)"/>
            <circle cx="105" cy="65" r="36" fill="#ffeaa7"/><circle cx="105" cy="65" r="52" fill="#ffeaa7" opacity="0.3"/>
            <g fill="#ffffff" opacity="0.92">
                <circle cx="230" cy="65" r="24"/><circle cx="258" cy="58" r="32"/><circle cx="288" cy="66" r="22"/>
                <circle cx="560" cy="55" r="22"/><circle cx="588" cy="48" r="30"/><circle cx="618" cy="56" r="20"/>
            </g>
            <!-- Distant mountains & rolling green hills -->
            <path d="M0,210 L140,125 L290,210 L460,115 L640,210 L800,135 L800,240 L0,240 Z" fill="#82ccdd" opacity="0.55"/>
            <path d="M0,215 Q190,145 400,205 T800,170 L800,245 L0,245 Z" fill="#7bed9f"/>
            <!-- Cozy cottage + wooden windmill -->
            <rect x="195" y="162" width="48" height="32" fill="#f5f6fa" stroke="#dcdde1" stroke-width="2"/>
            <polygon points="188,162 219,138 250,162" fill="#e55039"/>
            <rect x="214" y="176" width="10" height="18" fill="#6e472b"/>
            <rect x="201" y="170" width="8" height="8" fill="#ffeaa7"/>
            <polygon points="315,195 325,145 335,195" fill="#b89f7d"/>
            <g stroke="#6e472b" stroke-width="3">
                <line x1="305" y1="130" x2="345" y2="170"/><line x1="345" y1="130" x2="305" y2="170"/>
            </g>
            <!-- Lush layered meadow grass -->
            <rect y="225" width="800" height="255" fill="#2ed573"/>
            <path d="M0,260 Q250,220 520,265 T800,240 L800,480 L0,480 Z" fill="#26af61"/>
            <path d="M0,360 Q320,330 610,375 T800,350 L800,480 L0,480 Z" fill="#209653" opacity="0.6"/>
            <!-- Stone-rimmed lily-pad pond with reeds -->
            <ellipse cx="625" cy="365" rx="105" ry="42" fill="#48dbfb" stroke="#95a5a6" stroke-width="6"/>
            <ellipse cx="615" cy="358" rx="65" ry="20" fill="#82ccdd" opacity="0.5"/>
            <ellipse cx="595" cy="362" rx="15" ry="6" fill="#2ecc71"/><circle cx="595" cy="360" r="3" fill="#ff9ff3"/>
            <ellipse cx="658" cy="372" rx="13" ry="5" fill="#2ecc71"/>
            <!-- Wildflower clusters & grass tufts -->
            <g>
                <circle cx="120" cy="310" r="4.5" fill="#ff9ff3"/><circle cx="138" cy="322" r="4.5" fill="#feca57"/><circle cx="112" cy="328" r="4" fill="#ffffff"/>
                <circle cx="310" cy="385" r="4.5" fill="#ff6b6b"/><circle cx="328" cy="378" r="4.5" fill="#feca57"/><circle cx="320" cy="398" r="4" fill="#ffffff"/>
                <circle cx="465" cy="295" r="4" fill="#ff9ff3"/><circle cx="480" cy="305" r="4" fill="#ffffff"/>
            </g>
        </svg>""",
    "Twilight Firefly Glade": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="twiSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#060c1f"/><stop offset="55%" stop-color="#1e3799"/><stop offset="100%" stop-color="#4a69bd"/>
                </linearGradient>
            </defs>
            <rect width="800" height="240" fill="url(#twiSky)"/>
            <circle cx="660" cy="65" r="30" fill="#f6e58d"/><circle cx="660" cy="65" r="55" fill="#f6e58d" opacity="0.2"/>
            <g fill="#ffffff" opacity="0.85">
                <circle cx="95" cy="40" r="2"/><circle cx="185" cy="80" r="1.5"/><circle cx="290" cy="35" r="2.5"/>
                <circle cx="410" cy="65" r="2"/><circle cx="520" cy="30" r="1.5"/><circle cx="750" cy="45" r="2"/>
            </g>
            <!-- Double-layered pine forest silhouettes -->
            <path d="M0,225 L40,145 L80,225 L125,130 L170,225 L215,150 L260,225 L510,225 L555,135 L600,225 L650,145 L700,225 L750,135 L800,225 Z" fill="#1e3799" opacity="0.7"/>
            <path d="M0,235 L55,130 L110,235 L165,115 L220,235 L275,140 L325,235 L485,235 L540,120 L595,235 L650,135 L705,235 L760,125 L800,235 Z" fill="#0c1836"/>
            <!-- Misty twilight glade floor & glowing stream -->
            <rect y="225" width="800" height="255" fill="#18222b"/>
            <path d="M0,255 Q300,225 580,260 T800,245 L800,480 L0,480 Z" fill="#212f3b"/>
            <ellipse cx="400" cy="360" rx="165" ry="55" fill="#2c3e50" stroke="#4a69bd" stroke-width="3" opacity="0.7"/>
            <!-- Glowing firefly lanterns & floating lights -->
            <g fill="#f9ca24">
                <circle cx="160" cy="275" r="4"/><circle cx="160" cy="275" r="12" opacity="0.25"/>
                <circle cx="310" cy="245" r="3.5"/><circle cx="310" cy="245" r="10" opacity="0.25"/>
                <circle cx="470" cy="290" r="4.5"/><circle cx="470" cy="290" r="14" opacity="0.25"/>
                <circle cx="620" cy="260" r="4"/><circle cx="620" cy="260" r="12" opacity="0.25"/>
                <circle cx="690" cy="340" r="3.5"/><circle cx="220" cy="370" r="4"/>
            </g>
        </svg>""",
    "Castle Stone Cloister": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="casSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#60a3bc"/><stop offset="100%" stop-color="#dff9fb"/>
                </linearGradient>
            </defs>
            <rect width="800" height="235" fill="url(#casSky)"/>
            <rect x="20" y="45" width="75" height="190" fill="#636e72"/>
            <polygon points="12,45 57,10 102,45" fill="#b33939"/>
            <rect x="705" y="45" width="75" height="190" fill="#636e72"/>
            <polygon points="698,45 743,10 788,45" fill="#b33939"/>
            <rect x="95" y="95" width="610" height="140" fill="#7f8fa6"/>
            <path d="M95,95 L95,70 L130,70 L130,95 L170,95 L170,70 L205,70 L205,95 L245,95 L245,70 L280,70 L280,95 L520,95 L520,70 L555,70 L555,95 L595,95 L595,70 L630,70 L630,95 L670,95 L670,70 L705,70 L705,95 Z" fill="#57606f"/>
            <rect x="145" y="122" width="48" height="82" rx="24" fill="#2f3542" stroke="#dcdde1" stroke-width="4"/>
            <rect x="155" y="132" width="28" height="62" rx="14" fill="#3498db" opacity="0.55"/>
            <rect x="607" y="122" width="48" height="82" rx="24" fill="#2f3542" stroke="#dcdde1" stroke-width="4"/>
            <rect x="617" y="132" width="28" height="62" rx="14" fill="#3498db" opacity="0.55"/>
            <rect x="335" y="115" width="130" height="120" rx="65" fill="#1e272e" stroke="#57606f" stroke-width="7"/>
            <path d="M365,125 L365,235 M390,118 L390,235 M415,118 L415,235 M440,125 L440,235 M340,165 L460,165 M338,195 L462,195" stroke="#57606f" stroke-width="3"/>
            <polygon points="275,110 305,110 305,175 290,162 275,175" fill="#b33939"/>
            <polygon points="495,110 525,110 525,175 510,162 495,175" fill="#b33939"/>
            <rect y="225" width="800" height="255" fill="#4a6b48"/>
            <path d="M0,255 Q240,235 400,255 T800,245 L800,480 L0,480 Z" fill="#3d5c3b"/>
            <path d="M335,480 L360,235 L440,235 L465,480 Z" fill="#a4b0be"/>
            <path d="M0,335 L800,335 L800,375 L0,375 Z" fill="#95a5a6" opacity="0.85"/>
        </svg>''',
    "Misty Apothecary Clearing": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="apoSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#627d98"/><stop offset="100%" stop-color="#bcccdc"/>
                </linearGradient>
            </defs>
            <rect width="800" height="235" fill="url(#apoSky)"/>
            <path d="M0,210 Q180,115 390,185 T800,145 L800,235 L0,235 Z" fill="#486581" opacity="0.7"/>
            <g fill="#243b53" opacity="0.65">
                <circle cx="55" cy="185" r="48"/><circle cx="120" cy="175" r="55"/><circle cx="680" cy="175" r="52"/><circle cx="750" cy="185" r="48"/>
            </g>
            <ellipse cx="210" cy="212" rx="220" ry="24" fill="#f0f4f8" opacity="0.5"/>
            <ellipse cx="600" cy="202" rx="240" ry="26" fill="#f0f4f8" opacity="0.5"/>
            <rect y="225" width="800" height="255" fill="#486b44"/>
            <path d="M0,265 Q260,230 550,270 T800,245 L800,480 L0,480 Z" fill="#385735"/>
            <ellipse cx="400" cy="365" rx="185" ry="66" fill="#53784e" stroke="#9fb3c8" stroke-width="6" stroke-dasharray="16,10"/>
            <ellipse cx="400" cy="365" rx="115" ry="38" fill="#486b44" stroke="#9fb3c8" stroke-width="4" stroke-dasharray="10,8"/>
            <g stroke="#6e472b" stroke-width="5">
                <line x1="75" y1="180" x2="75" y2="245"/><line x1="175" y1="180" x2="175" y2="245"/><line x1="65" y1="188" x2="185" y2="188"/>
            </g>
            <path d="M95,188 L95,216 M125,188 L125,220 M155,188 L155,214" stroke="#2ecc71" stroke-width="5"/>
            <rect x="635" y="212" width="85" height="32" rx="3" fill="#6e472b"/>
            <circle cx="655" cy="205" r="6" fill="#9b59b6"/><circle cx="678" cy="205" r="6" fill="#2ecc71"/><circle cx="700" cy="205" r="6" fill="#3498db"/>
        </svg>''',
    "Moonlit Ruins": '''
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="ruinSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#090726"/><stop offset="100%" stop-color="#2c3e50"/>
                </linearGradient>
            </defs>
            <rect width="800" height="235" fill="url(#ruinSky)"/>
            <circle cx="150" cy="68" r="38" fill="#dff9fb" opacity="0.9"/><circle cx="150" cy="68" r="65" fill="#dff9fb" opacity="0.2"/>
            <g fill="#ffffff" opacity="0.8">
                <circle cx="310" cy="45" r="2"/><circle cx="450" cy="70" r="1.5"/><circle cx="590" cy="35" r="2.5"/><circle cx="720" cy="60" r="2"/>
            </g>
            <rect x="95" y="115" width="34" height="120" fill="#535c68"/>
            <rect x="175" y="135" width="34" height="100" fill="#535c68"/>
            <rect x="88" y="102" width="130" height="18" fill="#718093"/>
            <rect x="355" y="145" width="32" height="90" fill="#485460"/>
            <rect x="435" y="125" width="32" height="110" fill="#485460"/>
            <polygon points="348,145 411,105 474,125 474,138 411,120 348,155" fill="#718093"/>
            <rect x="615" y="125" width="36" height="110" fill="#535c68"/>
            <rect x="680" y="155" width="32" height="80" fill="#535c68"/>
            <path d="M102,120 Q130,165 112,215 M182,140 Q165,180 185,220 M442,135 Q420,175 445,215" stroke="#2ecc71" stroke-width="4" fill="none" opacity="0.75"/>
            <rect y="225" width="800" height="255" fill="#1e272e"/>
            <path d="M0,260 Q320,230 600,265 T800,245 L800,480 L0,480 Z" fill="#182026"/>
            <g fill="#57606f" opacity="0.75">
                <rect x="330" y="295" width="62" height="28" rx="5"/><rect x="415" y="345" width="72" height="32" rx="5"/>
                <rect x="350" y="405" width="68" height="30" rx="5"/><rect x="240" y="365" width="48" height="22" rx="4"/>
            </g>
        </svg>'''
}

THEMES = {
    "🌿 Classic GreenSpot": {
        "currency": "Dewdrops 💧",
        "backdrops": ["New England Autumn Woods", "Sunny Meadow", "Twilight Firefly Glade"],
        "items": {
            "Flora": {"🌻 Sunflower": 44, "🌿 Lush Fern": 36, "🌹 Rose Bush": 40, "🌳 Weeping Willow": 74, "🎃 Autumn Pumpkin": 30},
            "Props": {"🏮 Stone Lantern": 38, "🧱 Brick Pile": 32, "🛁 Birdbath": 42, "🪑 Garden Bench": 46, "🪵 Picket Fence": 38},
            "Wildlife": {"🦋 Monarch Butterfly": 26, "🐦 Songbird": 26, "🐸 Garden Frog": 24, "✨ Firefly": 22},
        }
    },
    "🏰 Medieval Courtyard": {
        "currency": "Herbs 🌿",
        "backdrops": ["Castle Stone Cloister", "Misty Apothecary Clearing", "Moonlit Ruins"],
        "items": {
            "Flora": {"🌲 Ancient Oak": 76, "🌱 Herb Spiral": 42, "🍄 Toadstool Ring": 32, "🌾 Moonlit Wheat": 38, "🥀 Thorny Briar": 36},
            "Props": {"⛲ Stone Well": 56, "🔥 Iron Brazier": 40, "🛢️ Oak Barrel": 34, "🗿 Mossy Statue": 50, "⚒️ Blacksmith Anvil": 38},
            "Wildlife": {"🐦‍⬛ Black Raven": 28, "🦔 Hedgehog": 24, "🐈‍⬛ Courtyard Cat": 28, "🔮 Forest Wisp": 24},
        }
    }
}
if "garden_items" not in st.session_state:
    st.session_state.garden_items = [
        {"label": "🌳 Weeping Willow", "emoji": "🌳", "size": 74, "x": 18, "y": 54, "anim": False},
        {"label": "🏮 Stone Lantern", "emoji": "🏮", "size": 38, "x": 31, "y": 66, "anim": False},
        {"label": "🌻 Sunflower", "emoji": "🌻", "size": 44, "x": 66, "y": 62, "anim": False},
        {"label": "🦋 Monarch Butterfly", "emoji": "🦋", "size": 26, "x": 58, "y": 38, "anim": True},
    ]

top_l, top_r = st.columns([2, 1])
with top_l:
    st.title("🌿 GreenSpot: Cozy Diorama Studio")
with top_r:
    active_theme_name = st.radio("World Theme", list(THEMES.keys()), horizontal=True)

theme = THEMES[active_theme_name]
st.caption(f"**How to Play:** **Drag & drop** any item directly on the canvas to move it, or **click anywhere on the ground** to drop your selected item! | Currency: **{theme['currency']}**")

left_col, right_col = st.columns([1, 2.5])

with left_col:
    st.subheader("🎨 Garden Palette")
    backdrop_name = st.selectbox("Scenic Backdrop", theme["backdrops"])
    category = st.radio("Category", ["Flora", "Props", "Wildlife"], horizontal=True)
    selected_item = st.selectbox("Active Item", list(theme["items"][category].keys()))
    scale = st.slider("Item Size", 0.6, 1.8, 1.0, 0.1)

    active_emoji = selected_item.split(" ")[0]
    active_size = int(theme["items"][category][selected_item] * scale)
    is_wildlife = (category == "Wildlife")

    b1, b2 = st.columns(2)
    if b1.button("➕ Drop Center", use_container_width=True, type="primary"):
        st.session_state.garden_items.append({
            "label": selected_item, "emoji": active_emoji,
            "size": active_size, "x": 50, "y": 68, "anim": is_wildlife
        })
        st.rerun()

    if b2.button("↩️ Undo Last", use_container_width=True) and st.session_state.garden_items:
        st.session_state.garden_items.pop()
        st.rerun()

    if st.button("🧹 Clear Garden", use_container_width=True):
        st.session_state.garden_items = []
        st.rerun()

with right_col:
    bg_svg = BACKDROP_SVGS[backdrop_name]
    items_json = json.dumps(st.session_state.garden_items)

    interactive_canvas = f'''
    <style>
        @keyframes flutter {{
            0%, 100% {{ transform: translate(-50%, -85%) translateY(0px) rotate(-4deg); }}
            50% {{ transform: translate(-50%, -85%) translateY(-8px) rotate(4deg); }}
        }}
        .sprite {{
            position: absolute;
            transform: translate(-50%, -85%);
            cursor: grab;
            user-select: none;
            touch-action: none;
            filter: drop-shadow(0px 6px 4px rgba(0,0,0,0.4));
            transition: filter 0.15s;
        }}
        .sprite:active {{ cursor: grabbing; filter: drop-shadow(0px 12px 8px rgba(0,0,0,0.6)); }}
        .wildlife {{ animation: flutter 2.8s ease-in-out infinite; }}
    </style>

    <div id="garden" style="position: relative; width: 100%; height: 480px; border-radius: 16px;
                border: 3px solid #2f3640; overflow: hidden; box-shadow: 0 10px 25px rgba(0,0,0,0.25); cursor: crosshair;">
        {bg_svg}
        <div id="hud" style="position: absolute; top: 12px; left: 16px; z-index: 9999; background: rgba(0,0,0,0.55);
                    color: white; padding: 6px 14px; border-radius: 20px; font-family: sans-serif; font-size: 13px; pointer-events: none;">
            {active_theme_name} • <b>{backdrop_name}</b> • Drag items to move | Click ground to place <b>{selected_item}</b>
        </div>
        <div id="sprite-layer" style="position:absolute; inset:0;"></div>
    </div>

    <script>
        const garden = document.getElementById('garden');
        const layer = document.getElementById('sprite-layer');
        let items = {items_json};
        const brush = {{ label: "{selected_item}", emoji: "{active_emoji}", size: {active_size}, anim: {str(is_wildlife).lower()} }};
        let draggingIdx = null;
        let moved = false;

        function render() {{
            layer.innerHTML = '';
            items.forEach((it, idx) => {{
                const el = document.createElement('div');
                el.className = 'sprite' + (it.anim ? ' wildlife' : '');
                el.innerText = it.emoji;
                el.title = it.label + ' (Drag to move, Double-click to remove)';
                el.style.left = it.x + '%';
                el.style.top = it.y + '%';
                el.style.fontSize = it.size + 'px';
                el.style.zIndex = Math.round(it.y * 10);

                el.addEventListener('pointerdown', (e) => {{
                    e.stopPropagation();
                    draggingIdx = idx;
                    moved = false;
                    el.setPointerCapture(e.pointerId);
                }});

                el.addEventListener('pointermove', (e) => {{
                    if (draggingIdx !== idx) return;
                    moved = true;
                    const rect = garden.getBoundingClientRect();
                    let nx = ((e.clientX - rect.left) / rect.width) * 100;
                    let ny = ((e.clientY - rect.top) / rect.height) * 100;
                    it.x = Math.max(3, Math.min(97, Math.round(nx * 10) / 10));
                    it.y = Math.max(15, Math.min(96, Math.round(ny * 10) / 10));
                    el.style.left = it.x + '%';
                    el.style.top = it.y + '%';
                    el.style.zIndex = Math.round(it.y * 10);
                }});

                el.addEventListener('pointerup', (e) => {{
                    if (draggingIdx === idx) {{
                        draggingIdx = null;
                        render();
                    }}
                }});

                el.addEventListener('dblclick', (e) => {{
                    e.stopPropagation();
                    items.splice(idx, 1);
                    render();
                }});

                layer.appendChild(el);
            }});
        }}

        garden.addEventListener('pointerdown', (e) => {{
            if (draggingIdx !== null) return;
            const rect = garden.getBoundingClientRect();
            const nx = Math.max(3, Math.min(97, Math.round(((e.clientX - rect.left) / rect.width) * 1000) / 10));
            const ny = Math.max(25, Math.min(95, Math.round(((e.clientY - rect.top) / rect.height) * 1000) / 10));
            items.push({{ label: brush.label, emoji: brush.emoji, size: brush.size, x: nx, y: ny, anim: brush.anim }});
            render();
        }});

        render();
    </script>
    '''
    components.html(interactive_canvas, height=500)

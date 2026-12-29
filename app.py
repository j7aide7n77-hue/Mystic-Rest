import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="GreenSpot: Cozy Diorama Studio", page_icon="🌿", layout="wide")

BACKDROP_SVGS = {
    "New England Autumn Woods": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="autSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#e67e22"/><stop offset="100%" stop-color="#f9e79f"/>
                </linearGradient>
            </defs>
            <rect width="800" height="235" fill="url(#autSky)"/>
            <circle cx="650" cy="70" r="36" fill="#fff9db" opacity="0.85"/>
            <g opacity="0.85">
                <circle cx="40" cy="185" r="45" fill="#c0392b"/><circle cx="105" cy="175" r="52" fill="#d35400"/>
                <circle cx="175" cy="190" r="42" fill="#e67e22"/><circle cx="250" cy="170" r="55" fill="#b03a2e"/>
                <circle cx="330" cy="188" r="44" fill="#d68910"/><circle cx="485" cy="185" r="48" fill="#c0392b"/>
                <circle cx="560" cy="172" r="56" fill="#d35400"/><circle cx="645" cy="188" r="46" fill="#e67e22"/>
                <circle cx="725" cy="175" r="54" fill="#a04000"/><circle cx="785" cy="190" r="42" fill="#d68910"/>
            </g>
            <g fill="#fdfefe" opacity="0.9">
                <rect x="65" y="185" width="7" height="45"/><rect x="145" y="180" width="8" height="50"/>
                <rect x="530" y="182" width="7" height="48"/><rect x="705" y="178" width="8" height="52"/>
            </g>
            <rect y="225" width="800" height="255" fill="#5d8a3c"/>
            <path d="M0,250 Q280,220 540,255 T800,240 L800,480 L0,480 Z" fill="#4a752c"/>
            <g stroke="#6e472b" stroke-width="5" opacity="0.85">
                <line x1="30" y1="210" x2="30" y2="245"/><line x1="120" y1="210" x2="120" y2="245"/><line x1="210" y1="210" x2="210" y2="245"/>
                <line x1="20" y1="220" x2="220" y2="220"/><line x1="20" y1="234" x2="220" y2="234"/>
            </g>
            <path d="M350,480 Q380,360 395,235 L420,235 Q440,360 480,480 Z" fill="#b89f7d" opacity="0.8"/>
            <ellipse cx="412" cy="430" rx="22" ry="9" fill="#8d7352"/><ellipse cx="398" cy="375" rx="18" ry="7" fill="#8d7352"/>
            <ellipse cx="410" cy="320" rx="15" ry="6" fill="#8d7352"/><ellipse cx="406" cy="270" rx="12" ry="5" fill="#8d7352"/>
            <circle cx="140" cy="290" r="4" fill="#e67e22"/><circle cx="155" cy="305" r="3" fill="#c0392b"/>
            <circle cx="620" cy="310" r="4" fill="#f1c40f"/><circle cx="645" cy="295" r="3.5" fill="#d35400"/>
        </svg>""",
    "Sunny Meadow": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="sunSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#38ada9"/><stop offset="100%" stop-color="#c8f7ff"/>
                </linearGradient>
            </defs>
            <rect width="800" height="235" fill="url(#sunSky)"/>
            <circle cx="110" cy="65" r="32" fill="#ffeaa7"/>
            <g fill="#ffffff" opacity="0.9">
                <circle cx="240" cy="65" r="22"/><circle cx="265" cy="60" r="28"/><circle cx="292" cy="67" r="20"/>
                <circle cx="570" cy="55" r="20"/><circle cx="595" cy="50" r="26"/><circle cx="620" cy="58" r="18"/>
            </g>
            <path d="M0,215 Q180,140 390,205 T800,170 L800,245 L0,245 Z" fill="#7bed9f"/>
            <rect x="210" y="168" width="38" height="26" fill="#f5f6fa"/>
            <polygon points="204,168 229,148 254,168" fill="#e55039"/>
            <rect x="225" y="180" width="8" height="14" fill="#6e472b"/>
            <rect y="225" width="800" height="255" fill="#2ed573"/>
            <path d="M0,260 Q250,220 520,265 T800,240 L800,480 L0,480 Z" fill="#26af61"/>
            <ellipse cx="625" cy="365" rx="95" ry="38" fill="#48dbfb" stroke="#8395a7" stroke-width="5"/>
            <ellipse cx="600" cy="360" rx="14" ry="6" fill="#2ecc71"/><ellipse cx="655" cy="372" rx="12" ry="5" fill="#2ecc71"/>
            <g>
                <circle cx="130" cy="330" r="4" fill="#ff9ff3"/><circle cx="145" cy="342" r="4" fill="#feca57"/><circle cx="120" cy="348" r="3.5" fill="#ffffff"/>
                <circle cx="340" cy="390" r="4" fill="#ff6b6b"/><circle cx="358" cy="382" r="4" fill="#feca57"/><circle cx="350" cy="402" r="3.5" fill="#ffffff"/>
            </g>
        </svg>""",
    "Twilight Firefly Glade": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="twiSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#0a1931"/><stop offset="100%" stop-color="#3b5998"/>
                </linearGradient>
            </defs>
            <rect width="800" height="235" fill="url(#twiSky)"/>
            <circle cx="660" cy="65" r="28" fill="#f6e58d" opacity="0.9"/>
            <g fill="#ffffff" opacity="0.8">
                <circle cx="110" cy="45" r="2"/><circle cx="240" cy="75" r="1.5"/><circle cx="360" cy="35" r="2.5"/>
                <circle cx="490" cy="60" r="2"/><circle cx="570" cy="30" r="1.5"/><circle cx="745" cy="50" r="2"/>
            </g>
            <path d="M0,225 L45,140 L90,225 L135,125 L185,225 L230,145 L275,225 L520,225 L570,130 L620,225 L670,145 L720,225 L765,135 L800,225 Z" fill="#162447"/>
            <rect y="225" width="800" height="255" fill="#1b262c"/>
            <path d="M0,255 Q300,225 580,260 T800,245 L800,480 L0,480 Z" fill="#25343d"/>
            <g fill="#f9ca24" opacity="0.75">
                <circle cx="180" cy="280" r="4"/><circle cx="310" cy="250" r="3"/><circle cx="460" cy="295" r="4.5"/>
                <circle cx="590" cy="265" r="3.5"/><circle cx="690" cy="320" r="4"/><circle cx="240" cy="360" r="3"/>
            </g>
        </svg>""",
    "Castle Stone Cloister": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="235" fill="#82ccdd"/>
            <rect x="30" y="90" width="740" height="145" fill="#7f8fa6"/>
            <path d="M30,90 L30,65 L65,65 L65,90 L105,90 L105,65 L140,65 L140,90 L180,90 L180,65 L215,65 L215,90 L585,90 L585,65 L620,65 L620,90 L660,90 L660,65 L695,65 L695,90 L735,90 L735,65 L770,65 L770,90 Z" fill="#57606f"/>
            <rect x="120" y="125" width="44" height="75" rx="22" fill="#2f3542" stroke="#dcdde1" stroke-width="4"/>
            <rect x="635" y="125" width="44" height="75" rx="22" fill="#2f3542" stroke="#dcdde1" stroke-width="4"/>
            <rect x="335" y="115" width="130" height="120" rx="65" fill="#2f3542" stroke="#57606f" stroke-width="6"/>
            <circle cx="295" cy="145" r="7" fill="#ff9f1a"/><circle cx="505" cy="145" r="7" fill="#ff9f1a"/>
            <rect y="225" width="800" height="255" fill="#4a6b48"/>
            <path d="M335,480 L360,235 L440,235 L465,480 Z" fill="#a4b0be"/>
            <path d="M0,335 L800,335 L800,375 L0,375 Z" fill="#95a5a6" opacity="0.8"/>
        </svg>""",
    "Misty Apothecary Clearing": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="235" fill="#829ab1"/>
            <path d="M0,215 Q200,120 420,190 T800,155 L800,235 L0,235 Z" fill="#627d98" opacity="0.65"/>
            <ellipse cx="220" cy="205" rx="190" ry="22" fill="#d9e2ec" opacity="0.45"/>
            <ellipse cx="610" cy="195" rx="210" ry="25" fill="#d9e2ec" opacity="0.45"/>
            <rect y="225" width="800" height="255" fill="#486b44"/>
            <path d="M0,265 Q260,230 550,270 T800,245 L800,480 L0,480 Z" fill="#385735"/>
            <ellipse cx="400" cy="365" rx="175" ry="62" fill="#53784e" stroke="#829ab1" stroke-width="6" stroke-dasharray="16,10"/>
            <g stroke="#6e472b" stroke-width="5">
                <line x1="90" y1="185" x2="90" y2="245"/><line x1="175" y1="185" x2="175" y2="245"/><line x1="80" y1="192" x2="185" y2="192"/>
            </g>
            <path d="M105,192 L105,215 M132,192 L132,218 M158,192 L158,214" stroke="#2ecc71" stroke-width="4"/>
        </svg>""",
    "Moonlit Ruins": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="235" fill="#130f40"/>
            <circle cx="150" cy="70" r="36" fill="#dff9fb" opacity="0.85"/>
            <rect x="105" y="120" width="32" height="115" fill="#535c68"/>
            <rect x="180" y="140" width="32" height="95" fill="#535c68"/>
            <rect x="98" y="110" width="122" height="16" fill="#718093"/>
            <rect x="605" y="130" width="36" height="105" fill="#535c68"/>
            <rect x="665" y="155" width="32" height="80" fill="#535c68"/>
            <path d="M110,126 Q135,165 118,210" stroke="#2ecc71" stroke-width="4" fill="none" opacity="0.8"/>
            <rect y="225" width="800" height="255" fill="#222f3e"/>
            <path d="M0,260 Q320,230 600,265 T800,245 L800,480 L0,480 Z" fill="#1e272e"/>
            <rect x="340" y="310" width="55" height="28" rx="4" fill="#57606f" opacity="0.75"/>
            <rect x="420" y="365" width="65" height="32" rx="4" fill="#57606f" opacity="0.75"/>
        </svg>"""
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

    interactive_canvas = f"""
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
    """
    components.html(interactive_canvas, height=500)

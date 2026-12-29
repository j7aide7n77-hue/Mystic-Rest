import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="GreenSpot: Cozy Diorama Studio", page_icon="🌿", layout="wide")

# --- DETAILED ILLUSTRATED SVG BACKDROPS ---
BACKDROP_SVGS = {
    "New England Autumn Woods": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="autSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#f39c12"/><stop offset="100%" stop-color="#fad390"/>
                </linearGradient>
            </defs>
            <rect width="800" height="230" fill="url(#autSky)"/>
            <circle cx="640" cy="75" r="38" fill="#fff3cd" opacity="0.8"/>
            <path d="M0,210 Q150,150 320,195 T640,175 T800,195 L800,240 L0,240 Z" fill="#d35400" opacity="0.6"/>
            <path d="M0,220 Q200,170 420,210 T800,185 L800,250 L0,250 Z" fill="#e67e22" opacity="0.8"/>
            <rect y="225" width="800" height="255" fill="#5d8a3c"/>
            <path d="M0,245 Q280,215 540,250 T800,235 L800,480 L0,480 Z" fill="#4a752c"/>
            <path d="M350,480 Q380,360 395,245 L415,245 Q435,360 475,480 Z" fill="#b89f7d" opacity="0.75"/>
            <ellipse cx="410" cy="420" rx="22" ry="9" fill="#957d5b" opacity="0.7"/>
            <ellipse cx="395" cy="365" rx="18" ry="7" fill="#957d5b" opacity="0.7"/>
            <ellipse cx="408" cy="315" rx="14" ry="5" fill="#957d5b" opacity="0.7"/>
        </svg>""",
    "Sunny Meadow": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="sunSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#48dbfb"/><stop offset="100%" stop-color="#c8f7ff"/>
                </linearGradient>
            </defs>
            <rect width="800" height="230" fill="url(#sunSky)"/>
            <g fill="#ffffff" opacity="0.85">
                <circle cx="140" cy="70" r="24"/><circle cx="165" cy="65" r="30"/><circle cx="195" cy="72" r="22"/>
                <circle cx="560" cy="55" r="20"/><circle cx="585" cy="50" r="26"/><circle cx="610" cy="58" r="18"/>
            </g>
            <path d="M0,215 Q180,145 380,205 T800,175 L800,245 L0,245 Z" fill="#7bed9f"/>
            <rect y="225" width="800" height="255" fill="#2ed573"/>
            <path d="M0,260 Q250,220 520,265 T800,240 L800,480 L0,480 Z" fill="#26af61"/>
            <ellipse cx="620" cy="370" rx="95" ry="38" fill="#54a0ff" stroke="#8395a7" stroke-width="5"/>
            <ellipse cx="605" cy="362" rx="45" ry="14" fill="#82ccdd" opacity="0.6"/>
        </svg>""",
    "Twilight Firefly Glade": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <defs>
                <linearGradient id="twiSky" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stop-color="#0c2461"/><stop offset="100%" stop-color="#4a69bd"/>
                </linearGradient>
            </defs>
            <rect width="800" height="230" fill="url(#twiSky)"/>
            <circle cx="660" cy="65" r="28" fill="#f6e58d" opacity="0.9"/>
            <circle cx="120" cy="45" r="2" fill="#fff"/><circle cx="260" cy="80" r="2" fill="#fff"/><circle cx="430" cy="35" r="2.5" fill="#fff"/>
            <path d="M0,215 L60,155 L110,210 L170,140 L230,210 L310,150 L380,215 L460,145 L540,215 L630,150 L710,210 L770,155 L800,215 L800,245 L0,245 Z" fill="#1e3799"/>
            <rect y="225" width="800" height="255" fill="#1e272e"/>
            <path d="M0,255 Q300,225 580,260 T800,245 L800,480 L0,480 Z" fill="#2f3640"/>
        </svg>""",
    "Castle Stone Cloister": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="230" fill="#a4b0be"/>
            <rect x="40" y="95" width="720" height="135" fill="#747d8c"/>
            <path d="M40,95 L40,70 L75,70 L75,95 L115,95 L115,70 L150,70 L150,95 L190,95 L190,70 L225,70 L225,95 L575,95 L575,70 L610,70 L610,95 L650,95 L650,70 L685,70 L685,95 L725,95 L725,70 L760,70 L760,95 Z" fill="#57606f"/>
            <rect x="335" y="125" width="130" height="105" rx="65" fill="#2f3542"/>
            <rect y="225" width="800" height="255" fill="#4a6b48"/>
            <path d="M335,480 L360,230 L440,230 L465,480 Z" fill="#95a5a6"/>
            <path d="M0,330 L800,330 L800,365 L0,365 Z" fill="#7f8fa6" opacity="0.65"/>
        </svg>""",
    "Misty Apothecary Clearing": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="230" fill="#95afc0"/>
            <path d="M0,210 Q220,130 450,195 T800,165 L800,245 L0,245 Z" fill="#686de0" opacity="0.35"/>
            <rect y="225" width="800" height="255" fill="#486b44"/>
            <path d="M0,265 Q260,230 550,270 T800,245 L800,480 L0,480 Z" fill="#385735"/>
            <ellipse cx="400" cy="360" rx="180" ry="65" fill="#53784e" stroke="#718093" stroke-width="4" stroke-dasharray="14,10"/>
        </svg>""",
    "Moonlit Ruins": """
        <svg viewBox="0 0 800 480" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="800" height="230" fill="#130f40"/>
            <circle cx="150" cy="70" r="34" fill="#dff9fb" opacity="0.85"/>
            <rect x="110" y="125" width="32" height="105" fill="#535c68"/>
            <rect x="175" y="145" width="32" height="85" fill="#535c68"/>
            <rect x="102" y="115" width="115" height="16" fill="#718093"/>
            <rect x="610" y="135" width="36" height="95" fill="#535c68"/>
            <rect y="225" width="800" height="255" fill="#222f3e"/>
            <path d="M0,260 Q320,230 600,265 T800,245 L800,480 L0,480 Z" fill="#1e272e"/>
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
    selected_item = st.selectbox("Active Brush Item", list(theme["items"][category].keys()))
    scale = st.slider("Brush Scale", 0.6, 1.8, 1.0, 0.1)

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

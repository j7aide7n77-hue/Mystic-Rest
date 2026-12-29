import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="GreenSpot: Cozy Diorama Builder", page_icon="🌿", layout="wide")

THEMES = {
    "🌿 Classic GreenSpot": {
        "currency": "Dewdrops 💧",
        "backdrops": {
            "New England Autumn Woods": "linear-gradient(180deg, #f39c12 0%, #e67e22 45%, #5d8a3c 45%, #3e6b2c 100%)",
            "Sunny Meadow": "linear-gradient(180deg, #74b9ff 0%, #dff9fb 45%, #7bed9f 45%, #2ed573 100%)",
            "Twilight Firefly Glade": "linear-gradient(180deg, #192a56 0%, #487eb0 45%, #2f3640 45%, #1e272e 100%)",
        },
        "items": {
            "Flora": {"🌻 Sunflower": 42, "🌿 Lush Fern": 34, "🌹 Rose Bush": 38, "🌳 Weeping Willow": 68, "🎃 Autumn Pumpkin": 28},
            "Props": {"🏮 Stone Lantern": 36, "🧱 Brick Pile": 30, "🛁 Birdbath": 40, "🪑 Garden Bench": 44, "🪵 Picket Fence": 36},
            "Wildlife": {"🦋 Monarch Butterfly": 24, "🐦 Songbird": 24, "🐸 Garden Frog": 22, "✨ Firefly": 20},
        }
    },
    "🏰 Medieval Courtyard": {
        "currency": "Herbs 🌿",
        "backdrops": {
            "Castle Stone Cloister": "linear-gradient(180deg, #7f8fa6 0%, #dcdde1 45%, #4a6b48 45%, #2f4f2f 100%)",
            "Misty Apothecary Clearing": "linear-gradient(180deg, #636e72 0%, #b2bec3 45%, #557a46 45%, #3a5a40 100%)",
            "Moonlit Ruins": "linear-gradient(180deg, #0c2461 0%, #3c6382 45%, #2c3e50 45%, #1a252f 100%)",
        },
        "items": {
            "Flora": {"🌲 Ancient Oak": 72, "🌱 Herb Spiral": 40, "🍄 Toadstool Ring": 30, "🌾 Moonlit Wheat": 36, "🥀 Thorny Briar": 34},
            "Props": {"⛲ Stone Well": 52, "🔥 Iron Brazier": 38, "🛢️ Oak Barrel": 32, "🗿 Mossy Statue": 48, "⚒️ Blacksmith Anvil": 36},
            "Wildlife": {"🐦‍⬛ Black Raven": 26, "🦔 Hedgehog": 22, "🐈‍⬛ Courtyard Cat": 26, "🔮 Forest Wisp": 22},
        }
    }
}

if "garden_items" not in st.session_state:
    st.session_state.garden_items = [
        {"label": "🌳 Weeping Willow", "emoji": "🌳", "size": 68, "x": 18, "y": 48},
        {"label": "🏮 Stone Lantern", "emoji": "🏮", "size": 36, "x": 32, "y": 62},
        {"label": "🌻 Sunflower", "emoji": "🌻", "size": 42, "x": 65, "y": 58},
        {"label": "🦋 Monarch Butterfly", "emoji": "🦋", "size": 24, "x": 58, "y": 35},
    ]

top_l, top_r = st.columns([2, 1])
with top_l:
    st.title("🌿 GreenSpot: Cozy Diorama Studio")
with top_r:
    active_theme_name = st.radio("World Theme", list(THEMES.keys()), horizontal=True)

theme = THEMES[active_theme_name]
st.caption(f"**Zero-Stress Mode:** Nothing ever withers. Layer flora, props, and wildlife freely to design your scene! | Currency: **{theme['currency']}**")

left_col, right_col = st.columns([1, 2.4])

with left_col:
    st.subheader("🎨 Garden Palette")
    backdrop_name = st.selectbox("Scenic Backdrop", list(theme["backdrops"].keys()))
    category = st.radio("Category", ["Flora", "Props", "Wildlife"], horizontal=True)
    selected_item = st.selectbox("Select Item", list(theme["items"][category].keys()))
    base_size = theme["items"][category][selected_item]

    st.markdown("**Placement Coordinates (0–100%)**")
    c_x, c_y = st.columns(2)
    pos_x = c_x.slider("Left ↔ Right (X)", 5, 95, 50)
    pos_y = c_y.slider("Back ↕ Front (Y)", 20, 92, 65)
    scale = st.slider("Item Scale", 0.6, 1.8, 1.0, 0.1)

    b1, b2 = st.columns(2)
    if b1.button("➕ Place Item", use_container_width=True, type="primary"):
        emoji = selected_item.split(" ")[0]
        st.session_state.garden_items.append({
            "label": selected_item,
            "emoji": emoji,
            "size": int(base_size * scale),
            "x": pos_x,
            "y": pos_y
        })
        st.rerun()

    if b2.button("↩️ Undo Last", use_container_width=True) and st.session_state.garden_items:
        st.session_state.garden_items.pop()
        st.rerun()

    if st.button("🧹 Clear Garden", use_container_width=True):
        st.session_state.garden_items = []
        st.rerun()
with right_col:
    sorted_items = sorted(st.session_state.garden_items, key=lambda item: item["y"])

    sprites_html = ""
    for item in sorted_items:
        sprites_html += f"""
        <div title="{item['label']} ({item['x']}%, {item['y']}%)"
             style="position: absolute; left: {item['x']}%; top: {item['y']}%;
                    transform: translate(-50%, -85%); font-size: {item['size']}px;
                    filter: drop-shadow(0px 6px 4px rgba(0,0,0,0.35));
                    user-select: none; cursor: pointer; transition: transform 0.2s;">
            {item['emoji']}
        </div>
        """

    bg_css = theme["backdrops"][backdrop_name]
    canvas_html = f"""
    <div style="position: relative; width: 100%; height: 480px; border-radius: 16px;
                background: {bg_css}; border: 3px solid #2f3640; overflow: hidden;
                box-shadow: 0 10px 25px rgba(0,0,0,0.2);">
        <div style="position: absolute; top: 12px; left: 16px; background: rgba(0,0,0,0.45);
                    color: white; padding: 6px 12px; border-radius: 20px; font-family: sans-serif;
                    font-size: 13px; backdrop-filter: blur(4px);">
            {active_theme_name} • <b>{backdrop_name}</b> • {len(sorted_items)} items placed
        </div>
        {sprites_html}
    </div>
    """
    components.html(canvas_html, height=500)

    with st.expander("📋 Manage Placed Items & Share Garden Code"):
        if not st.session_state.garden_items:
            st.write("Your garden is empty—place an item from the palette on the left!")
        else:
            for idx, it in enumerate(st.session_state.garden_items):
                row1, row2 = st.columns([4, 1])
                row1.write(f"**{idx + 1}.** {it['label']} — Position: `X: {it['x']}%`, `Y: {it['y']}%`")
                if row2.button("🗑️", key=f"del_{idx}"):
                    st.session_state.garden_items.pop(idx)
                    st.rerun()

        st.divider()
        st.caption("Copy this code to save your garden or share it with a friend to visit:")
        st.code(json.dumps(st.session_state.garden_items), language="json")

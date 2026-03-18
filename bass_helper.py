import streamlit as st

# --- 核心数据配置 ---
NOTES_INTERNAL = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
NOTES_DISPLAY = ['C', 'C# / Db', 'D', 'D# / Eb', 'E', 'F', 'F# / Gb', 'G', 'G# / Ab', 'A', 'A# / Bb', 'B']

# 目标调性映射表 (原调)
TARGET_KEYS = {
    "C调": 0, "C# / Db调 (降D)": 1, "D调": 2, "D# / Eb调 (降E)": 3,
    "E调": 4, "F调": 5, "F# / Gb调 (降G)": 6, "G调": 7,
    "G# / Ab调 (降A)": 8, "A调": 9, "A# / Bb调 (降B)": 10, "B调": 11
}

# 谱面和弦指法起点映射表 (选调)
SHAPE_KEYS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}

# 贝斯4根空弦的半音值 (以C=0为基准)
BASS_STRINGS = [
    {'name': 'E弦(4)', 'val': 4},
    {'name': 'A弦(3)', 'val': 9},
    {'name': 'D弦(2)', 'val': 2},
    {'name': 'G弦(1)', 'val': 7}
]

# --- 逻辑处理函数 ---
def find_bass_positions(note_val):
    positions = []
    for string in BASS_STRINGS:
        fret = (note_val - string['val'] + 12) % 12
        positions.append(f"{string['name']} **{fret}**品")
        if fret == 0: positions.append(f"{string['name']} **12**品")
    return "， ".join(positions)

# --- 网页 UI 构建 ---
st.set_page_config(page_title="贝斯手看谱速查神器", page_icon="🎸", layout="centered")

st.title("🎸 贝斯手看谱速查神器")
st.write("照着谱子上的【原调】和【选调】选择，直接生成整首歌的贝斯对应表！")
st.markdown("---")

# ==========================================
# 第一步：选择调性
# ==========================================
st.subheader("🕵️‍♂️ 第一步：告诉程序谱子上写的啥")

col1, col2 = st.columns(2)
with col1:
    target_k = st.selectbox("1. 谱面上的【原调】是？(看 1=?)", list(TARGET_KEYS.keys()), index=3) # 默认选中降E
with col2:
    shape_k = st.selectbox("2. 谱面上的【选调】是？(看 1=?)", list(SHAPE_KEYS.keys()), index=0) # 默认选中C

# 核心推理逻辑：(目标调 - 指法调 + 12) % 12
target_val = TARGET_KEYS[target_k]
shape_val = SHAPE_KEYS[shape_k]
capo_fret = (target_val - shape_val + 12) % 12

st.markdown("<br>", unsafe_allow_html=True)
if capo_fret == 0:
    st.success("🤖 **AI推理结论**：这首歌不需要变调夹，吉他手弹的是 **标准音**！")
else:
    st.success(f"🤖 **AI推理结论**：吉他手使用了 **变调夹 {capo_fret} 品**！(整体音高 +{capo_fret})")

st.markdown("---")

# ==========================================
# 第二步：自动生成速查表
# ==========================================
st.subheader("🎵 第二步：你的专属贝斯速查表")
st.write("只需看吉他和弦的**第一个大写字母**，在下表寻找对应的贝斯发音即可。")

results = []
# 遍历所有 12 个基本音
for i, root_note in enumerate(NOTES_INTERNAL):
    # 使用上面算出来的 capo_fret 作为偏移量进行计算
    actual_val = (i + capo_fret + 24) % 12
    actual_note_display = NOTES_DISPLAY[actual_val]
    positions_str = find_bass_positions(actual_val)
    
    results.append({
        "吉他谱上的和弦根音": f"🎸 {root_note} (如 {root_note}m, {root_note}7)", 
        "贝斯实际发音 (你要弹的)": f"🔊 {actual_note_display}", 
        "贝斯指板位置 (0-12品)": positions_str
    })

# 显示表格
st.table(results)
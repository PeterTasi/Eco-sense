import streamlit as st
import numpy as np
import time
import matplotlib.pyplot as plt

# --- 1. 頁面基礎設定 ---
st.set_page_config(
    page_title="Eco-Sense [MSI EDITION]",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. MSI 電競風格 CSS ---
st.markdown("""
    <style>
        .stApp { background-color: #121212; }
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        
        
        section[data-testid="stSidebar"] * { color: #ffffff !important; }
        section[data-testid="stSidebar"] { background-color: #1a1a1a; border-right: 1px solid #444; }

        h1 { color: #00ffff !important; text-shadow: 0px 0px 15px rgba(0, 255, 255, 0.6); }
        h2, h3, h4, h5 { color: #ffffff !important; }
        
        .cyber-box {
            border: 1px solid #45a29e;
            padding: 15px;
            border-radius: 8px;
            background-color: #222222;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
            margin-bottom: 10px;
        }
        .cyber-box h5 { margin-bottom: 0px; opacity: 0.9; font-weight: bold; }
        .cyber-box h2 { margin-top: 5px; font-weight: bold; }

        .advice-box {
            border-left: 5px solid #00ffff;
            background-color: #1e2a30;
            padding: 15px;
            border-radius: 5px;
            margin-top: 10px;
        }
        
        /* 暫停模式的警告框 */
        .paused-banner {
            background-color: #aa4400;
            color: white;
            padding: 10px;
            text-align: center;
            font-weight: bold;
            border-radius: 5px;
            margin-bottom: 10px;
            border: 1px solid #ffcc00;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.8; }
            100% { opacity: 1; }
        }

        .stButton>button {
            color: white !important;
            background-color: #aa0000; 
            border: 1px solid #ff3333;
            font-size: 18px;
            font-weight: 900;
            height: 50px;
        }
    </style>
""", unsafe_allow_html=True)

# --- 3. 側邊欄控制區 ---
with st.sidebar:
    st.markdown("## 🛡️ SYSTEM CONTROL")
    st.markdown("---")
    
    # [新增] 系統總電源開關 (取代原本的 Initialize 按鈕，這樣狀態比較穩)
    system_power = st.toggle("🚀 系統電源 (SYSTEM POWER)", value=False)
    
    # [新增] 暫停鍵 (只有電源開啟時才有效)
    if system_power:
        st.markdown("### ⏯️ OPERATION")
        is_paused = st.toggle("⏸️ 暫停畫面 (FREEZE)", value=False)
    else:
        is_paused = False

    st.markdown("---")
    st.markdown("### 🔌 TARGET APPLIANCE")
    appliance_type = st.radio(
        "",
        ('Heating Element (Resistive)', 'Compressor (Inductive)', 'Gaming PC (Non-Linear)'),
        index=0
    )
    
    st.markdown("---")
    st.markdown("### ⚙️ ENGINE STATUS")
    ai_status = st.toggle("NPU ACCELERATION", value=True)
    
    if ai_status:
        st.markdown('<div style="background-color:#003300; padding:10px; border:1px solid #00ff00; text-align:center; color:#00ff00; font-weight:bold;">🟢 AI CORE ONLINE</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="background-color:#330000; padding:10px; border:1px solid #ff0000; text-align:center; color:#ff0000; font-weight:bold;">🔴 OFFLINE</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("**v3.2.0 | PAUSE FUNCTION ADDED**")

# --- 4. 核心邏輯函數 ---
def generate_cyber_data(t_offset, type_selection):
    t = np.linspace(0, 0.05, 120)
    voltage = np.sin(2 * np.pi * 60 * t + t_offset)
    noise = np.random.normal(0, 0.03, len(t))
    
    base_load = 200 + np.random.randint(-10, 10) 

    if 'Resistive' in type_selection:
        current = 0.8 * voltage + noise
        active_power = np.random.randint(1150, 1250) 
        total_power = active_power + base_load
        pf = 0.99
        advice_text = f"""
        **⚡ 高耗能警示:** 純電阻負載運作中 (瓦數: {active_power}W)
        - **佔比分析:** 電熱器佔總耗能的 **{int(active_power/total_power*100)}%**。
        - **建議:** 建議設定定時開關，避免全天候加熱。
        """
        p_heater, p_motor, p_pc, p_other = active_power, base_load * 0.4, base_load * 0.3, base_load * 0.3
    
    elif 'Inductive' in type_selection:
        current = 0.8 * np.sin(2 * np.pi * 60 * t + t_offset - np.pi/4) + noise
        active_power = np.random.randint(800, 900)
        total_power = active_power + base_load
        pf = 0.75 + np.random.normal(0, 0.01)
        pf = round(pf, 2)
        advice_text = f"""
        **🔧 馬達效率分析:** 電感性負載偵測 (瓦數: {active_power}W)
        - **效率:** 功率因數 {pf} (偏低)，虛功佔比高。
        - **建議:** 檢查風扇軸承或壓縮機散熱。
        """
        p_heater, p_motor, p_pc, p_other = base_load * 0.3, active_power, base_load * 0.4, base_load * 0.3

    else: # Gaming PC
        current = 0.5 * np.sin(2 * np.pi * 60 * t + t_offset) + 0.3 * np.sin(2 * np.pi * 180 * t + t_offset)
        current = np.clip(current, -0.6, 0.6) + noise * 1.5
        active_power = np.random.randint(450, 650)
        total_power = active_power + base_load
        pf = 0.65
        advice_text = f"""
        **🎮 電競模式偵測:** GPU 高負載運算中 (瓦數: {active_power}W)
        - **狀態:** 偵測到非線性諧波，顯示卡負載 **{np.random.randint(85, 99)}%**。
        - **建議:** 若非遊戲中，請檢查是否有背景程式佔用資源。
        """
        p_heater, p_motor, p_pc, p_other = base_load * 0.2, base_load * 0.3, active_power, base_load * 0.5

    pie_sizes = [
        max(10, p_heater + np.random.randint(-15, 15)), 
        max(10, p_motor + np.random.randint(-10, 10)), 
        max(10, p_pc + np.random.randint(-15, 15)), 
        max(10, p_other)
    ]
    
    return t, voltage, current, total_power, pf, advice_text, pie_sizes

# --- 5. 主畫面佈局 ---

st.markdown("# ECO-SENSE // EDGE MONITOR")

# 判斷是否顯示「暫停」橫幅
if is_paused:
    st.markdown('<div class="paused-banner">⏸️ SYSTEM PAUSED - DATA FROZEN FOR ANALYSIS</div>', unsafe_allow_html=True)
else:
    st.markdown("""
        <div style="background-color: #333300; border: 1px solid #ffff00; color: #ffff00; padding: 8px; border-radius: 5px; text-align: center; margin-bottom: 20px; font-family: monospace; font-weight: bold;">
            ⚠️ DEMO MODE: SYNTHETIC DATA INJECTION (模擬訊號注入中)
        </div>
    """, unsafe_allow_html=True)

# 數據指標區 (佔位符)
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
# 預設空值 (為了版面不跑版)
with kpi1: kpi1_holder = st.empty()
with kpi2: kpi2_holder = st.empty()
with kpi3: kpi3_holder = st.empty()
with kpi4: kpi4_holder = st.empty()

# 預設填充 (若未啟動)
if not system_power:
    kpi1_holder.markdown('<div class="cyber-box"><h5>⚡ POWER LOAD</h5><h2 style="color:#666">OFFLINE</h2></div>', unsafe_allow_html=True)
    kpi2_holder.markdown('<div class="cyber-box"><h5>📊 P.F. (效率)</h5><h2 style="color:#666">--</h2></div>', unsafe_allow_html=True)
    kpi3_holder.markdown('<div class="cyber-box"><h5>🌡️ RISK LEVEL</h5><h2 style="color:#666">--</h2></div>', unsafe_allow_html=True)
    kpi4_holder.markdown('<div class="cyber-box"><h5>🕒 UPTIME</h5><h2 style="color:#666">00:00:00</h2></div>', unsafe_allow_html=True)

chart_row = st.container()

st.markdown("---")
st.markdown("### 📊 AI ENERGY REPORT (即時能耗佔比)")

report_col1, report_col2 = st.columns([1, 2])
with report_col1: pie_plot = st.empty()
with report_col2: advice_area = st.empty()

# --- 6. 系統執行邏輯 ---
if system_power:
    # 建立圖表容器
    with chart_row:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("### 📈 SIGNAL SCOPE (RAW)")
            scope_plot = st.empty()
        with c2:
            st.markdown("### 🎯 AI TRAJECTORY (NPU)")
            traj_plot = st.empty()

    # 初始化變數
    if 'start_time' not in st.session_state:
        st.session_state.start_time = time.time()
        st.session_state.t_offset = 0

    # 定義「繪圖函數」 (不管是跑迴圈還是暫停，都呼叫這個來畫圖)
    def render_frame():
        t, v, i, power, pf, advice, pie_data = generate_cyber_data(st.session_state.t_offset, appliance_type)
        
        # 只有在「非暫停」時，才推進時間和波形偏移
        if not is_paused:
            st.session_state.t_offset += 0.1
            current_time = time.time() - st.session_state.start_time
        else:
            # 暫停時，保持在當下的時間
            current_time = time.time() - st.session_state.start_time 
            
        # 更新 HUD
        kpi1_holder.markdown(f'<div class="cyber-box"><h5>⚡ POWER LOAD</h5><h2 style="color:#ff4b4b">{power} W</h2></div>', unsafe_allow_html=True)
        kpi2_holder.markdown(f'<div class="cyber-box"><h5>📊 P.F. (效率)</h5><h2 style="color:#45a29e">{pf}</h2></div>', unsafe_allow_html=True)
        
        if power > 1000 and 'Resistive' in appliance_type:
             kpi3_holder.markdown('<div class="cyber-box" style="border:1px solid red"><h5>🌡️ RISK LEVEL</h5><h2 style="color:red; font-weight:900; animation: blink 1s infinite;">WARNING</h2></div>', unsafe_allow_html=True)
        else:
             kpi3_holder.markdown('<div class="cyber-box"><h5>🌡️ RISK LEVEL</h5><h2 style="color:#66ff66">SAFE</h2></div>', unsafe_allow_html=True)
            
        time_str = time.strftime("%H:%M:%S", time.gmtime(current_time))
        kpi4_holder.markdown(f'<div class="cyber-box"><h5>🕒 UPTIME</h5><h2 style="color:#ffffff">{time_str}</h2></div>', unsafe_allow_html=True)

        # 繪圖 1: 波形
        fig1, ax1 = plt.subplots(figsize=(6, 3.5))
        ax1.plot(t, v, color='#00ff00', linewidth=1.5, label='V', alpha=0.9) 
        ax1.plot(t, i, color='#ff3333', linewidth=1.5, label='I', alpha=0.9)
        ax1.set_ylim(-1.5, 1.5)
        ax1.set_facecolor('#111111') 
        fig1.patch.set_facecolor('#121212')
        ax1.grid(color='#333333', linestyle='--')
        ax1.tick_params(colors='#ffffff')
        for spine in ax1.spines.values(): spine.set_edgecolor('#666666')
        scope_plot.pyplot(fig1)
        plt.close(fig1)

        # 繪圖 2: 軌跡
        fig2, ax2 = plt.subplots(figsize=(6, 3.5))
        if ai_status:
            ax2.scatter(v, i, s=20, c='#00ffff', alpha=0.8, edgecolors='white', linewidth=0.5)
            ax2.set_title(f"Target Identified: {appliance_type.split(' ')[0]}", color='#00ffff', fontsize=14, weight='bold')
        else:
            ax2.scatter(v, i, s=15, c='#666', alpha=0.3)
            ax2.text(0, 0, "AI OFFLINE", ha='center', va='center', color='#ff3333', fontsize=20, weight='bold')

        ax2.set_xlim(-1.5, 1.5)
        ax2.set_ylim(-1.5, 1.5)
        ax2.set_facecolor('#111111')
        fig2.patch.set_facecolor('#121212')
        ax2.grid(color='#333333')
        ax2.tick_params(colors='#ffffff')
        for spine in ax2.spines.values(): spine.set_edgecolor('#666666')
        traj_plot.pyplot(fig2)
        plt.close(fig2)

        # 繪圖 3: 圓餅圖
        fig3, ax3 = plt.subplots(figsize=(4, 3))
        labels = ['Heater', 'Motor', 'PC', 'Other']
        colors = ['#ff4b4b', '#45a29e', '#66fcf1', '#c5c6c7']
        explode = (0.05, 0.05, 0.05, 0.05)
        wedges, texts, autotexts = ax3.pie(pie_data, labels=labels, autopct='%1.0f%%', startangle=90, colors=colors, explode=explode, textprops=dict(color="w", weight='bold'))
        ax3.set_facecolor('#121212')
        fig3.patch.set_facecolor('#121212')
        fig3.suptitle("Real-time Load Distribution", color="white", fontsize=11, weight='bold')
        pie_plot.pyplot(fig3)
        plt.close(fig3)

        # 文字建議
        advice_area.markdown(f'<div class="advice-box"><h4 style="color:#00ffff">💡 AI Consultant (節能顧問)</h4><p style="color:#dddddd; font-size:16px;">{advice}</p></div>', unsafe_allow_html=True)


    # --- 狀態控制與迴圈 ---
    
    if is_paused:
        # 暫停模式：只畫一張圖，然後不迴圈 (Static Frame)
        render_frame()
        # 為了防止腳本直接結束導致 UI 消失，稍微 sleep 一下保持狀態
        time.sleep(0.1) 
    else:
        # 執行模式：無限迴圈 (Continuous Loop)
        while True:
            render_frame()
            time.sleep(0.1)

else:
    # 當系統電源關閉時，重置時間
    if 'start_time' in st.session_state:
        del st.session_state.start_time
    st.info("👈 請在左側開啟 [系統電源] 以啟動 Eco-Sense 監測")
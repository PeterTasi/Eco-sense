import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 設定畫布
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Eco-Sense: Edge AI Real-time Analysis (Simulation)', fontsize=16)

# 模擬數據參數
x_data = []
y_data = []

def generate_wave(t, appliance_type):
    """模擬不同家電的電流波形"""
    voltage = np.sin(2 * np.pi * 60 * t) # 60Hz 電壓
    
    if appliance_type == 'Resistive (Heater)': # 電阻性 (直線)
        current = 0.8 * voltage + np.random.normal(0, 0.02, len(t))
    elif appliance_type == 'Inductive (Fan)': # 電感性 (橢圓)
        current = 0.8 * np.sin(2 * np.pi * 60 * t - np.pi/4) + np.random.normal(0, 0.02, len(t))
    elif appliance_type == 'Non-Linear (PC)': # 非線性 (扭曲)
        # 模擬電腦電源供應器的諧波
        current = 0.5 * np.sin(2 * np.pi * 60 * t) + 0.3 * np.sin(2 * np.pi * 180 * t) 
        current = np.clip(current, -0.6, 0.6) # 截波失真
        current += np.random.normal(0, 0.05, len(t))
    return voltage, current

def update(frame):
    ax1.clear()
    ax2.clear()
    
    # 模擬時間軸
    t = np.linspace(0, 0.05, 500) # 3個週期
    
    # 每 100 幀切換一次模擬的家電
    cycle = (frame // 50) % 3
    types = ['Resistive (Heater)', 'Inductive (Fan)', 'Non-Linear (PC)']
    current_type = types[cycle]
    
    v, i = generate_wave(t, current_type)
    
    # 左圖：時域波形 (Time Domain)
    ax1.plot(t, v, 'b', label='Voltage (V)')
    ax1.plot(t, i, 'r', label='Current (I)')
    ax1.set_title(f'Real-time Signal: {current_type}')
    ax1.legend(loc='upper right')
    ax1.set_ylim(-1.5, 1.5)
    ax1.grid(True)
    
    # 右圖：V-I 軌跡 (V-I Trajectory) - 這就是你們海報的重點
    ax2.plot(v, i, 'g.')
    ax2.set_title(f'V-I Feature Extraction: {current_type}')
    ax2.set_xlabel('Voltage')
    ax2.set_ylabel('Current')
    ax2.set_xlim(-1.2, 1.2)
    ax2.set_ylim(-1.2, 1.2)
    ax2.grid(True)

ani = FuncAnimation(fig, update, frames=range(2000), interval=50)
plt.show()
from windfreak import SynthHD
from time import sleep

# 连接设备
synth = SynthHD('COM3')
synth.init()
ch = synth[0]

# ========== 通道 0 设置 ==========
print('>>> 设置通道 0')
ch.frequency = 200.0e6          # 200 MHz
ch.power = -10.0                # -10 dBm
ch.phase = 45.0                 # 45° 相位
ch.enable = True                # 打开输出 (RF + PA + PLL)
sleep(0.3)                      # 等 PLL 锁定

# ========== 锁定状态检查 ==========
print('\n>>> PLL 锁定状态')
locked = ch.lock_status
calib  = ch.calibrated
print(f'  通道0 - PLL 锁定:   {"已锁定 ✓" if locked else "未锁定 ✗"}')
print(f'  通道0 - 校准状态:   {"已校准 ✓" if calib  else "未校准 ✗"}')
print(f'  通道0 - RF 输出:    {"开启" if ch.rf_enable else "关闭"}')
print(f'  通道0 - PA 功放:    {"开启" if ch.pa_enable else "关闭"}')
print(f'  通道0 - PLL 使能:   {"开启" if ch.pll_enable else "关闭"}')

# ========== 设备状态 ==========
print('\n>>> 设备状态')
print(f'  通道0 功率:  {ch.power:.2f} dBm')
print(f'  通道0 频率:  {ch.frequency/1e6:.3f} MHz')
print(f'  设备温度:    {synth.temperature:.1f} °C')

# ========== 触发模式 ==========
print('\n>>> 触发模式')
for i, mode in enumerate(synth.trigger_modes):
    print(f'    [{i}] {mode}')
synth.trigger_mode = 'rf enable'
print(f'  当前: {synth.trigger_mode}')

# ========== 参考源 ==========
print('\n>>> 参考源')
synth.reference_mode = 'internal 27mhz'
synth.reference_frequency = 10e7  # 100 MHz
print(f'  模式:     {synth.reference_mode}')
print(f'  外参频率: {synth.reference_frequency/1e6:.1f} MHz')

# ========== 保存 ==========
synth.save()
print('\n>>> 已保存到 EEPROM')

# 关闭输出，复位
ch.enable = False
synth.init()
synth.close()
print('>>> 设备已复位，连接已关闭')

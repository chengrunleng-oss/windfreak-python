# -*- coding: utf-8 -*-
"""
windfreak SynthHD PRO v2 全功能演示
设备：序列号 2167, 固件 v3.29, 硬件 v2.10
频率范围：10 MHz ~ 24 GHz, 功率范围：-70 ~ +20 dBm
"""
from windfreak import SynthHD
from time import sleep
import sys


def separator(title):
    print(f"\n{'='*50}")
    print(f"  {title}")
    print(f"{'='*50}")


try:
    synth = SynthHD('COM3')

    # =====================================================
    # 1. 设备信息
    # =====================================================
    separator('1. 设备信息')
    print(f'  型号:         {synth.model}')
    print(f'  型号类型:     {synth.model_type}')
    print(f'  序列号:       {synth.serial_number}')
    print(f'  固件版本:     {synth.firmware_version}')
    print(f'  硬件版本:     {synth.hardware_version}')
    print(f'  当前温度:     {synth.temperature:.1f} °C')

    # =====================================================
    # 2. 参考源配置
    # =====================================================
    separator('2. 参考源配置')
    print(f'  可选模式: {synth.reference_modes}')

    # 内置 27MHz 参考源（默认）
    synth.reference_mode = 'internal 27mhz'
    print(f'  当前模式: {synth.reference_mode}')

    # 外部参考源（如接 10MHz 氢钟）
    # synth.reference_mode = 'external'
    # synth.reference_frequency = 10e6   # 10 MHz
    # print(f'  外部参考频率: {synth.reference_frequency / 1e6:.1f} MHz')

    # =====================================================
    # 3. 触发模式
    # =====================================================
    separator('3. 触发模式')
    print(f'  可选模式:')
    for i, mode in enumerate(synth.trigger_modes):
        print(f'    [{i}] {mode}')
    synth.trigger_mode = 'disabled'
    print(f'  当前模式: {synth.trigger_mode}')

    # =====================================================
    # 4. 通道 0 — 基础参数
    # =====================================================
    separator('4. 通道 0 — 基础参数')

    ch = synth[0]

    # 4.1 频率
    f_range = ch.frequency_range
    print(f'  频率范围: {f_range["start"]/1e6:.1f} ~ {f_range["stop"]/1e9:.1f} GHz, 步进 {f_range["step"]:.1f} Hz')
    ch.frequency = 2.0e9   # 2 GHz
    print(f'  设置频率:  {ch.frequency/1e9:.6f} GHz')

    # 4.2 功率
    p_range = ch.power_range
    print(f'  功率范围: {p_range["start"]:.1f} ~ {p_range["stop"]:.1f} dBm, 步进 {p_range["step"]:.2f} dBm')
    ch.power = -10.0
    print(f'  设置功率:  {ch.power:.2f} dBm')

    # 4.3 相位
    ph_range = ch.phase_range
    print(f'  相位范围: {ph_range["start"]:.1f}° ~ {ph_range["stop"]:.1f}°, 步进 {ph_range["step"]:.3f}°')
    ch.phase = 45.0
    print(f'  设置相位:  {ch.phase:.3f}°')

    # 4.4 Channel Spacing（v2 特有）
    cs_range = ch.channel_spacing_range
    print(f'  通道间隔范围: {cs_range["start"]:.1f} ~ {cs_range["stop"]:.1f} Hz')
    ch.channel_spacing = 100.0   # 100 Hz
    print(f'  通道间隔:     {ch.channel_spacing:.1f} Hz')

    # 4.5 VGA DAC
    vga_range = ch.vga_dac_range
    print(f'  VGA DAC 范围: {vga_range["start"]} ~ {vga_range["stop"]}')
    ch.vga_dac = 2000
    print(f'  VGA DAC 值:   {ch.vga_dac}')

    # 4.6 温度补偿
    print(f'  温度补偿模式: {ch.temp_compensation_modes}')
    ch.temp_compensation_mode = '10 sec'
    print(f'  当前补偿:     {ch.temp_compensation_mode}')

    # 4.7 使能输出（RF + PA + PLL 全部打开）
    print(f'\n  --- 使能通道 0 输出 ---')
    ch.enable = True
    sleep(0.5)
    print(f'  RF 使能:   {ch.rf_enable}')
    print(f'  PA 使能:   {ch.pa_enable}')
    print(f'  PLL 使能:  {ch.pll_enable}')
    print(f'  PLL 锁定:  {ch.lock_status}')
    print(f'  校准状态:  {ch.calibrated}')

    # 4.8 关闭输出
    ch.enable = False
    print(f'\n  关闭输出后:')
    print(f'  RF 使能:   {ch.rf_enable}')
    print(f'  PA 使能:   {ch.pa_enable}')
    print(f'  PLL 使能:  {ch.pll_enable}')

    # =====================================================
    # 5. 通道 1 — 独立控制
    # =====================================================
    separator('5. 通道 1 — 独立控制')
    ch1 = synth[1]
    ch1.frequency = 3.5e9
    ch1.power = -20.0
    ch1.phase = 90.0
    print(f'  通道0 频率: {synth[0].frequency/1e9:.3f} GHz (不变)')
    print(f'  通道1 频率: {ch1.frequency/1e9:.3f} GHz')
    print(f'  通道1 功率: {ch1.power:.2f} dBm')
    print(f'  通道1 相位: {ch1.phase:.3f}°')

    # =====================================================
    # 6. 扫频 (Sweep)
    # =====================================================
    separator('6. 扫频调制 (Sweep)')
    print(f'  扫频类型: {{0: linear, 1: tabular}}')
    synth.sweep_type = 0   # 线性扫频
    print(f'  当前类型: linear')

    synth.sweep_freq_low = 1.0e9     # 起始 1 GHz
    synth.sweep_freq_high = 2.0e9    # 终止 2 GHz
    synth.sweep_freq_step = 10.0e6   # 步进 10 MHz
    synth.sweep_time_step = 10.0     # 每步 10 ms
    synth.sweep_power_low = -30.0    # 功率下限
    synth.sweep_power_high = -10.0   # 功率上限
    synth.sweep_direction = 0        # 方向
    print(f'  扫频范围: {synth.sweep_freq_low/1e9:.2f} ~ {synth.sweep_freq_high/1e9:.2f} GHz')
    print(f'  步进: {synth.sweep_freq_step/1e6:.1f} MHz, 时间步: {synth.sweep_time_step} ms')
    print(f'  功率范围: {synth.sweep_power_low:.1f} ~ {synth.sweep_power_high:.1f} dBm')

    # 差分扫频（两个通道之间）
    # synth.sweep_diff_freq = 50e6    # 50 MHz 差频
    # synth.sweep_diff_meth = 0

    # 启用（取消注释会真正触发扫频）
    # synth.sweep_enable = True
    # sleep(2)
    synth.sweep_enable = False
    print(f'  扫频启用: {synth.sweep_enable}')

    # =====================================================
    # 7. AM 幅度调制
    # =====================================================
    separator('7. AM 幅度调制')
    synth.am_time_step = 50     # 时间步长 50 μs
    synth.am_num_samples = 100  # 每个 burst 100 个采样点
    print(f'  时间步长: {synth.am_time_step} μs')
    print(f'  采样点数: {synth.am_num_samples}')

    # 写入 AM 查找表 — 第0行设为 -5 dBm
    synth.am_lookup_table = (0, -5.0)
    print(f'  查找表[0]: -5.0 dBm')

    # synth.am_enable = True
    synth.am_enable = False
    print(f'  AM 启用: {synth.am_enable}')

    # =====================================================
    # 8. 脉冲调制 (Pulse Modulation)
    # =====================================================
    separator('8. 脉冲调制')
    synth.pulse_on_time = 100     # 100 μs 脉宽
    synth.pulse_off_time = 200    # 200 μs 关断
    synth.pulse_num_rep = 10      # 重复 10 次
    synth.pulse_invert = False    # 不反转极性
    print(f'  On 时间:     {synth.pulse_on_time} μs')
    print(f'  Off 时间:    {synth.pulse_off_time} μs')
    print(f'  重复次数:    {synth.pulse_num_rep}')
    print(f'  极性反转:    {synth.pulse_invert}')

    # 单次触发
    # synth.pulse_single()
    # 连续脉冲
    # synth.pulse_mod_enable = True
    synth.pulse_mod_enable = False
    print(f'  脉冲启用:    {synth.pulse_mod_enable}')

    # 双脉冲模式
    synth.dual_pulse_mod_enable = False
    print(f'  双脉冲模式:  {synth.dual_pulse_mod_enable}')

    # =====================================================
    # 9. FM 频率调制
    # =====================================================
    separator('9. FM 频率调制')
    synth.fm_frequency = 100      # 调制频率
    synth.fm_deviation = 1000     # 频偏
    synth.fm_num_samples = 200    # 采样点数
    synth.fm_mod_type = 0         # 调制类型
    print(f'  调制频率: {synth.fm_frequency}')
    print(f'  频偏:     {synth.fm_deviation}')
    print(f'  采样点数: {synth.fm_num_samples}')

    # synth.fm_enable = True
    synth.fm_enable = False
    print(f'  FM 启用: {synth.fm_enable}')

    # =====================================================
    # 10. 设备重置 & 保存
    # =====================================================
    separator('10. 重置 & 保存')
    synth.init()   # 恢复到安全状态
    print('  已执行 synth.init()，设备回到安全状态')

    # 保存到 EEPROM（断电不丢失）
    # synth.save()
    # print('  已保存到 EEPROM')

    # =====================================================
    # 11. 温度监控
    # =====================================================
    separator('11. 温度监控')
    print(f'  当前设备温度: {synth.temperature:.2f} °C')

    # =====================================================
    # 完成
    # =====================================================
    separator('Demo 完成')
    print('  所有功能演示完毕，设备已复位。')
    synth.close()

except KeyboardInterrupt:
    print('\n用户中断')
    sys.exit(0)
except Exception as e:
    print(f'\n错误: {e}')
    sys.exit(1)

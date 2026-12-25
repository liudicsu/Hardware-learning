# Month 1 examples / 第 1 个月示例

## python-terminal/

`ohm.py`, `resistors.py` and `log.py` from the lesson **Python & the terminal** (Python 与终端). Plain Python 3.9+, no packages, no hardware.
无需安装任何包，也不需要硬件，Python 3.9 及以上即可。

```bash
cd examples/month-1/python-terminal
python3 ohm.py current --volts 5 --ohms 220            # 22.7 mA
python3 ohm.py divider --vin 5 --r1 10000 --r2 4700    # 1.599 V
python3 resistors.py
python3 log.py                                         # writes measurements.json here
```

Check every quoted output at once (runs in a temporary folder, leaves nothing behind):
一次性核对课程里引用的全部输出（在临时目录运行，不留文件）：

```bash
examples/month-1/check.sh
```

The legacy python-terminal examples are real program runs. / 原 python-terminal 示例是电脑上的程序运行。

## Batch-5 PR1 / 第5批 PR1

`bench-multimeter/dmm_uncertainty_toy.py`: standard-library synthetic simulation, no hardware; expected output in `expected/dmm_uncertainty_toy.txt`, included in `check.sh`. / 标准库合成仿真，不是硬件测量，输出由 `check.sh` 核对。

## bench-multimeter/ — Kelvin four-wire / 开尔文四线

`bench-multimeter/kelvin_four_wire_sense_toy.py`: standard-library synthetic DC model of two-wire vs Kelvin (four-terminal) resistance measurement, no hardware; expected output in `expected/kelvin_four_wire_sense_toy.txt`, included in `check.sh`. / 标准库合成直流模型，对比两线法与开尔文四线法，不是硬件测量，输出由 `check.sh` 核对。

## python-terminal/ — Nyquist and aliasing / 奈奎斯特与混叠

`python-terminal/nyquist_aliasing_toy.py`: standard-library synthetic sampling model (ideal samples, plain DFT) comparing a 50 Hz rate, 200 Hz with an anti-alias prefilter and 200 Hz without one; no hardware; expected output in `expected/nyquist_aliasing_toy.txt`, included in `check.sh`. / 标准库合成采样模型（理想采样、普通 DFT），比较 50 Hz、带抗混叠前置滤波的 200 Hz 与不滤波的 200 Hz；不是硬件测量，输出由 `check.sh` 核对。

## components/ — Bridge rectifier and ripple / 整流桥与纹波

`components/bridge_rectifier_ripple_toy.py`: standard-library synthetic model of a half-wave rectifier, a four-diode bridge and the bridge without its smoothing capacitor (ideal diodes plus forward drop, forward Euler on the capacitor node); no mains or hardware; expected output in `expected/bridge_rectifier_ripple_toy.txt`, included in `check.sh`. / 标准库合成模型，比较半波整流、四二极管整流桥和不接滤波电容的整流桥（理想二极管加正向压降，电容节点用前向欧拉积分）；不接市电、不是硬件测量，输出由 `check.sh` 核对。

## bench-multimeter/ — True RMS vs average-responding / 真有效值与平均值响应

`bench-multimeter/true_rms_vs_average_responding_toy.py`: standard-library synthetic sampled-waveform model of a true-RMS estimator, a sine-calibrated average-responding meter and a peak/sqrt(2) sine assumption; no hardware; expected output in `expected/true_rms_vs_average_responding_toy.txt`, included in `check.sh`. / 标准库合成采样波形模型，比较真有效值、按正弦校准的平均值响应表和峰值/√2 的正弦假设；不是硬件测量，输出由 `check.sh` 核对。

## components/ — Zener shunt and LDO headroom / 齐纳并联稳压与 LDO 压差裕量

`components/zener_shunt_ldo_headroom_toy.py`: standard-library synthetic DC model of a Zener shunt regulator, an LDO stand-in with a declared headroom, and an uncapped shunt; no hardware; expected output in `expected/zener_shunt_ldo_headroom_toy.txt`, included in `check.sh`. / 标准库合成直流模型，比较齐纳并联稳压、带声明压差裕量的 LDO 替身和无串联电阻的齐纳；不是硬件测量，输出由 `check.sh` 核对。

## Batch-21 PR1 / 第21批 PR1

`components/peukert_rate_capacity_toy.py`: standard-library synthetic constant-current discharge (nameplate clock vs Peukert vs k = 1 vs a high-current cap) on a shared 100 Ah / 20 h rating, no hardware; expected output in `expected/peukert_rate_capacity_toy.txt`, included in `check.sh`. Real pack 本页未运行. / 标准库合成的恒流放电（铭牌时钟、Peukert、k = 1、大电流上限），不是电池实测，输出由 `check.sh` 核对。

## soldering/ — Crimp or solder, and strain relief / 压接还是焊接，以及应力释放

`soldering/crimp_vs_solder_strain_relief_toy.py`: standard-library synthetic strand-fatigue and contact-resistance stand-in comparing an unrelieved solder joint, a correctly sized crimp, an under-crimp and a solder joint with strain relief on shared strand and contact draws; no hardware; expected output in `expected/crimp_vs_solder_strain_relief_toy.txt`, included in `check.sh`. Real crimp tool / IPC-A-610 inspection 本页未运行. / 标准库合成的线股疲劳与接触电阻替身，比较无应力释放的焊点、尺寸合适的压接、压接不足和加应力释放的焊点；不是压接实测，输出由 `check.sh` 核对。

## ohms-law/ — Y-Δ / Δ-Y network reduction / 两端子网络的 Y-Δ / Δ-Y 化简

`ohms-law/ydelta_network_reduction_toy.py`: standard-library synthetic DC reduction of two-terminal resistor networks, comparing series-parallel only, official Y-Δ then series-parallel, and swapped-direction formulae; no hardware; expected output in `expected/ydelta_network_reduction_toy.txt`, included in `check.sh`. Real breadboard / DMM 本页未运行. / 标准库合成的两端子电阻网络直流化简，比较只做串并联、官方 Y-Δ 再串并联、以及方向接反的公式；不是硬件测量，输出由 `check.sh` 核对。

`ohms-law/max_power_transfer_toy.py`: standard-library synthetic maximum power transfer model separating DC (`V_S = 100 V`, no `1/2` factor) and AC peak-phasor (`|V_S| = 10 V` peak, `1/2` factor) conventions across conjugate matching, naive `R_L = R_S`, resistive magnitude matching `R_L = |Z_S|`, and 10× impedance bridging under fixed-source, narrowband, and wideband detuned regimes; no hardware; expected output in `expected/max_power_transfer_toy.txt`, included in `check.sh`. Real bench supply / RF generator 本页未运行. / 标准库合成的最大功率传输模型，明确区分直流（`V_S = 100 V`，无 `1/2` 系数）与交流峰值相量（`|V_S| = 10 V` 峰值，含 `1/2` 系数）约定，在固定内阻直流、窄带与宽带失谐交流三种工况下比较共轭匹配、朴素 `R_L = R_S`、纯阻模值匹配 `R_L = |Z_S|` 与 10× 阻抗桥接；不是硬件测量，输出由 `check.sh` 核对。

`python-terminal/monotonic_vs_wallclock_timeout_toy.py`: standard-library synthetic timeout model on wrapped clocks, comparing a `time.time()` stand-in, a `time.monotonic()` stand-in, and a wrong use of a monotonic absolute as an epoch stamp; jumps are injected inside the toy; no live NTP or `clock_settime`; expected output in `expected/monotonic_vs_wallclock_timeout_toy.txt`, included in `check.sh`. Live NTP / clock_settime 本页未运行. / 标准库合成的超时模型，在包装时钟上比较 `time.time()` 替身、`time.monotonic()` 替身，以及把单调时钟绝对值误当成纪元戳的用法；跳动在玩具内部注入；不是现场 NTP 或 `clock_settime`，输出由 `check.sh` 核对。

## bench-multimeter/ — Type A standard uncertainty of the mean / 样本均值的 A 类标准不确定度

`bench-multimeter/type_a_mean_uncertainty_toy.py`: standard-library synthetic Type A standard uncertainty of the mean from n independent observations, contrasted with a Type-B L/sqrt(3) term that is not computed from this series and with treating the observation sample sd as if it were u of the mean; no hardware; expected output in `expected/type_a_mean_uncertainty_toy.txt`, included in `check.sh`. Real DMM / calibration laboratory 本页未运行. / 标准库合成的样本均值 A 类标准不确定度，对照不是从本串观测计算的 B 类 L/√3 项，以及把观测样本标准差误当成均值不确定度的用法；不是硬件测量，输出由 `check.sh` 核对。

`bench-multimeter/keysight_ac_out_of_band_error_toy.py`: standard-library synthetic print of official Keysight AN 5988-5513 Table 1 out-of-band crest-factor error cells, f1 identities, the CF=3 / 111 μs / 1000 Hz worked example, CF≤10 validity, and Table 2 input-resistance rows; crest-only and CF>10 arms lose as pre-declared; no hardware; expected output in `expected/keysight_ac_out_of_band_error_toy.txt`, included in `check.sh`. Real Keysight 34461A / Truevolt 本页未运行. / 标准库合成打印官方 Keysight AN 5988-5513 表 1 带外峰值因数误差、f1、CF=3 / 111 μs / 1000 Hz 例题、CF≤10 有效性与表 2 输入电阻行；只看峰值因数与 CF>10 的臂按预先声明输掉；不是硬件测量，输出由 `check.sh` 核对。

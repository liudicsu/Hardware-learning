# 12.1 CAN-FD bit timing & Transmitter Delay Compensation (TDC)

Pure Python standard-library toy model (`canfd_bittiming_tdc_toy.py`) reproducing the integer bit-timing search and Transmitter Delay Compensation offset calculation in Linux SocketCAN (`drivers/net/can/dev/calc_bittiming.c` and `include/linux/can/bittiming.h` at `torvalds/linux` commit `b5746b3e8ea4a8a4df776e0864322028d4f5e4b1`), plus a deterministic 5-seed CRN eye-margin comparison across three transceiver-delay regimes.

纯 Python 标准库玩具模型（`canfd_bittiming_tdc_toy.py`），复现 Linux SocketCAN（`torvalds/linux` 提交 `b5746b3e8ea4a8a4df776e0864322028d4f5e4b1` 的 `calc_bittiming.c` 与 `bittiming.h`）的整数位时序搜索与发送器延迟补偿（TDC）偏移计算，并在三种收发器环路延迟工况下用 5 组共享随机数种子比较眼图采样裕量。

## Run / 运行

```bash
python3 canfd_bittiming_tdc_toy.py
```

Or compare byte-for-byte with `../expected/canfd_bittiming_tdc_toy.txt` from the repository root:

```bash
bash examples/month-12/check.sh
```

All Monte Carlo outputs are simulated toy outputs, not measurements on a physical CAN-FD bus or transceiver.
所有蒙特卡洛结果均为仿真玩具输出，不是真实 CAN-FD 总线或收发器的实测波形。

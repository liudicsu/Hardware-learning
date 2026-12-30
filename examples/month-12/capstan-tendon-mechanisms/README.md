# 12.2 Capstan drives & tendon-driven mechanisms

Pure Python standard-library toy model (`capstan_tendon_toy.py`) computing Euler-Eytelwein capstan and guide-routing checkpoints (C1-C6) and running a deterministic 5-seed CRN comparison of three antagonistic tendon pretension arms across nominal, high-load, and creep-relaxation regimes.

纯 Python 标准库玩具模型（`capstan_tendon_toy.py`），计算 Euler-Eytelwein 绞盘与导向检核点（C1-C6），并在名义、高负载与蠕变松弛三种工况下，用 5 组共享随机数种子比较三种拮抗腱预紧方案。

## Run / 运行

```bash
python3 capstan_tendon_toy.py
```

Or compare byte-for-byte with `../expected/capstan_tendon_toy.txt` from the repository root:

```bash
bash examples/month-12/check.sh
```

All Monte Carlo outputs are simulated toy outputs, not measurements on a physical capstan drive or tendon mechanism.
所有蒙特卡洛结果均为仿真玩具输出，不是真实绞盘驱动或腱传动机构的实测数据。

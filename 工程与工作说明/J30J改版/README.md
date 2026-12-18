# 采集配电板 · J30J 六层 BZ 评审版

[六层工程](J30J-BZ-6L.epro2) · [完整评审包](J30J-BZ-review.zip) · [交付说明](BZ-交付说明.md) · [针脚表](pinout.csv)

完整评审包包含整板和连接器 STEP 文件、原理图与 PCB 网表快照、四层 BM 及六层 BY 回退工程和 SHA-256 校验清单。解压后按交付说明核对叠层，重新铺铜并运行 DRC。

## CAN1 与 CAN2

[差分规则](BZ-rules.json) · [长度记录](BZ-CAN.csv) · [间距对比](BZ-spacing.csv) · [整段走线](BZ-CAN.png)

![CAN1 出线调整前后](BZ-compare.png)

本版按 35 μm 铜厚评审，120 Ω 为差分设计目标。制板前须确认实际叠层、阻抗、隔离和装配要求，尚未完成实物验证。

可在本目录用 Python 运行 `scoreBZ.py` 复算 BY 和 BZ 的线距统计。依赖 NumPy、SciPy 和 Shapely 2，并使用两个版本的 PCB 源文件。

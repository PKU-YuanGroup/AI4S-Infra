---
id: "skill_3d663649e1145666b312e534e39398d5"
name: "qe-migration"
description: "Use when Quantum ESPRESSO is requested for 迁移能垒（对周期展开后的端点做弹性带并求正反向势垒）。"
category: "molecular_design"
visibility: "public"
starting-prompt: "使用 Quantum ESPRESSO 完成迁移能垒，根据输入选择设置，检查结果并导出图和数据。"
---

# Quantum ESPRESSO · 迁移能垒

## When to Use This Skill

目标为迁移能垒。对周期展开后的端点做弹性带并求正反向势垒。已有兼容结果时从解析或复核开始。

## Inputs

使用 pw.x 输入和 UPF 中适用的文件，附目标工况、精度和资源限制。确认输入足以完成“对周期展开后的端点做弹性带并求正反向势垒”所需的分析。

## Operating rules

依据周期性、磁序和目标误差选择基组或赝势、截断及采样，分别检验尺寸与数值收敛。 尊重用户指定条件，记录所选参数及依据。先确认实际安装版本、模块、许可与辅助工具。下列入口按实际版本调整。

## Workflow

1. **准备输入。** 为每个工况建立独立目录，核对输入单位和参考状态。优先核对 neb.x 的输入与输出约定。

   **VERIFICATION:** 保存输入副本及标识，确认目标程序能读取，记录缺失字段。

2. **配置 Quantum ESPRESSO。** 核对 ATOMIC_SPECIES 与晶格单位。pw.x 写入独立 prefix 和 outdir，后处理读取同一保存目录。核对 JOB DONE 与电子收敛，保留原始 Ry 单位。

   **VERIFICATION:** 核对实际执行模块与所选工况，保留日志或操作记录，排除旧结果。

3. **完成迁移能垒。** 对周期展开后的端点做弹性带并求正反向势垒。保存中间数据、原始量和处理后的结果。涉及比较时保持统一参考和单位。

   **VERIFICATION:** 两势垒之差等于终初态能差。若不满足，定位对应输入或计算阶段并单独复算。

4. **可视化与交付。** 用VMD 或 VESTA 检查结构和网格，谱线或能量图用可用绘图工具展示迁移能垒结果。标明对象、单位、图例及数据来源，保存视角或绘图设置。

   **VERIFICATION:** 从磁盘回读结果并逐项核对图中标签、代表值或对象数量。记录尚未验证的部分。

## Outputs

- results/migration.json 保存迁移能垒结果、定义、单位、原始文件位置和专项检查结论。序列数据另存 results/migration.csv。
- results/figures/migration.png 保存结果图，results/raw/ 保留输入、原生输出和日志。
- results/method_selection.json 保存软件版本、参数及理由。results/run_manifest.json 记录执行步骤、文件清单与状态。

## Common Issues

| 问题 | 处理 |
|---|---|
| 模块缺失或无法读取输入 | 核对版本与格式，必要时转换后复查单位。无法完成时记录 not_computable 和原因 |
| 专项复核未通过 | 回查“对周期展开后的端点做弹性带并求正反向势垒”对应的原始记录，保留失败结果并标明不确定性 |

## References

[Quantum ESPRESSO 官方资料](https://www.quantum-espresso.org/Doc/INPUT_PW.html)

---
id: "skill_dbb5746892605589b4e8fcef4718b3cd"
name: "ansys-joule"
description: "Use when ANSYS is requested for 焦耳热耦合（将导电损耗传入热场并迭代温度相关电导率）。"
category: "general"
visibility: "public"
starting-prompt: "使用 ANSYS 完成焦耳热耦合，根据输入选择设置，检查结果并导出图和数据。"
---

# ANSYS · 焦耳热耦合

## When to Use This Skill

目标为焦耳热耦合。将导电损耗传入热场并迭代温度相关电导率。已有兼容结果时从解析或复核开始。

## Inputs

使用 几何、材料表和工况 中适用的文件，附目标工况、精度和资源限制。确认输入足以完成“将导电损耗传入热场并迭代温度相关电导率”所需的分析。

## Operating rules

按材料本构、几何尺度与载荷选择单元和网格，局部加密并比较目标量变化。 尊重用户指定条件，记录所选参数及依据。先确认实际安装版本、模块、许可与辅助工具。下列入口按实际版本调整。

## Workflow

1. **准备输入。** 为每个工况建立独立目录，核对输入单位和参考状态。

   **VERIFICATION:** 保存输入副本及标识，确认目标程序能读取，记录缺失字段。

2. **配置 ANSYS。** Mechanical 处理结构与热，Fluent 处理流动，Maxwell 处理电磁，跨场检查数据传递。核实目标模块许可并保存工程、网格与求解日志。

   **VERIFICATION:** 核对实际执行模块与所选工况，保留日志或操作记录，排除旧结果。

3. **完成焦耳热耦合。** 将导电损耗传入热场并迭代温度相关电导率。保存中间数据、原始量和处理后的结果。涉及比较时保持统一参考和单位。

   **VERIFICATION:** 核对电功率与发热积分。若不满足，定位对应输入或计算阶段并单独复算。

4. **可视化与交付。** 用ANSYS 原生视图或数据导出功能展示焦耳热耦合结果。标明对象、单位、图例及数据来源，保存视角或绘图设置。

   **VERIFICATION:** 从磁盘回读结果并逐项核对图中标签、代表值或对象数量。记录尚未验证的部分。

## Outputs

- results/joule.json 保存焦耳热耦合结果、定义、单位、原始文件位置和专项检查结论。序列数据另存 results/joule.csv。
- results/figures/joule.png 保存结果图，results/raw/ 保留输入、原生输出和日志。
- results/method_selection.json 保存软件版本、参数及理由。results/run_manifest.json 记录执行步骤、文件清单与状态。

## Common Issues

| 问题 | 处理 |
|---|---|
| 模块缺失或无法读取输入 | 核对版本与格式，必要时转换后复查单位。无法完成时记录 not_computable 和原因 |
| 专项复核未通过 | 回查“将导电损耗传入热场并迭代温度相关电导率”对应的原始记录，保留失败结果并标明不确定性 |

## References

[ANSYS 官方资料](https://www.ansys.com/products)

---
id: "skill_f5df9d2fc4b75c08aaff1c6d274a1f92"
name: "multiwfn-mo"
description: "Use when Multiwfn is requested for 前线分子轨道（读取已有波函数的轨道占据和能量，按自旋识别前线轨道并导出振幅网格）。"
category: "molecular_design"
visibility: "public"
starting-prompt: "使用 Multiwfn 完成前线分子轨道，根据输入选择设置，检查结果并导出图和数据。"
---

# Multiwfn · 前线分子轨道

## When to Use This Skill

目标为前线分子轨道。读取已有波函数的轨道占据和能量，按自旋识别前线轨道并导出振幅网格。已有兼容结果时从解析或复核开始。

## Inputs

使用 fchk、Molden、wfn 或 cube 中适用的文件，附目标工况、精度和资源限制。确认输入足以完成“读取已有波函数的轨道占据和能量，按自旋识别前线轨道并导出振幅网格”所需的分析。

## Operating rules

核查上游数据来源、原子顺序、坐标单位、网格或帧间隔。禁止用示意图替代实际数据。 尊重用户指定条件，记录所选参数及依据。先确认实际安装版本、模块、许可与辅助工具。下列入口按实际版本调整。

## Workflow

1. **准备输入。** 为每个工况建立独立目录，核对输入单位和参考状态。用 Multiwfn 导出轨道网格，VMD 以相同绝对等值面绘制正负相位，开壳层逐自旋出图。

   **VERIFICATION:** 保存输入副本及标识，确认目标程序能读取，记录缺失字段。

2. **配置 Multiwfn。** 按目标核对波函数是否含所需轨道及占据。Multiwfn 按功能名选择分析，保存交互记录与导出表。仅有标量场时不可反推轨道系数。

   **VERIFICATION:** 核对实际执行模块与所选工况，保留日志或操作记录，排除旧结果。

3. **完成前线分子轨道。** 读取已有波函数的轨道占据和能量，按自旋识别前线轨道并导出振幅网格。保存中间数据、原始量和处理后的结果。涉及比较时保持统一参考和单位。

   **VERIFICATION:** 开壳层分自旋计算能隙并核对相位图。若不满足，定位对应输入或计算阶段并单独复算。

4. **可视化与交付。** 用VMD 或 VESTA 检查结构和网格，谱线或能量图用可用绘图工具展示前线分子轨道结果。标明对象、单位、图例及数据来源，保存视角或绘图设置。

   **VERIFICATION:** 从磁盘回读结果并逐项核对图中标签、代表值或对象数量。记录尚未验证的部分。

## Outputs

- results/mo.json 保存前线分子轨道结果、定义、单位、原始文件位置和专项检查结论。序列数据另存 results/mo.csv。
- results/figures/mo.png 保存结果图，results/raw/ 保留输入、原生输出和日志。
- results/method_selection.json 保存软件版本、参数及理由。results/run_manifest.json 记录执行步骤、文件清单与状态。

## Common Issues

| 问题 | 处理 |
|---|---|
| 模块缺失或无法读取输入 | 核对版本与格式，必要时转换后复查单位。无法完成时记录 not_computable 和原因 |
| 专项复核未通过 | 回查“读取已有波函数的轨道占据和能量，按自旋识别前线轨道并导出振幅网格”对应的原始记录，保留失败结果并标明不确定性 |

## References

[Multiwfn 官方资料](https://sobereva.com/multiwfn/)

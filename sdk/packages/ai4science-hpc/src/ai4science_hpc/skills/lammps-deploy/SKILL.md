---
id: "skill_ffc84b26ca275715a22a97e8ac386f46"
name: "lammps-deploy"
description: "Use when LAMMPS is requested for 机器学习势动力学（在LAMMPS映射元素类型后加载模型）。"
category: "molecular_design"
visibility: "public"
starting-prompt: "使用 LAMMPS 完成机器学习势动力学，根据输入选择设置，检查结果并导出图和数据。"
---

# LAMMPS · 机器学习势动力学

## When to Use This Skill

目标为机器学习势动力学。在LAMMPS映射元素类型后加载模型。已有兼容结果时从解析或复核开始。

## Inputs

使用 in 脚本与 data 或 dump 中适用的文件，附目标工况、精度和资源限制。确认输入足以完成“在LAMMPS映射元素类型后加载模型”所需的分析。

## Operating rules

依据相态与时间尺度选力场、系综、时间步和采样区间，保留独立验证数据。 尊重用户指定条件，记录所选参数及依据。先确认实际安装版本、模块、许可与辅助工具。下列入口按实际版本调整。

## Workflow

1. **准备输入。** 为每个工况建立独立目录，核对输入单位和参考状态。先确认 pair_style deepmd 插件可用并核对模型类型映射。

   **VERIFICATION:** 保存输入副本及标识，确认目标程序能读取，记录缺失字段。

2. **配置 LAMMPS。** 核对 units、atom_style、势函数和类型映射。检查所需包后用 lmp 运行，按 step 合并 log 与带原子 ID 的 dump，保存 restart。

   **VERIFICATION:** 核对实际执行模块与所选工况，保留日志或操作记录，排除旧结果。

3. **完成机器学习势动力学。** 在LAMMPS映射元素类型后加载模型。保存中间数据、原始量和处理后的结果。涉及比较时保持统一参考和单位。

   **VERIFICATION:** 对比单帧推理并监测外推。若不满足，定位对应输入或计算阶段并单独复算。

4. **可视化与交付。** 用VMD 或 OVITO 检查构型和轨迹，统计曲线用可用绘图工具展示机器学习势动力学结果。标明对象、单位、图例及数据来源，保存视角或绘图设置。

   **VERIFICATION:** 从磁盘回读结果并逐项核对图中标签、代表值或对象数量。记录尚未验证的部分。

## Outputs

- results/deploy.json 保存机器学习势动力学结果、定义、单位、原始文件位置和专项检查结论。序列数据另存 results/deploy.csv。
- results/figures/deploy.png 保存结果图，results/raw/ 保留输入、原生输出和日志。
- results/method_selection.json 保存软件版本、参数及理由。results/run_manifest.json 记录执行步骤、文件清单与状态。

## Common Issues

| 问题 | 处理 |
|---|---|
| 模块缺失或无法读取输入 | 核对版本与格式，必要时转换后复查单位。无法完成时记录 not_computable 和原因 |
| 专项复核未通过 | 回查“在LAMMPS映射元素类型后加载模型”对应的原始记录，保留失败结果并标明不确定性 |

## References

[LAMMPS 官方资料](https://docs.lammps.org/Commands_all.html)

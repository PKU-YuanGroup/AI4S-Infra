---
id: "skill_e88d57f966e35b84975d0ece574dd623"
name: "deepmd-devi"
description: "Use when DeePMD-kit is requested for 模型偏差（多个独立模型预测相同轨迹并按力分歧选帧）。"
category: "molecular_design"
visibility: "public"
starting-prompt: "使用 DeePMD-kit 完成模型偏差，根据输入选择设置，检查结果并导出图和数据。"
---

# DeePMD-kit · 模型偏差

## When to Use This Skill

目标为模型偏差。多个独立模型预测相同轨迹并按力分歧选帧。已有兼容结果时从解析或复核开始。

## Inputs

使用 训练配置、标注数据或模型 中适用的文件，附目标工况、精度和资源限制。确认输入足以完成“多个独立模型预测相同轨迹并按力分歧选帧”所需的分析。

## Operating rules

按结构族划分数据，核实元素映射与后端支持，禁止把测试帧用于训练。 尊重用户指定条件，记录所选参数及依据。先确认实际安装版本、模块、许可与辅助工具。下列入口按实际版本调整。

## Workflow

1. **准备输入。** 为每个工况建立独立目录，核对输入单位和参考状态。优先核对 dp model-devi 的输入与输出约定。

   **VERIFICATION:** 保存输入副本及标识，确认目标程序能读取，记录缺失字段。

2. **配置 DeePMD-kit。** 核对后端与 type_map，按系统检查坐标、晶胞、能量、力和维里形状。用 dp 子命令处理，保留配置、模型标识和独立测试帧。

   **VERIFICATION:** 核对实际执行模块与所选工况，保留日志或操作记录，排除旧结果。

3. **完成模型偏差。** 多个独立模型预测相同轨迹并按力分歧选帧。保存中间数据、原始量和处理后的结果。涉及比较时保持统一参考和单位。

   **VERIFICATION:** 用独立标注复核高分歧区域。若不满足，定位对应输入或计算阶段并单独复算。

4. **可视化与交付。** 用训练曲线、测试误差图或 OVITO 轨迹视图展示模型偏差结果。标明对象、单位、图例及数据来源，保存视角或绘图设置。

   **VERIFICATION:** 从磁盘回读结果并逐项核对图中标签、代表值或对象数量。记录尚未验证的部分。

## Outputs

- results/devi.json 保存模型偏差结果、定义、单位、原始文件位置和专项检查结论。序列数据另存 results/devi.csv。
- results/figures/devi.png 保存结果图，results/raw/ 保留输入、原生输出和日志。
- results/method_selection.json 保存软件版本、参数及理由。results/run_manifest.json 记录执行步骤、文件清单与状态。

## Common Issues

| 问题 | 处理 |
|---|---|
| 模块缺失或无法读取输入 | 核对版本与格式，必要时转换后复查单位。无法完成时记录 not_computable 和原因 |
| 专项复核未通过 | 回查“多个独立模型预测相同轨迹并按力分歧选帧”对应的原始记录，保留失败结果并标明不确定性 |

## References

[DeePMD-kit 官方资料](https://docs.deepmodeling.com/projects/deepmd/en/master/)

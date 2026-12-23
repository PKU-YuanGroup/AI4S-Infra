---
id: "skill_29014a49b1385913b9d5bab6445ea0f2"
name: "gaussian-ts"
description: "Use when Gaussian 16 is requested for 过渡态搜索（从扫描峰启动一阶鞍点优化并做频率和双向IRC）。"
category: "molecular_design"
visibility: "public"
starting-prompt: "使用 Gaussian 16 完成过渡态搜索，根据输入选择设置，检查结果并导出图和数据。"
---

# Gaussian 16 · 过渡态搜索

## When to Use This Skill

目标为过渡态搜索。从扫描峰启动一阶鞍点优化并做频率和双向IRC。已有兼容结果时从解析或复核开始。

## Inputs

使用 gjf 或 com 中适用的文件，附目标工况、精度和资源限制。确认输入足以完成“从扫描峰启动一阶鞍点优化并做频率和双向IRC”所需的分析。

## Operating rules

依据元素、电荷、多重度、近简并及溶剂选择方法和基组，检查开壳层与重元素处理。 尊重用户指定条件，记录所选参数及依据。先确认实际安装版本、模块、许可与辅助工具。下列入口按实际版本调整。

## Workflow

1. **准备输入。** 为每个工况建立独立目录，核对输入单位和参考状态。优先核对 Opt=(TS,CalcFC) 的输入与输出约定。保留起始猜测、每步结构和最终梯度，核对优化或路径实际终止原因。

   **VERIFICATION:** 保存输入副本及标识，确认目标程序能读取，记录缺失字段。

2. **配置 Gaussian 16。** 在路由段设置任务和理论级别，为各状态分配独立 chk。用 g16 运行，查 log 末次任务的 Normal termination 和收敛表。需要网格时用 formchk 转 fchk 后交 Multiwfn。

   **VERIFICATION:** 核对实际执行模块与所选工况，保留日志或操作记录，排除旧结果。

3. **完成过渡态搜索。** 从扫描峰启动一阶鞍点优化并做频率和双向IRC。保存中间数据、原始量和处理后的结果。涉及比较时保持统一参考和单位。

   **VERIFICATION:** 唯一显著虚频对应成断键且两端匹配。若不满足，定位对应输入或计算阶段并单独复算。

4. **可视化与交付。** 用VMD 或 VESTA 检查结构和网格，谱线或能量图用可用绘图工具展示过渡态搜索结果。标明对象、单位、图例及数据来源，保存视角或绘图设置。

   **VERIFICATION:** 从磁盘回读结果并逐项核对图中标签、代表值或对象数量。记录尚未验证的部分。

## Outputs

- results/ts.json 保存过渡态搜索结果、定义、单位、原始文件位置和专项检查结论。序列数据另存 results/ts.csv。
- results/figures/ts.png 保存结果图，results/raw/ 保留输入、原生输出和日志。
- results/method_selection.json 保存软件版本、参数及理由。results/run_manifest.json 记录执行步骤、文件清单与状态。

## Common Issues

| 问题 | 处理 |
|---|---|
| 模块缺失或无法读取输入 | 核对版本与格式，必要时转换后复查单位。无法完成时记录 not_computable 和原因 |
| 专项复核未通过 | 回查“从扫描峰启动一阶鞍点优化并做频率和双向IRC”对应的原始记录，保留失败结果并标明不确定性 |

## References

[Gaussian 16 官方资料](https://gaussian.com/keywords/)

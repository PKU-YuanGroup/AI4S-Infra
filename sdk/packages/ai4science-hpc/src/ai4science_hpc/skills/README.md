<div align="center">

# HPC Software Skills

### 从分子结构到工程仿真，把计算任务交给你的 Agent

**18 款软件 · 143 类任务 · 318 个独立 Skill**

![Software](https://img.shields.io/badge/Software-18-2ea44f?style=flat-square)
![Tasks](https://img.shields.io/badge/Tasks-143-3776AB?style=flat-square)
![Skills](https://img.shields.io/badge/Skills-318-7c3aed?style=flat-square)

[快速开始](#快速开始) · [按软件浏览](#内置软件与计算项目) · [按任务查找](总目录.md) · [全部 Skill](#全部-skill)

</div>

> **告诉 Agent 你要研究的体系、想得到的结果和可用软件。它可以据此选择流程，准备输入，核对计算输出，并整理数据和图件。**

| 🧪 分子与量子化学 | 💎 周期材料 | 🧬 动力学与机器学习势 | ⚙️ 工程仿真 |
| :---: | :---: | :---: | :---: |
| 结构优化、光谱、反应路径 | 能带、态密度、缺陷与表面 | 建模、轨迹分析、势函数训练 | 结构、传热、流体与电磁 |
| 跟踪电子态与振动模式 | 检查采样和能量参考 | 检查平衡、采样及模型误差 | 核对边界、网格和守恒关系 |

<h3 align="center">项目演示</h3>

以分子静电势为例，先用 [Gaussian 16 优化基态结构](<Gaussian 16/gaussian-opt/SKILL.md>)，将检查点转换成格式化波函数文件，再用 [Multiwfn 计算静电势](Multiwfn/multiwfn-esp/SKILL.md)，最后用 [VMD 显示等值面](VMD/vmd-iso/SKILL.md)。验收时核对密度与电势网格、表面阈值和色标单位。

## 一句话交给 Agent

> [!TIP]
> 在打开本目录后，把下面这段话发给支持读取本地文件的 Agent。
>
> 「请从总目录中选择适合我这个分子的基态结构优化和静电势 Skill。读取我提供的 XYZ 文件，核对电荷和自旋多重度，说明选择泛函、基组和溶剂模型的理由。先生成输入文件，列出运行条件和验收标准。」

## 你可以让 Agent 做什么

| 研究问题 | 任务入口 | 重点检查 |
|---|---|---|
| 这个鞍点连接预期的反应物和产物吗？ | [ORCA 过渡态](ORCA/orca-ts/SKILL.md) → [双向 IRC](ORCA/orca-irc/SKILL.md) | 虚频振型与两端键连 |
| 材料带边主要由哪些轨道贡献？ | [VASP 能带](VASP/vasp-band/SKILL.md) + [分波态密度](VASP/vasp-pdos/SKILL.md) | 统一能量参考，分别设置路径和积分网格 |
| 粒子扩散有多快？ | [GROMACS 均方位移](GROMACS/gromacs-msd/SKILL.md) | 周期展开、扩散区间与统计误差 |
| 结构的共振风险集中在哪些频段？ | [ANSYS 模态](ANSYS/ansys-modal/SKILL.md) → [谐响应](ANSYS/ansys-harmonic/SKILL.md) | 约束、振型、阻尼和扫频分辨率 |

## 内置软件与计算项目

同一任务在不同软件中各有独立流程。例如，基态结构优化在 Gaussian 16 与 ORCA 下分别计为一个 Skill。展开文末的软件分组可直达每份说明。

| 软件目录 | Skill 数 | 代表项目 |
|---|---:|---|
| [Gaussian 16](<Gaussian 16/项目目录.md>) | 35 | 非谐振动、电子圆二色谱、电离能与电子亲和能、酸解离常数 |
| [ORCA](<ORCA/项目目录.md>) | 36 | 结合能、荧光发射、内禀反应坐标、氧化还原电位 |
| [OpenMolcas](<OpenMolcas/项目目录.md>) | 12 | 二阶多参考微扰、分子偶极矩、限制活性空间、高精度单点能 |
| [xTB](<xTB/项目目录.md>) | 16 | 键级分析、碎片化筛选、元动力学构象探索、弛豫势能扫描 |
| [VASP](<VASP/项目目录.md>) | 24 | 吸附能、差分电荷密度、界面黏附功、声子色散 |
| [CP2K](<CP2K/项目目录.md>) | 26 | 吸附能、差分电荷密度、界面黏附功、分波态密度 |
| [Quantum ESPRESSO](<Quantum ESPRESSO/项目目录.md>) | 24 | 吸附能、差分电荷密度、界面黏附功、声子色散 |
| [GROMACS](<GROMACS/项目目录.md>) | 16 | 轨迹聚类、分子动力学、恒体积平衡、轨迹均方根偏差 |
| [LAMMPS](<LAMMPS/项目目录.md>) | 16 | 机器学习势动力学、分子动力学、恒压平衡、表面能 |
| [DeePMD-kit](<DeePMD-kit/项目目录.md>) | 8 | 模型压缩、机器学习势动力学、势函数微调、势函数测试 |
| [Packmol](<Packmol/项目目录.md>) | 8 | 固液界面、混合溶剂、电解液建模、球形液滴 |
| [Multiwfn](<Multiwfn/项目目录.md>) | 14 | 电子密度拓扑、网格运算、静电势、前线分子轨道 |
| [VESTA](<VESTA/项目目录.md>) | 7 | 晶胞与超胞显示、三维等值面、分子轨道渲染、晶面标注 |
| [VMD](<VMD/项目目录.md>) | 10 | 氢键分析、轨迹动画、径向分布函数、原子涨落 |
| [OVITO](<OVITO/项目目录.md>) | 13 | 晶胞与超胞显示、位错提取、径向分布函数、周期轨迹展开 |
| [ANSYS](<ANSYS/项目目录.md>) | 19 | 声场分析、热应力耦合、流体流动、显式冲击 |
| [COMSOL](<COMSOL/项目目录.md>) | 20 | 声场分析、热应力耦合、流固耦合、弹塑性分析 |
| [Abaqus](<Abaqus/项目目录.md>) | 14 | 屈曲分析、热应力耦合、谐响应分析、压电耦合 |

## 📐 计算输入速查

| 场景 | 建议提供 | 影响方法选择的信息 |
|---|---|---|
| 分子计算 | XYZ、量化输入或已有波函数 | 电荷、多重度、构象、溶剂和目标态 |
| 周期体系 | 晶胞、坐标、元素与已有计算目录 | 周期方向、缺陷、磁序和精度 |
| 动力学 | 结构、拓扑、轨迹与时间步 | 力场、系综、平衡区间和分析组 |
| 势函数训练 | 结构、能量、力与元素映射 | 单位、构型来源和独立测试集 |
| 工程仿真 | 几何、材料、约束与载荷 | 单位制、边界、时间历程和验收量 |

## 为什么可靠

- **选参有依据。** 根据体系、任务和资源决定方法，记录实际软件版本及关键参数。
- **结果有出处。** 从原始文件回读数据，保留计算记录、单位和图件对应关系。
- **每步有检查。** 按各项目的 `VERIFICATION` 核对结果。无法完成的任务记录 `not_computable` 和具体原因。

这些检查由执行任务的 Agent 或使用者完成。目录收录表示已有工作流说明，实际运行取决于本地或集群的软件、模块、许可证与资源。

## 快速开始

### 方式一：让 Agent 读取项目（推荐）

打开技能库，提供输入文件并指定目标。已知软件时直接引用对应的 `SKILL.md`，未选软件时从[总目录](总目录.md)按任务比较。说明本次需要准备输入、提交计算，还是仅分析已有结果。

### 方式二：手动选择单个 Skill

将完整项目子目录复制到 Agent 支持的技能目录，保留英文目录名。以 Gaussian 16 基态结构优化为例，在本库根目录用 PowerShell 查看流程。

```powershell
Get-Content -LiteralPath '.\Gaussian 16\gaussian-opt\SKILL.md' -Encoding UTF8
```

### 验证环境

在实际计算节点确认所选软件、必要模块、资源和输出目录。先用小规模输入检查程序能否读取模型并正常结束，再检查具体任务的收敛要求。仅分析已有输出时，先核对文件完整性和计算条件。

## 源码与开发

每个项目以独立目录分发。修改时同步更新 `SKILL.md` 与 `skill.json`，保持目录名与 name 一致、ID 唯一、启动语一致，JSON 的 content 与去除前置元数据后的正文一致。新增项目后更新软件目录和总目录。

## 文档导航

| 文件 | 用途 |
|---|---|
| [总目录.md](总目录.md) | 按任务反查支持的软件 |
| [Gaussian 16 项目目录](<Gaussian 16/项目目录.md>) | 查看单款软件的任务和目标 |
| [SKILL.md 示例](<Gaussian 16/gaussian-opt/SKILL.md>) | 输入、步骤、验收与异常处理 |
| [skill.json 示例](<Gaussian 16/gaussian-opt/skill.json>) | 平台导入元数据和正文 |

## 全部 Skill

<details>
<summary>Gaussian 16 · 35 个 Skill</summary>

- [非谐振动](<Gaussian 16/gaussian-anharm/SKILL.md>) · `gaussian-anharm`
- [结合能](<Gaussian 16/gaussian-bind/SKILL.md>) · `gaussian-bind`
- [键级分析](<Gaussian 16/gaussian-bond/SKILL.md>) · `gaussian-bond`
- [多组态自洽场](<Gaussian 16/gaussian-casscf/SKILL.md>) · `gaussian-casscf`
- [原子电荷](<Gaussian 16/gaussian-charge/SKILL.md>) · `gaussian-charge`
- [构象筛选](<Gaussian 16/gaussian-conformer/SKILL.md>) · `gaussian-conformer`
- [基组重叠误差](<Gaussian 16/gaussian-counter/SKILL.md>) · `gaussian-counter`
- [分子偶极矩](<Gaussian 16/gaussian-dipole/SKILL.md>) · `gaussian-dipole`
- [电子圆二色谱](<Gaussian 16/gaussian-ecd/SKILL.md>) · `gaussian-ecd`
- [荧光发射](<Gaussian 16/gaussian-emission/SKILL.md>) · `gaussian-emission`
- [电子顺磁共振](<Gaussian 16/gaussian-epr/SKILL.md>) · `gaussian-epr`
- [静电势](<Gaussian 16/gaussian-esp/SKILL.md>) · `gaussian-esp`
- [激发态结构优化](<Gaussian 16/gaussian-exc-opt/SKILL.md>) · `gaussian-exc-opt`
- [自由能台阶图](<Gaussian 16/gaussian-free/SKILL.md>) · `gaussian-free`
- [振动频率](<Gaussian 16/gaussian-freq/SKILL.md>) · `gaussian-freq`
- [Fukui函数](<Gaussian 16/gaussian-fukui/SKILL.md>) · `gaussian-fukui`
- [电离能与电子亲和能](<Gaussian 16/gaussian-ip/SKILL.md>) · `gaussian-ip`
- [红外光谱](<Gaussian 16/gaussian-ir/SKILL.md>) · `gaussian-ir`
- [内禀反应坐标](<Gaussian 16/gaussian-irc/SKILL.md>) · `gaussian-irc`
- [前线分子轨道](<Gaussian 16/gaussian-mo/SKILL.md>) · `gaussian-mo`
- [核磁化学位移](<Gaussian 16/gaussian-nmr/SKILL.md>) · `gaussian-nmr`
- [自然跃迁轨道](<Gaussian 16/gaussian-nto/SKILL.md>) · `gaussian-nto`
- [多层模型优化](<Gaussian 16/gaussian-oniom/SKILL.md>) · `gaussian-oniom`
- [基态结构优化](<Gaussian 16/gaussian-opt/SKILL.md>) · `gaussian-opt`
- [酸解离常数](<Gaussian 16/gaussian-pka/SKILL.md>) · `gaussian-pka`
- [极化率](<Gaussian 16/gaussian-polar/SKILL.md>) · `gaussian-polar`
- [拉曼光谱](<Gaussian 16/gaussian-raman/SKILL.md>) · `gaussian-raman`
- [氧化还原电位](<Gaussian 16/gaussian-redox/SKILL.md>) · `gaussian-redox`
- [弛豫势能扫描](<Gaussian 16/gaussian-scan/SKILL.md>) · `gaussian-scan`
- [隐式溶剂化](<Gaussian 16/gaussian-solv/SKILL.md>) · `gaussian-solv`
- [高精度单点能](<Gaussian 16/gaussian-sp/SKILL.md>) · `gaussian-sp`
- [自旋密度](<Gaussian 16/gaussian-spin/SKILL.md>) · `gaussian-spin`
- [热化学与自由能](<Gaussian 16/gaussian-thermo/SKILL.md>) · `gaussian-thermo`
- [过渡态搜索](<Gaussian 16/gaussian-ts/SKILL.md>) · `gaussian-ts`
- [紫外可见吸收](<Gaussian 16/gaussian-uv/SKILL.md>) · `gaussian-uv`

</details>

<details>
<summary>ORCA · 36 个 Skill</summary>

- [结合能](<ORCA/orca-bind/SKILL.md>) · `orca-bind`
- [键级分析](<ORCA/orca-bond/SKILL.md>) · `orca-bond`
- [多组态自洽场](<ORCA/orca-casscf/SKILL.md>) · `orca-casscf`
- [原子电荷](<ORCA/orca-charge/SKILL.md>) · `orca-charge`
- [构象筛选](<ORCA/orca-conformer/SKILL.md>) · `orca-conformer`
- [基组重叠误差](<ORCA/orca-counter/SKILL.md>) · `orca-counter`
- [分子偶极矩](<ORCA/orca-dipole/SKILL.md>) · `orca-dipole`
- [局域相关能](<ORCA/orca-dlpno/SKILL.md>) · `orca-dlpno`
- [电子圆二色谱](<ORCA/orca-ecd/SKILL.md>) · `orca-ecd`
- [荧光发射](<ORCA/orca-emission/SKILL.md>) · `orca-emission`
- [电子顺磁共振](<ORCA/orca-epr/SKILL.md>) · `orca-epr`
- [静电势](<ORCA/orca-esp/SKILL.md>) · `orca-esp`
- [激发态结构优化](<ORCA/orca-exc-opt/SKILL.md>) · `orca-exc-opt`
- [自由能台阶图](<ORCA/orca-free/SKILL.md>) · `orca-free`
- [振动频率](<ORCA/orca-freq/SKILL.md>) · `orca-freq`
- [Fukui函数](<ORCA/orca-fukui/SKILL.md>) · `orca-fukui`
- [电离能与电子亲和能](<ORCA/orca-ip/SKILL.md>) · `orca-ip`
- [红外光谱](<ORCA/orca-ir/SKILL.md>) · `orca-ir`
- [内禀反应坐标](<ORCA/orca-irc/SKILL.md>) · `orca-irc`
- [前线分子轨道](<ORCA/orca-mo/SKILL.md>) · `orca-mo`
- [弹性带反应路径](<ORCA/orca-neb/SKILL.md>) · `orca-neb`
- [核磁化学位移](<ORCA/orca-nmr/SKILL.md>) · `orca-nmr`
- [自然跃迁轨道](<ORCA/orca-nto/SKILL.md>) · `orca-nto`
- [基态结构优化](<ORCA/orca-opt/SKILL.md>) · `orca-opt`
- [酸解离常数](<ORCA/orca-pka/SKILL.md>) · `orca-pka`
- [极化率](<ORCA/orca-polar/SKILL.md>) · `orca-polar`
- [拉曼光谱](<ORCA/orca-raman/SKILL.md>) · `orca-raman`
- [氧化还原电位](<ORCA/orca-redox/SKILL.md>) · `orca-redox`
- [弛豫势能扫描](<ORCA/orca-scan/SKILL.md>) · `orca-scan`
- [自旋轨道耦合](<ORCA/orca-soc/SKILL.md>) · `orca-soc`
- [隐式溶剂化](<ORCA/orca-solv/SKILL.md>) · `orca-solv`
- [高精度单点能](<ORCA/orca-sp/SKILL.md>) · `orca-sp`
- [自旋密度](<ORCA/orca-spin/SKILL.md>) · `orca-spin`
- [热化学与自由能](<ORCA/orca-thermo/SKILL.md>) · `orca-thermo`
- [过渡态搜索](<ORCA/orca-ts/SKILL.md>) · `orca-ts`
- [紫外可见吸收](<ORCA/orca-uv/SKILL.md>) · `orca-uv`

</details>

<details>
<summary>OpenMolcas · 12 个 Skill</summary>

- [二阶多参考微扰](<OpenMolcas/openmolcas-caspt2/SKILL.md>) · `openmolcas-caspt2`
- [多组态自洽场](<OpenMolcas/openmolcas-casscf/SKILL.md>) · `openmolcas-casscf`
- [锥形交叉搜索](<OpenMolcas/openmolcas-ci/SKILL.md>) · `openmolcas-ci`
- [分子偶极矩](<OpenMolcas/openmolcas-dipole/SKILL.md>) · `openmolcas-dipole`
- [激发态结构优化](<OpenMolcas/openmolcas-exc-opt/SKILL.md>) · `openmolcas-exc-opt`
- [基态结构优化](<OpenMolcas/openmolcas-opt/SKILL.md>) · `openmolcas-opt`
- [限制活性空间](<OpenMolcas/openmolcas-rasscf/SKILL.md>) · `openmolcas-rasscf`
- [态相互作用](<OpenMolcas/openmolcas-rassi/SKILL.md>) · `openmolcas-rassi`
- [自旋轨道耦合](<OpenMolcas/openmolcas-soc/SKILL.md>) · `openmolcas-soc`
- [高精度单点能](<OpenMolcas/openmolcas-sp/SKILL.md>) · `openmolcas-sp`
- [自旋密度](<OpenMolcas/openmolcas-spin/SKILL.md>) · `openmolcas-spin`
- [紫外可见吸收](<OpenMolcas/openmolcas-uv/SKILL.md>) · `openmolcas-uv`

</details>

<details>
<summary>xTB · 16 个 Skill</summary>

- [键级分析](<xTB/xtb-bond/SKILL.md>) · `xtb-bond`
- [原子电荷](<xTB/xtb-charge/SKILL.md>) · `xtb-charge`
- [构象筛选](<xTB/xtb-conformer/SKILL.md>) · `xtb-conformer`
- [分子偶极矩](<xTB/xtb-dipole/SKILL.md>) · `xtb-dipole`
- [碎片化筛选](<xTB/xtb-frag/SKILL.md>) · `xtb-frag`
- [振动频率](<xTB/xtb-freq/SKILL.md>) · `xtb-freq`
- [Fukui函数](<xTB/xtb-fukui/SKILL.md>) · `xtb-fukui`
- [分子动力学](<xTB/xtb-md/SKILL.md>) · `xtb-md`
- [元动力学构象探索](<xTB/xtb-metad/SKILL.md>) · `xtb-metad`
- [前线分子轨道](<xTB/xtb-mo/SKILL.md>) · `xtb-mo`
- [基态结构优化](<xTB/xtb-opt/SKILL.md>) · `xtb-opt`
- [反应路径初筛](<xTB/xtb-path/SKILL.md>) · `xtb-path`
- [弛豫势能扫描](<xTB/xtb-scan/SKILL.md>) · `xtb-scan`
- [隐式溶剂化](<xTB/xtb-solv/SKILL.md>) · `xtb-solv`
- [高精度单点能](<xTB/xtb-sp/SKILL.md>) · `xtb-sp`
- [热化学与自由能](<xTB/xtb-thermo/SKILL.md>) · `xtb-thermo`

</details>

<details>
<summary>VASP · 24 个 Skill</summary>

- [吸附能](<VASP/vasp-ads/SKILL.md>) · `vasp-ads`
- [从头算分子动力学](<VASP/vasp-aimd/SKILL.md>) · `vasp-aimd`
- [能带结构](<VASP/vasp-band/SKILL.md>) · `vasp-band`
- [晶胞优化](<VASP/vasp-bulk/SKILL.md>) · `vasp-bulk`
- [内聚能](<VASP/vasp-cohesive/SKILL.md>) · `vasp-cohesive`
- [缺陷形成能](<VASP/vasp-defect/SKILL.md>) · `vasp-defect`
- [差分电荷密度](<VASP/vasp-diff/SKILL.md>) · `vasp-diff`
- [总态密度](<VASP/vasp-dos/SKILL.md>) · `vasp-dos`
- [弹性常数](<VASP/vasp-elastic/SKILL.md>) · `vasp-elastic`
- [电子局域函数](<VASP/vasp-elf/SKILL.md>) · `vasp-elf`
- [状态方程](<VASP/vasp-eos/SKILL.md>) · `vasp-eos`
- [自由能台阶图](<VASP/vasp-free/SKILL.md>) · `vasp-free`
- [界面黏附功](<VASP/vasp-interface/SKILL.md>) · `vasp-interface`
- [磁序稳定性](<VASP/vasp-mag/SKILL.md>) · `vasp-mag`
- [迁移能垒](<VASP/vasp-migration/SKILL.md>) · `vasp-migration`
- [弹性带反应路径](<VASP/vasp-neb/SKILL.md>) · `vasp-neb`
- [光学介电函数](<VASP/vasp-optics/SKILL.md>) · `vasp-optics`
- [分波态密度](<VASP/vasp-pdos/SKILL.md>) · `vasp-pdos`
- [声子色散](<VASP/vasp-phonon/SKILL.md>) · `vasp-phonon`
- [表面弛豫](<VASP/vasp-slab/SKILL.md>) · `vasp-slab`
- [自旋密度](<VASP/vasp-spin/SKILL.md>) · `vasp-spin`
- [表面能](<VASP/vasp-surface/SKILL.md>) · `vasp-surface`
- [空位形成能](<VASP/vasp-vacancy/SKILL.md>) · `vasp-vacancy`
- [功函数](<VASP/vasp-work/SKILL.md>) · `vasp-work`

</details>

<details>
<summary>CP2K · 26 个 Skill</summary>

- [吸附能](<CP2K/cp2k-ads/SKILL.md>) · `cp2k-ads`
- [从头算分子动力学](<CP2K/cp2k-aimd/SKILL.md>) · `cp2k-aimd`
- [能带结构](<CP2K/cp2k-band/SKILL.md>) · `cp2k-band`
- [晶胞优化](<CP2K/cp2k-bulk/SKILL.md>) · `cp2k-bulk`
- [内聚能](<CP2K/cp2k-cohesive/SKILL.md>) · `cp2k-cohesive`
- [缺陷形成能](<CP2K/cp2k-defect/SKILL.md>) · `cp2k-defect`
- [差分电荷密度](<CP2K/cp2k-diff/SKILL.md>) · `cp2k-diff`
- [弹性常数](<CP2K/cp2k-elastic/SKILL.md>) · `cp2k-elastic`
- [电子局域函数](<CP2K/cp2k-elf/SKILL.md>) · `cp2k-elf`
- [状态方程](<CP2K/cp2k-eos/SKILL.md>) · `cp2k-eos`
- [自由能台阶图](<CP2K/cp2k-free/SKILL.md>) · `cp2k-free`
- [振动频率](<CP2K/cp2k-freq/SKILL.md>) · `cp2k-freq`
- [界面黏附功](<CP2K/cp2k-interface/SKILL.md>) · `cp2k-interface`
- [磁序稳定性](<CP2K/cp2k-mag/SKILL.md>) · `cp2k-mag`
- [分子动力学](<CP2K/cp2k-md/SKILL.md>) · `cp2k-md`
- [迁移能垒](<CP2K/cp2k-migration/SKILL.md>) · `cp2k-migration`
- [弹性带反应路径](<CP2K/cp2k-neb/SKILL.md>) · `cp2k-neb`
- [基态结构优化](<CP2K/cp2k-opt/SKILL.md>) · `cp2k-opt`
- [分波态密度](<CP2K/cp2k-pdos/SKILL.md>) · `cp2k-pdos`
- [声子色散](<CP2K/cp2k-phonon/SKILL.md>) · `cp2k-phonon`
- [量子经典耦合](<CP2K/cp2k-qmmm/SKILL.md>) · `cp2k-qmmm`
- [表面弛豫](<CP2K/cp2k-slab/SKILL.md>) · `cp2k-slab`
- [高精度单点能](<CP2K/cp2k-sp/SKILL.md>) · `cp2k-sp`
- [表面能](<CP2K/cp2k-surface/SKILL.md>) · `cp2k-surface`
- [空位形成能](<CP2K/cp2k-vacancy/SKILL.md>) · `cp2k-vacancy`
- [功函数](<CP2K/cp2k-work/SKILL.md>) · `cp2k-work`

</details>

<details>
<summary>Quantum ESPRESSO · 24 个 Skill</summary>

- [吸附能](<Quantum ESPRESSO/qe-ads/SKILL.md>) · `qe-ads`
- [从头算分子动力学](<Quantum ESPRESSO/qe-aimd/SKILL.md>) · `qe-aimd`
- [能带结构](<Quantum ESPRESSO/qe-band/SKILL.md>) · `qe-band`
- [晶胞优化](<Quantum ESPRESSO/qe-bulk/SKILL.md>) · `qe-bulk`
- [内聚能](<Quantum ESPRESSO/qe-cohesive/SKILL.md>) · `qe-cohesive`
- [缺陷形成能](<Quantum ESPRESSO/qe-defect/SKILL.md>) · `qe-defect`
- [差分电荷密度](<Quantum ESPRESSO/qe-diff/SKILL.md>) · `qe-diff`
- [总态密度](<Quantum ESPRESSO/qe-dos/SKILL.md>) · `qe-dos`
- [弹性常数](<Quantum ESPRESSO/qe-elastic/SKILL.md>) · `qe-elastic`
- [电子局域函数](<Quantum ESPRESSO/qe-elf/SKILL.md>) · `qe-elf`
- [状态方程](<Quantum ESPRESSO/qe-eos/SKILL.md>) · `qe-eos`
- [自由能台阶图](<Quantum ESPRESSO/qe-free/SKILL.md>) · `qe-free`
- [界面黏附功](<Quantum ESPRESSO/qe-interface/SKILL.md>) · `qe-interface`
- [磁序稳定性](<Quantum ESPRESSO/qe-mag/SKILL.md>) · `qe-mag`
- [迁移能垒](<Quantum ESPRESSO/qe-migration/SKILL.md>) · `qe-migration`
- [弹性带反应路径](<Quantum ESPRESSO/qe-neb/SKILL.md>) · `qe-neb`
- [光学介电函数](<Quantum ESPRESSO/qe-optics/SKILL.md>) · `qe-optics`
- [分波态密度](<Quantum ESPRESSO/qe-pdos/SKILL.md>) · `qe-pdos`
- [声子色散](<Quantum ESPRESSO/qe-phonon/SKILL.md>) · `qe-phonon`
- [表面弛豫](<Quantum ESPRESSO/qe-slab/SKILL.md>) · `qe-slab`
- [自旋密度](<Quantum ESPRESSO/qe-spin/SKILL.md>) · `qe-spin`
- [表面能](<Quantum ESPRESSO/qe-surface/SKILL.md>) · `qe-surface`
- [空位形成能](<Quantum ESPRESSO/qe-vacancy/SKILL.md>) · `qe-vacancy`
- [功函数](<Quantum ESPRESSO/qe-work/SKILL.md>) · `qe-work`

</details>

<details>
<summary>GROMACS · 16 个 Skill</summary>

- [轨迹聚类](<GROMACS/gromacs-cluster/SKILL.md>) · `gromacs-cluster`
- [自由能面](<GROMACS/gromacs-fes/SKILL.md>) · `gromacs-fes`
- [氢键分析](<GROMACS/gromacs-hb/SKILL.md>) · `gromacs-hb`
- [蛋白配体动力学](<GROMACS/gromacs-ligand/SKILL.md>) · `gromacs-ligand`
- [分子动力学](<GROMACS/gromacs-md/SKILL.md>) · `gromacs-md`
- [能量最小化](<GROMACS/gromacs-min/SKILL.md>) · `gromacs-min`
- [均方位移与扩散](<GROMACS/gromacs-msd/SKILL.md>) · `gromacs-msd`
- [恒压平衡](<GROMACS/gromacs-npt/SKILL.md>) · `gromacs-npt`
- [恒体积平衡](<GROMACS/gromacs-nvt/SKILL.md>) · `gromacs-nvt`
- [轨迹主成分分析](<GROMACS/gromacs-pca/SKILL.md>) · `gromacs-pca`
- [伞形采样](<GROMACS/gromacs-pmf/SKILL.md>) · `gromacs-pmf`
- [径向分布函数](<GROMACS/gromacs-rdf/SKILL.md>) · `gromacs-rdf`
- [轨迹均方根偏差](<GROMACS/gromacs-rmsd/SKILL.md>) · `gromacs-rmsd`
- [原子涨落](<GROMACS/gromacs-rmsf/SKILL.md>) · `gromacs-rmsf`
- [溶剂可及表面积](<GROMACS/gromacs-sasa/SKILL.md>) · `gromacs-sasa`
- [黏度](<GROMACS/gromacs-visc/SKILL.md>) · `gromacs-visc`

</details>

<details>
<summary>LAMMPS · 16 个 Skill</summary>

- [机器学习势动力学](<LAMMPS/lammps-deploy/SKILL.md>) · `lammps-deploy`
- [弹性常数](<LAMMPS/lammps-elastic/SKILL.md>) · `lammps-elastic`
- [状态方程](<LAMMPS/lammps-eos/SKILL.md>) · `lammps-eos`
- [热导率](<LAMMPS/lammps-heat/SKILL.md>) · `lammps-heat`
- [分子动力学](<LAMMPS/lammps-md/SKILL.md>) · `lammps-md`
- [迁移能垒](<LAMMPS/lammps-migration/SKILL.md>) · `lammps-migration`
- [能量最小化](<LAMMPS/lammps-min/SKILL.md>) · `lammps-min`
- [均方位移与扩散](<LAMMPS/lammps-msd/SKILL.md>) · `lammps-msd`
- [恒压平衡](<LAMMPS/lammps-npt/SKILL.md>) · `lammps-npt`
- [恒体积平衡](<LAMMPS/lammps-nvt/SKILL.md>) · `lammps-nvt`
- [声子色散](<LAMMPS/lammps-phonon/SKILL.md>) · `lammps-phonon`
- [径向分布函数](<LAMMPS/lammps-rdf/SKILL.md>) · `lammps-rdf`
- [表面能](<LAMMPS/lammps-surface/SKILL.md>) · `lammps-surface`
- [拉伸模拟](<LAMMPS/lammps-tensile/SKILL.md>) · `lammps-tensile`
- [空位形成能](<LAMMPS/lammps-vacancy/SKILL.md>) · `lammps-vacancy`
- [黏度](<LAMMPS/lammps-visc/SKILL.md>) · `lammps-visc`

</details>

<details>
<summary>DeePMD-kit · 8 个 Skill</summary>

- [模型压缩](<DeePMD-kit/deepmd-compress/SKILL.md>) · `deepmd-compress`
- [训练集整理](<DeePMD-kit/deepmd-data/SKILL.md>) · `deepmd-data`
- [机器学习势动力学](<DeePMD-kit/deepmd-deploy/SKILL.md>) · `deepmd-deploy`
- [模型偏差](<DeePMD-kit/deepmd-devi/SKILL.md>) · `deepmd-devi`
- [势函数微调](<DeePMD-kit/deepmd-finetune/SKILL.md>) · `deepmd-finetune`
- [模型冻结导出](<DeePMD-kit/deepmd-freeze/SKILL.md>) · `deepmd-freeze`
- [势函数测试](<DeePMD-kit/deepmd-test/SKILL.md>) · `deepmd-test`
- [势函数训练](<DeePMD-kit/deepmd-train/SKILL.md>) · `deepmd-train`

</details>

<details>
<summary>Packmol · 8 个 Skill</summary>

- [固液界面](<Packmol/packmol-layer/SKILL.md>) · `packmol-layer`
- [膜与双层结构](<Packmol/packmol-mem/SKILL.md>) · `packmol-mem`
- [混合溶剂](<Packmol/packmol-mix/SKILL.md>) · `packmol-mix`
- [孔道填充](<Packmol/packmol-pore/SKILL.md>) · `packmol-pore`
- [电解液建模](<Packmol/packmol-salt/SKILL.md>) · `packmol-salt`
- [核壳颗粒](<Packmol/packmol-shell/SKILL.md>) · `packmol-shell`
- [球形液滴](<Packmol/packmol-sphere/SKILL.md>) · `packmol-sphere`
- [溶剂盒构建](<Packmol/packmol-water/SKILL.md>) · `packmol-water`

</details>

<details>
<summary>Multiwfn · 14 个 Skill</summary>

- [电子密度拓扑](<Multiwfn/multiwfn-aim/SKILL.md>) · `multiwfn-aim`
- [键级分析](<Multiwfn/multiwfn-bond/SKILL.md>) · `multiwfn-bond`
- [原子电荷](<Multiwfn/multiwfn-charge/SKILL.md>) · `multiwfn-charge`
- [网格运算](<Multiwfn/multiwfn-cube/SKILL.md>) · `multiwfn-cube`
- [分子偶极矩](<Multiwfn/multiwfn-dipole/SKILL.md>) · `multiwfn-dipole`
- [电子局域函数](<Multiwfn/multiwfn-elf/SKILL.md>) · `multiwfn-elf`
- [静电势](<Multiwfn/multiwfn-esp/SKILL.md>) · `multiwfn-esp`
- [Fukui函数](<Multiwfn/multiwfn-fukui/SKILL.md>) · `multiwfn-fukui`
- [空穴电子分析](<Multiwfn/multiwfn-hole/SKILL.md>) · `multiwfn-hole`
- [前线分子轨道](<Multiwfn/multiwfn-mo/SKILL.md>) · `multiwfn-mo`
- [自然跃迁轨道](<Multiwfn/multiwfn-nto/SKILL.md>) · `multiwfn-nto`
- [弱相互作用分析](<Multiwfn/multiwfn-rdg/SKILL.md>) · `multiwfn-rdg`
- [静电势拟合电荷](<Multiwfn/multiwfn-resp/SKILL.md>) · `multiwfn-resp`
- [自旋密度](<Multiwfn/multiwfn-spin/SKILL.md>) · `multiwfn-spin`

</details>

<details>
<summary>VESTA · 7 个 Skill</summary>

- [晶胞与超胞显示](<VESTA/vesta-cell/SKILL.md>) · `vesta-cell`
- [三维等值面](<VESTA/vesta-iso/SKILL.md>) · `vesta-iso`
- [分子轨道渲染](<VESTA/vesta-phase/SKILL.md>) · `vesta-phase`
- [晶面标注](<VESTA/vesta-plane/SKILL.md>) · `vesta-plane`
- [配位多面体](<VESTA/vesta-poly/SKILL.md>) · `vesta-poly`
- [标量场切片](<VESTA/vesta-slice/SKILL.md>) · `vesta-slice`
- [分子结构展示](<VESTA/vesta-view/SKILL.md>) · `vesta-view`

</details>

<details>
<summary>VMD · 10 个 Skill</summary>

- [氢键分析](<VMD/vmd-hb/SKILL.md>) · `vmd-hb`
- [三维等值面](<VMD/vmd-iso/SKILL.md>) · `vmd-iso`
- [轨迹动画](<VMD/vmd-movie/SKILL.md>) · `vmd-movie`
- [分子轨道渲染](<VMD/vmd-phase/SKILL.md>) · `vmd-phase`
- [径向分布函数](<VMD/vmd-rdf/SKILL.md>) · `vmd-rdf`
- [轨迹均方根偏差](<VMD/vmd-rmsd/SKILL.md>) · `vmd-rmsd`
- [原子涨落](<VMD/vmd-rmsf/SKILL.md>) · `vmd-rmsf`
- [溶剂可及表面积](<VMD/vmd-sasa/SKILL.md>) · `vmd-sasa`
- [周期轨迹展开](<VMD/vmd-unwrap/SKILL.md>) · `vmd-unwrap`
- [分子结构展示](<VMD/vmd-view/SKILL.md>) · `vmd-view`

</details>

<details>
<summary>OVITO · 13 个 Skill</summary>

- [晶胞与超胞显示](<OVITO/ovito-cell/SKILL.md>) · `ovito-cell`
- [轨迹聚类](<OVITO/ovito-cluster/SKILL.md>) · `ovito-cluster`
- [晶体结构识别](<OVITO/ovito-cna/SKILL.md>) · `ovito-cna`
- [位错提取](<OVITO/ovito-dxa/SKILL.md>) · `ovito-dxa`
- [晶粒分割](<OVITO/ovito-grain/SKILL.md>) · `ovito-grain`
- [轨迹动画](<OVITO/ovito-movie/SKILL.md>) · `ovito-movie`
- [径向分布函数](<OVITO/ovito-rdf/SKILL.md>) · `ovito-rdf`
- [标量场切片](<OVITO/ovito-slice/SKILL.md>) · `ovito-slice`
- [局部应变](<OVITO/ovito-strain/SKILL.md>) · `ovito-strain`
- [周期轨迹展开](<OVITO/ovito-unwrap/SKILL.md>) · `ovito-unwrap`
- [分子结构展示](<OVITO/ovito-view/SKILL.md>) · `ovito-view`
- [Voronoi分析](<OVITO/ovito-voronoi/SKILL.md>) · `ovito-voronoi`
- [点缺陷识别](<OVITO/ovito-ws/SKILL.md>) · `ovito-ws`

</details>

<details>
<summary>ANSYS · 19 个 Skill</summary>

- [声场分析](<ANSYS/ansys-acoustic/SKILL.md>) · `ansys-acoustic`
- [屈曲分析](<ANSYS/ansys-buckling/SKILL.md>) · `ansys-buckling`
- [非线性接触](<ANSYS/ansys-contact/SKILL.md>) · `ansys-contact`
- [瞬态传热](<ANSYS/ansys-cool/SKILL.md>) · `ansys-cool`
- [热应力耦合](<ANSYS/ansys-coupled/SKILL.md>) · `ansys-coupled`
- [蠕变分析](<ANSYS/ansys-creep/SKILL.md>) · `ansys-creep`
- [电磁场](<ANSYS/ansys-em/SKILL.md>) · `ansys-em`
- [疲劳寿命](<ANSYS/ansys-fatigue/SKILL.md>) · `ansys-fatigue`
- [流体流动](<ANSYS/ansys-fluid/SKILL.md>) · `ansys-fluid`
- [断裂力学](<ANSYS/ansys-fracture/SKILL.md>) · `ansys-fracture`
- [流固耦合](<ANSYS/ansys-fsi/SKILL.md>) · `ansys-fsi`
- [谐响应分析](<ANSYS/ansys-harmonic/SKILL.md>) · `ansys-harmonic`
- [显式冲击](<ANSYS/ansys-impact/SKILL.md>) · `ansys-impact`
- [焦耳热耦合](<ANSYS/ansys-joule/SKILL.md>) · `ansys-joule`
- [模态分析](<ANSYS/ansys-modal/SKILL.md>) · `ansys-modal`
- [弹塑性分析](<ANSYS/ansys-plastic/SKILL.md>) · `ansys-plastic`
- [静力结构分析](<ANSYS/ansys-static/SKILL.md>) · `ansys-static`
- [稳态传热](<ANSYS/ansys-thermal/SKILL.md>) · `ansys-thermal`
- [瞬态动力学](<ANSYS/ansys-transient/SKILL.md>) · `ansys-transient`

</details>

<details>
<summary>COMSOL · 20 个 Skill</summary>

- [声场分析](<COMSOL/comsol-acoustic/SKILL.md>) · `comsol-acoustic`
- [电池电化学](<COMSOL/comsol-battery/SKILL.md>) · `comsol-battery`
- [屈曲分析](<COMSOL/comsol-buckling/SKILL.md>) · `comsol-buckling`
- [非线性接触](<COMSOL/comsol-contact/SKILL.md>) · `comsol-contact`
- [瞬态传热](<COMSOL/comsol-cool/SKILL.md>) · `comsol-cool`
- [热应力耦合](<COMSOL/comsol-coupled/SKILL.md>) · `comsol-coupled`
- [蠕变分析](<COMSOL/comsol-creep/SKILL.md>) · `comsol-creep`
- [电磁场](<COMSOL/comsol-em/SKILL.md>) · `comsol-em`
- [流体流动](<COMSOL/comsol-fluid/SKILL.md>) · `comsol-fluid`
- [断裂力学](<COMSOL/comsol-fracture/SKILL.md>) · `comsol-fracture`
- [流固耦合](<COMSOL/comsol-fsi/SKILL.md>) · `comsol-fsi`
- [谐响应分析](<COMSOL/comsol-harmonic/SKILL.md>) · `comsol-harmonic`
- [焦耳热耦合](<COMSOL/comsol-joule/SKILL.md>) · `comsol-joule`
- [模态分析](<COMSOL/comsol-modal/SKILL.md>) · `comsol-modal`
- [压电耦合](<COMSOL/comsol-piezo/SKILL.md>) · `comsol-piezo`
- [弹塑性分析](<COMSOL/comsol-plastic/SKILL.md>) · `comsol-plastic`
- [稀物质输运](<COMSOL/comsol-species/SKILL.md>) · `comsol-species`
- [静力结构分析](<COMSOL/comsol-static/SKILL.md>) · `comsol-static`
- [稳态传热](<COMSOL/comsol-thermal/SKILL.md>) · `comsol-thermal`
- [瞬态动力学](<COMSOL/comsol-transient/SKILL.md>) · `comsol-transient`

</details>

<details>
<summary>Abaqus · 14 个 Skill</summary>

- [屈曲分析](<Abaqus/abaqus-buckling/SKILL.md>) · `abaqus-buckling`
- [非线性接触](<Abaqus/abaqus-contact/SKILL.md>) · `abaqus-contact`
- [瞬态传热](<Abaqus/abaqus-cool/SKILL.md>) · `abaqus-cool`
- [热应力耦合](<Abaqus/abaqus-coupled/SKILL.md>) · `abaqus-coupled`
- [蠕变分析](<Abaqus/abaqus-creep/SKILL.md>) · `abaqus-creep`
- [断裂力学](<Abaqus/abaqus-fracture/SKILL.md>) · `abaqus-fracture`
- [谐响应分析](<Abaqus/abaqus-harmonic/SKILL.md>) · `abaqus-harmonic`
- [显式冲击](<Abaqus/abaqus-impact/SKILL.md>) · `abaqus-impact`
- [模态分析](<Abaqus/abaqus-modal/SKILL.md>) · `abaqus-modal`
- [压电耦合](<Abaqus/abaqus-piezo/SKILL.md>) · `abaqus-piezo`
- [弹塑性分析](<Abaqus/abaqus-plastic/SKILL.md>) · `abaqus-plastic`
- [静力结构分析](<Abaqus/abaqus-static/SKILL.md>) · `abaqus-static`
- [稳态传热](<Abaqus/abaqus-thermal/SKILL.md>) · `abaqus-thermal`
- [瞬态动力学](<Abaqus/abaqus-transient/SKILL.md>) · `abaqus-transient`

</details>

## 许可证

本目录未附独立许可证。各计算软件及其模块的使用权限以对应供应商或开源项目的许可条款为准。

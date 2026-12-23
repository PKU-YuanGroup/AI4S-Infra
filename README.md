<div align="center">

# AI4S-Infra

### 把科学计算、科学制图与实验记录，交给你的 Agent

**一句话接入 · 自然语言驱动 · 结果回传本地**

![HPC](https://img.shields.io/badge/ai4science--hpc-Available-2ea44f?style=flat-square)
![Agent](https://img.shields.io/badge/Codex%20%7C%20Claude%20Code-Agent--Ready-7c3aed?style=flat-square)
[![Figure](https://img.shields.io/badge/ai4science--figure-Available-2ea44f?style=flat-square)](https://github.com/PKU-YuanGroup/AI4S-Figure)
![ELN](https://img.shields.io/badge/ai4science--eln-Coming%20Soon-orange?style=flat-square)

**北京大学—元空AI联合实验室**

[简体中文](README.md) | [English](README.en.md)

</div>

> **面向生物信息、蛋白质结构预测、分子动力学、材料与分子计算等科研场景。**

| 🧪 科学计算 | 🎨 专业科学制图 | 📓 实验记录本 |
| :---: | :---: | :---: |
| **`ai4science-hpc`** | **[`ai4science-figure`](https://github.com/PKU-YuanGroup/AI4S-Figure)** | **`ai4science-eln`** |
| **已可用** | **[已可用 · 点击查看](https://github.com/PKU-YuanGroup/AI4S-Figure)** | **Coming soon · 即将推出** |
| 远程超算作业、软件发现、任务提交与结果回传 | 论文级科研图件、分子与材料可视化 | 记录方法、参数、执行过程与结果 |

### 一句话交给 Agent

> [!TIP]
> 把这句话发给 Codex、Claude Code 或其他支持 Skill 的 Agent：
>
> 「请从 https://github.com/PKU-YuanGroup/AI4S-Infra/ 安装 ai4science-hpc Skill 和本地客户端，按照 SKILL.md 完成配置，引导我设置 API Key，然后帮我执行科研计算任务。」

<p align="center">
  <img src="assets/apply.png" alt="Agent 自动完成 AI4S-Infra 客户端部署与验证" width="100%">
</p>

也可以从命令行添加 Skill：

```sh
npx skills add PKU-YuanGroup/AI4S-Infra --skill ai4science-hpc
```

| 🚀 1 句话接入 | 📦 开箱即用 | 🧪 真实科研工作流 | 🔁 全流程可恢复 |
| :---: | :---: | :---: | :---: |
| 把链接交给 Agent，自动安装、配置、验证 | 安装脚本自动准备 Python 与科学计算依赖 | VASP、ORCA、xtb、分子 ESP 等场景已打通 | 幂等提交、断点续传、日志查看、结果下载 |


## 你可以让 Agent 做什么

- **VASP**：从 CIF 结构生成输入，提交结构优化或静态计算，完成后取回结果。
- **ORCA**：提交分子优化、单点能等计算，读取日志与输出文件。
- **xtb**：运行半经验量子化学计算，整理能量和结构结果。
- **分子 ESP**：完成 ORCA → Multiwfn → VMD → 本地 PNG 的完整静电势出图流程。
- **更多软件**：通过 `discover` 查看当前可用的计算中心、队列和软件。

<p align="center">
  <img src="assets/caculate.png" alt="Agent 完成 Fe 磁性计算并汇总结果" width="100%">
</p>

## 内置科研工作流

> 以下命令需先完成本地客户端安装；安装步骤见下方“快速开始”。

| 工作流 | 提供的能力 |
| --- | --- |
| `molecular-esp` | ORCA → Multiwfn → VMD 分子静电势工作流，以及本地图像后处理。 |
| `vasp-input-generator` | 使用 pymatgen 从结构文件生成 VASP 输入。 |

安装工作流文件：

```powershell
ai4science-hpc skills install --dest .ai4science/skills --force
```

除上述工作流外，`skills install` 还会安装 318 个按软件分类的计算技能，覆盖 Abaqus、ANSYS、COMSOL、CP2K、DeePMD-kit、GROMACS、Gaussian 16、LAMMPS、Multiwfn、ORCA、OVITO、OpenMolcas、Packmol、Quantum ESPRESSO、VASP、VESTA、VMD、xTB，位于 `.ai4science/skills/<skill>/SKILL.md`。可用 `ai4science-hpc --json skills list` 查看完整列表。

执行前让 Agent 阅读 `.ai4science/skills/` 下对应的 `SKILL.md`。`--force` 会覆盖已安装的工作流文件。

也可以直接通过客户端运行内置脚本：

```powershell
ai4science-hpc skills run molecular-esp assets/postprocess_esp.py -- --input esp_iso.tga --output esp.png
ai4science-hpc skills run vasp-input-generator scripts/generate_vasp_inputs.py -- input.cif --task relax --output-dir results/vasp-input
```

## 为什么可靠

- **完整任务生命周期**：上传输入、提交、等待、状态、日志、文件列表、结果下载、取消，一条链路完成。
- **幂等提交**：使用 `--idempotency-key` 时，网络超时或重试不会重复创建作业。
- **断点续传**：大文件中断后继续上传，不需要从头再来。
- **清晰的状态与错误**：区分运行超时、作业失败、部分下载和平台错误，方便 Agent 自动判断。
- **机器可读输出**：管理/计算命令支持 `--json`，退出码稳定，适合 Agent 和脚本调用；`skills run` 的输出和退出码由被运行的脚本决定。
- **真实作业验证**：VASP、ORCA、xtb、分子 ESP 全链路、断点续传和失败恢复均已实测。

## 快速开始

### 方式一：让 Agent 安装（推荐）

把前面的一句话发给 Codex、Claude Code 或其他支持 Skill 的 Agent。Agent 会：

1. 添加 `ai4science-hpc` Skill；
2. 下载并安装本地客户端；
3. 引导你设置 API Key；
4. 执行 `doctor` 和 `discover` 验证环境；
5. 根据你的科研任务准备并提交作业。

目标机器不需要预先安装 Python、pip 或 conda；安装脚本会准备 uv 和 Python，客户端从 GitHub Releases 的 wheel 安装。


### 方式二：手动添加 Skill

在科研项目目录中运行：

```sh
npx skills add PKU-YuanGroup/AI4S-Infra --skill ai4science-hpc
```

按提示选择 Codex、Claude Code 等目标 Agent。
[Skills CLI](https://github.com/vercel-labs/skills) 需要 Node.js 22.20 或更新版本，默认安装到当前项目；添加 `-g` 可供多个项目共用。

这一步只添加 Agent 操作指南，不会安装计算客户端或配置账号。计算客户端需要按下面的步骤单独安装。

### Windows / Linux / macOS

三个平台都使用相同的 uv + GitHub Release wheel 安装方式。

Windows PowerShell：

```powershell
Invoke-WebRequest -Uri "https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest/download/install.ps1" -OutFile install.ps1
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Linux / macOS：

```bash
curl -fsSLO https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest/download/install.sh
bash install.sh
```

安装脚本会自动准备 uv 和 Python，然后从 GitHub Release wheel 安装 `ai4science-hpc[esp,vasp]`。CLI 包本身不经过 PyPI；其 Python 依赖由 uv 从 PyPI 解析。uv 会管理 Python 环境，不需要手动安装 Python、pip 或 conda。

安装完成后，`ai4science-hpc` 通常位于 `~/.local/bin`；如果终端找不到命令，请把该目录加入 `PATH`，或重新打开终端。

### 配置 API Key

从 AI4Science 网站获取 API Key，通过交互方式保存：

```powershell
ai4science-hpc key set
```

也可以通过已有变量传入，避免回显密钥：

```powershell
$key | ai4science-hpc key set
```

密钥保存在用户配置目录中，后续自动复用。`ai4science-hpc key path` 可查看具体位置。请勿将密钥写入对话、代码仓库或日志。

### 检查环境

```powershell
ai4science-hpc --json key status
ai4science-hpc --version
ai4science-hpc --json doctor
ai4science-hpc --json discover
```

随后，Agent 可以按照 [`SKILL.md`](SKILL.md) 检查资源、准备任务脚本、提交计算、监控状态并下载结果。

## 源码与开发

本地客户端 SDK 源码位于 [`sdk/`](sdk/)，本仓库包含客户端与共享模型，不包含服务端实现。发布到 GitHub Releases 的 wheel 由该源码构建。

```bash
cd sdk
uv sync --all-packages
uv run pytest
uv run ai4science-hpc --help
```

构建 wheel：

```bash
cd sdk
uv build --all-packages
```

## 文档导航

本 README 面向科研人员，是快速入门和使用说明。[`SKILL.md`](SKILL.md) 是 Agent 的主要操作入口，包含安装、资源发现、首次成功提交任务和命令退出码约定。

| 资料 | 内容 |
| --- | --- |
| [`references/job-lifecycle.md`](references/job-lifecycle.md) | 任务状态、幂等提交、断点续传、取消与结果下载。 |
| [`references/software-recipes.md`](references/software-recipes.md) | 环境配置、VASP/POTCAR、ORCA 及调度要求。 |
| [`references/troubleshooting.md`](references/troubleshooting.md) | 故障排查、退出码及重试规则。 |
| [`examples/`](examples/) | 任务脚本模板及修改说明。 |
| [`install.ps1`](install.ps1) | Windows 的 uv 安装脚本。 |
| [`install.sh`](install.sh) | Linux / macOS 的 uv 安装脚本。 |
| [`sdk/`](sdk/) | 客户端 SDK 源码与本地开发说明。 |

客户端 wheel 和打包后的内置工作流通过 GitHub Releases 分发；工作流源码位于 [`sdk/`](sdk/)。

## 许可证

[MIT](LICENSE)

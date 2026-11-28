# AI4S-Infra

**以 Agent Skill 的形式，为科研人员提供科学计算、专业科学制图与实验记录能力。**

[English](README.md) | [简体中文](README.zh-CN.md)

**由北京大学—元空AI联合实验室推出。**  
**Launched by the Peking University–YuanKong Intelligence AI Joint Research Laboratory.**

AI4S-Infra 面向各学科科研人员，将科学工作流封装为可复用的 Skill，接入
**Codex、Claude Code 等支持 Skill 的 Agent 类产品**。我们的目标是：
**一步添加 Skill，用自然语言描述科研任务**，让 Agent 根据 Skill 中的操作指南、
工具和工作流，协助完成科学计算、专业制图与实验记录。

项目围绕三类核心能力建设：

| Skill | 核心能力 | 状态 | 覆盖范围 |
| --- | --- | --- | --- |
| `ai4science-hpc` | 科学计算沙箱 | **Available · 已可用** | 面向多学科的计算工作流，包括但不限于生信分析、材料与分子计算、蛋白质结构预测、分子动力学模拟等。当前支持范围见下文。 |
| `ai4science-figure` | 专业科学制图 | **Coming soon · 即将推出** | 数据分析图表、分子与材料可视化，以及面向论文发表的科研图件。 |
| `ai4science-eln` | 科学实验记录本 | **Coming soon · 即将推出** | 记录实验方法、输入、参数、执行过程、结果与产物，支持科研过程的回顾与复现。 |

以上是项目的整体定位。**当前仅 `ai4science-hpc` 已可用，聚焦于通过 Windows 客户端访问远程 HPC 计算资源**。
`ai4science-figure` 和 `ai4science-eln` 尚未开放安装，更多学科计算工作流也将逐步拓展。

## 快速接入

### 方式一：一句话让 Agent 安装（推荐）

将下面这句话复制到 Codex、Claude Code 等支持 Skill 的 Agent 中：

> 请从 https://github.com/PKU-YuanGroup/AI4S-Infra/ 安装 ai4science-hpc Skill 和元空 HPC 本地服务，按照 SKILL.md 完成配置，引导我在本地终端设置 API Key，部署完成后用它帮我执行高性能计算任务。

此方式参考[超算开放平台页面](https://www.e2sci.com/app/open-compute)的 Agent 引导接入流程。
Agent 根据仓库指南安装并验证客户端，你只需在本地终端完成交互式 API Key 配置。
当前计算客户端需要 Windows x64 环境。

### 方式二：通过命令行添加 Skill

在你的科研项目目录中运行：

```sh
npx skills add PKU-YuanGroup/AI4S-Infra --skill ai4science-hpc
```

按提示选择 Codex、Claude Code 等目标 Agent。
[Skills CLI](https://github.com/vercel-labs/skills) 需要 Node.js 22.20 或更新版本，
默认安装到当前项目；添加 `-g` 可供不同项目共用。

这一步添加的是 [`SKILL.md`](SKILL.md) 中的 Agent 操作指南及配套参考资料。
当前计算工作流还需要 Windows x64 客户端和 AI4Science API Key；可按下文配置，
也可让 Agent 引导完成。添加 Skill 本身不会安装计算运行环境或配置账号。

完成配置后，可以直接向 Agent 提出任务，例如：

> 使用 AI4Science HPC Skill，检查可用的计算中心和软件，从我的 CIF 文件生成
> VASP 结构优化输入，并在提交前展示任务方案。任务完成后帮我下载结果。

## ai4science-hpc 内置工作流

| Skill / 工作流 | 提供的能力 |
| --- | --- |
| `molecular-esp` | ORCA → Multiwfn → VMD 分子静电势工作流及本地图像后处理，随客户端分发。 |
| `vasp-input-generator` | 使用 pymatgen 从结构文件生成 VASP 输入，随客户端分发。 |

`ai4science-hpc` 通过 AI4Science HPC API 发现计算中心和软件，提交、监控、取消 SCNet HPC 任务并获取结果。
当前客户端运行于 **Windows x64**。实际可用的软件和资源
以 `discover` 返回的实时目录为准；项目覆盖的研究方向不代表当前版本已支持其中的全部应用。

## 配置计算客户端

### 1. 下载并安装

从 [最新版本发布页](https://github.com/PKU-YuanGroup/AI4S-Infra/releases/latest)
下载 `ai4science-hpc-<version>-windows-x64.zip`，完整解压后，在解压目录打开 PowerShell：

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

发布包内置 Python、Pillow、matplotlib 和 pymatgen，无需单独安装 Python 或 `uv`。
安装器默认将程序复制到 `%LOCALAPPDATA%\Programs\ai4science-hpc`，并加入用户 `PATH`。
使用 `-NoPath` 可跳过 PATH 修改，使用 `-InstallDir <path>` 可指定安装位置。
安装完成后，请打开新的终端。

安装器需要完整发布包中的可执行文件；仅克隆本仓库不包含计算运行环境。

### 2. 配置 API Key

从 AI4Science 网站获取 API Key，通过交互方式保存：

```powershell
ai4science-hpc key set
```

也可以通过已有变量传入，避免回显密钥：

```powershell
$key | ai4science-hpc key set
```

密钥保存在用户配置目录中，后续自动复用。
`ai4science-hpc key path` 可查看具体位置。请勿将密钥写入对话、代码仓库或日志。

### 3. 检查环境与可用资源

```powershell
ai4science-hpc --json key status
ai4science-hpc --version
ai4science-hpc --json doctor
ai4science-hpc --json discover
```

随后，Agent 可按照 [`SKILL.md`](SKILL.md) 检查资源、准备任务脚本、提交计算、
监控状态并下载结果。

## 使用内置科学工作流

将客户端内置的工作流 Skill 提取到当前项目：

```powershell
ai4science-hpc skills install --dest .ai4science/skills --force
```

此命令提取供 Agent 阅读的工作流文件，与向 Agent 添加主 Skill 是两个步骤。
执行工作流前，让 Agent 先阅读 `.ai4science/skills/` 下对应的 `SKILL.md`。
`--force` 会覆盖已安装的工作流文件。

通过客户端运行工作流脚本，以使用内置 Python 和依赖：

```powershell
ai4science-hpc skills run molecular-esp assets/postprocess_esp.py -- --input esp_iso.tga --output esp.png
ai4science-hpc skills run vasp-input-generator scripts/generate_vasp_inputs.py -- input.cif --task relax --output-dir results/vasp-input
```

## 文档导航

本 README 是面向科研人员的快速入门指南。[`SKILL.md`](SKILL.md) 是 Agent 的主要入口，
包含安装、资源发现、首次成功运行任务及命令退出码约定。

| 资料 | 内容 |
| --- | --- |
| [`references/job-lifecycle.md`](references/job-lifecycle.md) | 任务状态、幂等提交、断点续传、取消与结果下载。 |
| [`references/software-recipes.md`](references/software-recipes.md) | 环境配置、VASP/POTCAR、ORCA 及调度要求。 |
| [`references/troubleshooting.md`](references/troubleshooting.md) | 故障排查、退出码及重试规则。 |
| [`examples/`](examples/) | 任务脚本模板及修改说明。 |
| [`install.ps1`](install.ps1) | Windows 用户级客户端安装器。 |

Windows 可执行程序和内置工作流通过 GitHub Releases 分发，不提交到本仓库。

## 参与贡献

欢迎贡献帮助科研人员通过 Agent 完成科学工作的内容：学科专用 Skill、可复现的计算流程、
科学制图工作流、实验记录本集成及文档改进。可以通过 Issue 描述科研需求或提出工作流建议，
也可以提交包含操作指南和示例的 Pull Request。

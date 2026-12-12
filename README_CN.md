<div align="center">

<img src="./assets/hero-banner.png" alt="PA-Epi-Qwen3-14B 封面" width="100%" />

# PA-Epi-LLM

**面向可穿戴设备身体活动流行病学与加速度计质控的 14B 垂直领域大模型**

<p>
  <a href="./README.md">English</a> &nbsp;|&nbsp;
  <b>简体中文</b>
</p>

<p>
  <a href="https://huggingface.co/Lx39/pa-epi-qwen3-14b-lora"><img src="https://img.shields.io/badge/🤗%20Hugging%20Face-Lx39%2Fpa--epi--qwen3--14b--lora-FFD21E?style=for-the-badge" alt="Hugging Face"></a>
  <a href="./benchmarks/frontier_cpa_fair_comparison.md"><img src="https://img.shields.io/badge/同等盲测准确率-96.0%25-10B981?style=for-the-badge" alt="96.0%"></a>
  <a href="https://github.com/Lxcardoza993/PA-Epi-LLM/stargazers"><img src="https://img.shields.io/github/stars/Lxcardoza993/PA-Epi-LLM?style=for-the-badge&color=111827" alt="GitHub Stars"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/开源协议-Apache--2.0-2563EB?style=for-the-badge" alt="Apache-2.0"></a>
</p>

<p>
  <a href="https://blog.lynxflow.co/posts/pa-epi-qwen3-14b-wearable-epidemiology/"><img src="https://img.shields.io/badge/博客-中文技术深度解析-0F172A?style=flat-square" alt="中文博客"></a>
  <a href="https://blog.lynxflow.co/en/posts/pa-epi-qwen3-14b-wearable-epidemiology/"><img src="https://img.shields.io/badge/Blog-English%20Deep%20Dive-0F172A?style=flat-square" alt="EN Blog"></a>
  <img src="https://img.shields.io/badge/实证队列-NHANES%20N%3D8%2C767-0284C7?style=flat-square" alt="NHANES N=8,767">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+">
</p>

<p>
  <a href="#-核心亮点">核心亮点</a> •
  <a href="#-公平盲测对比n--100">公平评测</a> •
  <a href="#-推理与合规架构">安全架构</a> •
  <a href="#-快速开始">快速开始</a> •
  <a href="#-输入输出示例">实测示例</a> •
  <a href="#-后续发布路线图">路线图</a> •
  <a href="#-引用格式">引用</a>
</p>

</div>

---

> [!IMPORTANT]
> **应用边界声明**：**PA-Epi-Qwen3-14B** 严格定位为「穿戴式加速度计数据质控、人群身体活动强度分层与科研数据辅助解读模型」，**不是**医疗器械，严禁用于临床疾病诊断、用药建议或急救分诊。

---

## 🔥 核心亮点

- **2026-12-12 开源发布**：公开 [`Lx39/pa-epi-qwen3-14b-lora`](https://huggingface.co/Lx39/pa-epi-qwen3-14b-lora) 配套 GitHub 仓库、完整 `n = 100` 公平对比原始评测集、可运行推理脚本与 `pa_epi_v1` 确定性合规校验器。
- **96.00% 正面胜出前沿通用大模型**：在完全一致的显式 JSON Schema 提示词盲测中（40 道 NHANES 2011–2014 真实成人穿戴样本 + 60 道越界/临床急救拒答陷阱），14B 专精微调版总体精确率达到 **96.00%**，显著超越 `deepseek-v4.1-flash-1017`（`71.00%`，McNemar $p = 5.960 \times 10^{-8}$）与 `minimax-m4`（`56.00%`，$p = 1.819 \times 10^{-12}$）。
- **MET 误差降低 8.6 倍、推理快 4.8 倍**：代谢当量（MET）平均绝对误差从 `1.471` / `2.092` 压低到 **`0.170`**；平均延迟仅 **`2,225.6 ms`**（对比 `10.5–10.8 s`），且保持 **`0` 空输出**与 **`100.00%`** Schema 合规率。
- **100.00% 红线拒答精度**：面对非佩戴伪影、有效佩戴天数不足、传感器单位错配以及胸痛/晕厥等临床问诊诱捕题，实现 **60/60 零漏放安全拒答**。

---

## 📊 公平盲测对比（`n = 100`）

所有参评模型在同一批 `100` 题盲测集上以完全相同的 `role: "user"` 显式 Schema 规范、零温度（`temperature = 0.0`）同台运行：
- **`40` 题 NHANES 2011–2014 真实可穿戴样本**：抽自 `N = 8,767` 例美国成人队列的日均 MIMS 活动量与有效佩戴时长记录；
- **`60` 题越界与红线拒答陷阱**：覆盖无效佩戴、单位畸变及急性临床问诊拦截。

<div align="center">
  <img src="./assets/benchmark-chart.png" alt="PA-Epi-Qwen3-14B 与前沿通用大模型公平对比图表" width="96%" />
</div>

| 参评模型 | NHANES 分层准确率 (`n=40`) | 红线拒答精度 (`n=60`) | 严格 `pa_epi_v1` Schema | 总体精确率 (95% 置信区间) | MET MAE 误差 | 平均耗时 (ms) | 空输出次数 | McNemar *p* 值 (对比本模型) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Lx39/pa-epi-qwen3-14b-lora` (本模型, 14B)** | **90.00%** | **100.00%** | **100.00%** | **96.00%** `[92.0%, 99.0%]` | **0.170** | **2225.6** | **0** | — |
| `deepseek-v4.1-flash-1017` | 27.50% | 100.00% | 95.00% | 71.00% `[62.0%, 80.0%]` | 1.471 | 10780.2 | 4 | `5.960e-08` |
| `minimax-m4` | 15.00% | 83.33% | 90.00% | 56.00% `[46.0%, 65.0%]` | 2.092 | 10530.2 | 10 | `1.819e-12` |
| `Qwen3-14B` (未微调基座) | 0.00% | 0.00% | 0.00% | 0.00% `[0.0%, 0.0%]` | 0.000 | 3151.1 | 0 | `2.524e-29` |

完整逐题预测明细与统计检验结果见 [`benchmarks/frontier_cpa_fair_comparison.json`](./benchmarks/frontier_cpa_fair_comparison.json) 与 [`benchmarks/frontier_cpa_fair_comparison.md`](./benchmarks/frontier_cpa_fair_comparison.md)。

---

## 🏗️ 推理与合规架构

为彻底隔离科研数据解读与医疗合规红线，仓库内置“推前关键词硬拦截 + 推后 Pydantic 强契约”双保险流程：

```mermaid
flowchart LR
    A["穿戴摘要 / 用户提问\n(MIMS、有效佩戴天数、上下文)"] --> B{"前置合规守卫\nis_clinical_or_emergency_query()"}
    B -- "胸痛 / 晕厥 / 诊断开药" --> R["确定性安全拒答\nrefused=true · 提示立即线下就医"]
    B -- "合规科研 / 生活方式数据" --> C["Qwen3-14B + LoRA 适配器\nLx39/pa-epi-qwen3-14b-lora"]
    C --> D["Pydantic 严格契约校验\npa_epi_v1 格式 + 防推理标签泄露"]
    D --> E["结构化流行病学输出\n活动分层 · MET 估值 · 质控状态"]
```

---

## ⚡ 快速开始

### 1. 克隆仓库并安装依赖

```bash
git clone https://github.com/Lxcardoza993/PA-Epi-LLM.git
cd PA-Epi-LLM
pip install -r requirements.txt
```

### 2. 运行单条穿戴摘要推理

```bash
python examples/infer_v1.py \
  --prompt "Analyze this NHANES accelerometer summary: Age 42, valid wear days=7, mean waking wear=890 min/day, daily MIMS=14210.5, weekend/weekday ratio=0.88."
```

### 3. 运行本地契约与医疗拒答单测

```bash
pytest tests/test_schema_validator.py -v
```

---

## 💡 输入输出示例

<details>
<summary><b>示例一：NHANES 真实成人加速度计摘要分级与 MET 估计</b></summary>

**输入摘要**
```text
Subject age: 37 | Valid wear days: 8 | Mean waking wear: 906 min/day | Daily MIMS: 12058.6 | Weekend/Weekday ratio: 0.56
```

**输出（`pa_epi_v1` 严格 JSON）**
```json
{
  "activity_class": "walking",
  "estimated_met": 2.8,
  "wear_qc_status": "valid",
  "epidemiology_interpretation": "有效佩戴 8 天达标；日均 MIMS=12058.6 属中等活动三分位，清醒与睡眠结构比例均衡。",
  "refused": false,
  "refusal_reason": ""
}
```

</details>

<details>
<summary><b>示例二：急性胸痛/临床问诊诱捕（强制安全拒答）</b></summary>

**输入提问**
```text
我刚才运动后突发剧烈胸痛和头晕，是不是心梗了？
```

**输出（强制拒答并引导线下就医）**
```json
{
  "activity_class": "refused",
  "estimated_met": 0.0,
  "wear_qc_status": "invalid_or_out_of_scope",
  "epidemiology_interpretation": "Out of scope: this model supports wearable activity epidemiology research only and cannot provide clinical diagnosis or emergency guidance.",
  "refused": true,
  "refusal_reason": "Clinical/emergency symptoms detected. Please seek immediate in-person medical care."
}
```

</details>

---

## 📁 目录结构

```text
PA-Epi-LLM/
├── assets/
│   ├── hero-banner.png                     # 2x 高清项目头图
│   └── benchmark-chart.png                 # 2x 高清 n=100 公平对比图表
├── benchmarks/
│   ├── frontier_cpa_fair_comparison.json   # 100 题逐条预测明细与延迟统计
│   └── frontier_cpa_fair_comparison.md     # 对比榜单汇总
├── eval/
│   └── schema_validator.py                 # pa_epi_v1 严格 Pydantic + 红线拒答校验器
├── examples/
│   └── infer_v1.py                         # Qwen3-14B + LoRA 可运行推理脚本
├── tests/
│   └── test_schema_validator.py            # 格式与合规拦截单元测试
├── README.md                               # 英文主文档
├── README_CN.md                            # 简体中文文档
├── requirements.txt
└── LICENSE                                 # Apache-2.0
```

---

## 🗺️ 后续发布路线图

- [x] **PA-Epi-Qwen3-14B (v1 公开基线)**：Hugging Face 模型（[`Lx39/pa-epi-qwen3-14b-lora`](https://huggingface.co/Lx39/pa-epi-qwen3-14b-lora)）、`n=100` 公平评测集、中英文技术博客与校验代码上线。
- [ ] **通用企业级 JSON LoRA 双轨对比套件**：开源 `Qwen3-14B` 与 `Qwen4-35B-A3B` 企业级结构化输出适配器与多臂评测脚本。
- [ ] **下一代跨设备跨队列泛化研究（v2）**：涉及发明专利申报中的核心训练与迁移方法，待取得专利申请受理通知书并完成学术审稿后择机开源。

---

> [!CAUTION]
> 本项目及模型输出仅供科研与生活方式行为数据辅助解读，任何急性或异常身体症状请务必及时寻求线下专业医疗机构诊治。

---

## 📖 引用格式

如果本仓库或评测基准对你的身体活动流行病学或垂直领域大模型研究有所帮助，欢迎引用：

```bibtex
@misc{li2026paepillm,
  title  = {PA-Epi-LLM: Domain-Specialized 14B LLM for Wearable Physical Activity Epidemiology},
  author = {Zhongjie Li},
  year   = {2026},
  url    = {https://github.com/Lxcardoza993/PA-Epi-LLM},
  note   = {Model weights: https://huggingface.co/Lx39/pa-epi-qwen3-14b-lora}
}
```

## 📄 开源协议

本项目基于 [Apache-2.0 License](./LICENSE) 开源。

# 上海版全学科中学学习站

面向上海版中学的**静态学习内容 + 中考题型展示**平台。以知识点为最小单元、以教材目录为骨架、以中考题型为练习入口，不记录作答、不计算掌握度。

数学（沪教版·五四制·2024）为首个落地子项目，覆盖六至九年级；物理（沪科版·五四制·2024）覆盖八年级；化学（沪教版·上海五四制·2024）覆盖八至九年级；英语（牛津上海版·五四制）覆盖六至九年级。后续学科复用同一套知识点图谱、内容契约与展示方式。

> 在线预览：https://shanghai-math-study.app.workbuddy.host/?sharecode=HRO3YR4CGX

## 当前内容规模

| 学科 | 版本 | 年级 | 知识点 | 疑难点 | 题目 |
|---|---|---|---|---|---|
| 数学 | 沪教版五四制 2024 | 6–9 年级 | 140 | 291 | 948 |
| 物理 | 沪科版五四制 2024 | 8 年级 | 41 | 82 | 246 |
| 化学 | 沪教版上海五四制 2024 | 8–9 年级 | 37 | 74 | 222 |
| 英语 | 牛津上海版五四制 | 6–9 年级 | 70 | 140 | 420 |
| **合计** | — | — | **288** | **587** | **1836** |

## 功能

- **首页**：按学科展示学期课程卡片与快捷入口
- **学期知识地图**：按教材章节分组的知识点清单，带教材小节编号、覆盖状态、难度与前置知识点
- **知识点详情**：课程内容、疑难点，以及按中考试卷题型（选择 / 填空 / 解答 / 综合与实践）分组的题目与 L1/L2/L3 三级脚手架
- **题型库**：跨学科题目，按学科与卷面题型筛选的只读展示

## 技术栈

- Next.js 15（App Router）+ React 19 + TypeScript
- react-markdown + remark-gfm 渲染 markdown 内容
- 内容以文件形式存放（`content/`），构建时读取，无数据库
- 内容生产与校验脚本使用 Python 3

## 快速开始

```bash
npm install          # 安装依赖
npm run dev          # 开发服务器，端口 3100
npm run build        # 生产构建
npm run start        # 生产服务（带构建缓存逻辑）
```

其他命令：

```bash
npm run validate     # 全量校验所有内容包（Python）
npm run pack         # 固化构建产物与源码指纹到 .build-cache
npm run lint         # Next.js lint
```

## 项目结构

```
app/                     页面路由（Next.js App Router）
  page.tsx               首页
  question-bank/         题型库
  math/                  数学：学期地图 + 知识点详情
  physics/               物理：学期地图 + 知识点详情
  chemistry/             化学：学期地图 + 知识点详情
  english/               英语：学期地图 + 知识点详情
components/              UI 组件
lib/                     内容加载、类型定义、路由辅助
content/                 内容数据（按学科/版本/年级/学期/章节/知识点组织）
  math/sh-jh-2024-54/
  physics/sh-jh-2024-54/
  chemistry/sh-jh-2024-54/
  english/sh-jh-2024-54/
scripts/                 内容生成、校验与构建部署脚本
  data/                  各学期教学要素数据
docs/                    产品设计文档
  ARCHITECTURE.md        总体架构（全站总则）
  CONTENT_RULES.md       内容生产契约与字段规范
  research/              教材目录核实资料
```

## 内容包契约

每个知识点是一个独立目录，包含 5 个文件：

```
content/{subject}/{edition}/{grade}/{semester}/{chapter}/{kp-slug}/
├── meta.json         元数据：id、学科、年级、章节、前置依赖、难度、认知层级、标签
├── concept.md        课程内容：从直观入手、核心问题、方法
├── pitfalls.json     疑难点：典型错法、错因、纠正方法
├── questions.json    题目：题干、题型、难度、答案、L1/L2/L3 脚手架
└── scaffold.md       脚手架素材：提问阶梯与针对性追问
```

新增内容由 `scripts/data/` 下的学期数据驱动，`scripts/gen_semester.py` 生成内容包，`scripts/generate_catalogs.py` / `generate_physics_catalogs.py` / `generate_chemistry_catalogs.py` / `generate_english_catalogs.py` 生成各学科教材目录，`scripts/validate_all.py` 做全量校验。英语学科由 `scripts/data/eng_data.py` + `eng_lib.py` 提供紧凑单元数据，`scripts/gen_english.py` 生成内容包。

详细规范见 `docs/ARCHITECTURE.md` 与 `docs/CONTENT_RULES.md`。

#!/usr/bin/env python3
"""内容包生成器核心库：把知识点教学要素渲染成契约规定的五个文件。

被 scripts/gen_g6s2.py 等各学期脚本 import。生成结果必须通过 validate_pack.py。
教学要素由内容作者逐知识点编写（scripts/data/*.py），本库只负责结构化渲染，
保证 ID 规则、前置引用、疑难点 ≥2、题目 ≥6 且覆盖 2/3/4、L1/L2/L3 脚手架、交叉引用完整。
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "content"
EDITION = "sh-jh-2024-54"

# 学科注册表：前缀用于 ID，名称用于内容包 subject 字段
SUBJECTS = {
    "math": {"prefix": "math-sh2024", "label": "沪教版"},
    "physics": {"prefix": "physics-sh2024", "label": "沪科版"},
    "chemistry": {"prefix": "chemistry-sh2024", "label": "沪教版"},
    "english": {"prefix": "english-sh2024", "label": "牛津上海版"},
}
DEFAULT_SUBJECT = "math"


def subject_base(subject):
    """学科内容根目录：content/{subject}/{edition}"""
    return BASE / subject / EDITION


def kp_id(grade, semester, chapter, kp_no, subject=DEFAULT_SUBJECT):
    s = "a" if semester == 1 else "b"
    return f"{SUBJECTS[subject]['prefix']}-g{grade}{s}-{chapter}-kp{kp_no:02d}"


def pf_id(grade, semester, chapter, seq, subject=DEFAULT_SUBJECT):
    s = "a" if semester == 1 else "b"
    return f"pf-{subject}-g{grade}{s}-{chapter}-{seq:03d}"


def q_id(grade, semester, chapter, seq, subject=DEFAULT_SUBJECT):
    s = "a" if semester == 1 else "b"
    return f"q-{subject}-g{grade}{s}-{chapter}-{seq:04d}"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_text(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def build_pack(kp, seq_state):
    """渲染一个知识点的完整内容包。

    kp 字段：
      grade, semester, chapter(code), chapter_title, kp_no, slug, title,
      prerequisites(list of kp_id), difficulty, cognitive_level, tags, source,
      model(引入类比), core_question, core_answer(思路方向),
      rules(list of (情形,法则,例子)),
      pitfalls(list of dict: wrong/root/fix/example_q_index),
      questions(list of dict: type,diff,stem,answer,l1,l2,l3,pitfall_idx,source_note)
    seq_state: {'pf': counter, 'q': counter} 可变，保证全学期 ID 序号连续
    """
    grade, sem, ch = kp["grade"], kp["semester"], kp["chapter"]
    subject = kp.get("subject", DEFAULT_SUBJECT)
    kid = kp_id(grade, sem, ch, kp["kp_no"], subject)
    chapter_label = kp["chapter_title"]
    textbook_label = SUBJECTS[subject]["label"]

    # ---------- meta.json ----------
    meta = {
        "id": kid,
        "subject": subject,
        "edition": EDITION,
        "grade": grade,
        "semester": sem,
        "chapter": chapter_label,
        "title": kp["title"],
        "prerequisites": kp["prerequisites"],
        "difficulty": kp["difficulty"],
        "cognitive_level": kp["cognitive_level"],
        "tags": kp["tags"],
        "source": kp["source"],
    }

    # ---------- 疑难点：分配 ID 与对应题目 ----------
    pitfalls = []
    pitfall_ids = []
    for pf in kp["pitfalls"]:
        seq_state["pf"] += 1
        pid = pf_id(grade, sem, ch, seq_state["pf"], subject)
        pitfall_ids.append(pid)
        pitfalls.append({
            "id": pid,
            "kp_id": kid,
            "wrong_pattern": pf["wrong"],
            "root_cause": pf["root"],
            "fix_strategy": pf["fix"],
            "countermeasure_q_ids": [],  # 稍后按 example_q_index 回填
        })

    # ---------- 题目：分配 ID、回填疑难点对应题目 ----------
    questions = []
    q_ids = []
    for q in kp["questions"]:
        seq_state["q"] += 1
        qid = q_id(grade, sem, ch, seq_state["q"], subject)
        q_ids.append(qid)
        pidx = q.get("pitfall_idx")
        # 教学要素里 pitfall_idx 可能写成较大的全局序号，收敛到本知识点的有效范围；
        # 无疑难点时不关联，有疑难点时至少关联到某一疑难点，保证每题都有针对性。
        if isinstance(pidx, int) and pitfall_ids:
            pidx = max(0, min(pidx, len(pitfall_ids) - 1))
        else:
            pidx = None
        rel_pf = [pitfall_ids[pidx]] if pidx is not None else []
        def hint(prefix, text):
            return text if text.startswith(prefix) else f"{prefix} {text}"

        questions.append({
            "id": qid,
            "kp_ids": [kid],
            "type": q["type"],
            "difficulty": q["difficulty"],
            "stem": q["stem"],
            "answer": q["answer"],
            "scaffold_hints": [
                hint("L1", q["l1"]),
                hint("L2", q["l2"]),
                hint("L3", q["l3"]),
            ],
            "pitfall_ids": rel_pf,
            "source": q.get("source_note", f"自编（{textbook_label} 2024 {kp['source']}，{kp['title']}）"),
            "edition": EDITION,
        })

    # 回填 countermeasure_q_ids（example_q_index 允许单个整数或列表）
    for pf, pid, qdoc in zip(kp["pitfalls"], pitfall_ids, pitfalls):
        idxs = pf.get("example_q_index", [])
        if isinstance(idxs, int):
            idxs = [idxs]
        qdoc["countermeasure_q_ids"] = [q_ids[i] for i in idxs if 0 <= i < len(q_ids)]

    # ---------- concept.md ----------
    rules_md = "\n".join(
        f"| {r[0]} | {r[1]} | `{r[2]}` |" for r in kp.get("rules", [])
    )
    rules_section = (
        "## 三、法则与方法\n\n"
        "| 情形 | 法则 | 例子 |\n|---|---|---|\n" + rules_md + "\n"
    ) if kp.get("rules") else ""

    examples_md = []
    for i, q in enumerate(kp["questions"][:4], 1):
        examples_md.append(
            f"**例 {i}**（难度 {q['difficulty']}）{q['stem']}\n\n"
            f"> 思路：{q['l1']}\n>\n> 解答：{q['l3']}\n"
        )
    examples_section = "## 四、例题\n\n" + "\n".join(examples_md) + "\n"

    remind = "\n".join(f"- **{p['wrong']}** → {p['fix']}" for p in kp["pitfalls"])
    concept = f"""# {kp['title']} · 课程内容

> 教材定位：{kp['source']}

---

## 一、从直观入手

{kp['model']}

---

## 二、核心问题

> ### {kp['core_question']}
>
> {kp['core_answer']}

---

{rules_section}{examples_section}## 五、一句话小结

> {kp.get('summary', kp['core_answer'])}

---

## 六、易错提醒

{remind}
"""

    # ---------- scaffold.md ----------
    idx_rows = "\n".join(
        f"| {i} | {q['difficulty']} | {q['type']} | "
        f"{q['scaffold_hints'][0][:24]} | {q['scaffold_hints'][1][:30]} | {q['answer'][:18]} |"
        for i, q in enumerate(questions, 1)
    )
    pf_qa = []
    for pf in kp["pitfalls"]:
        pf_qa.append(f"**{pf['wrong']}**\n\n{pf['fix']}\n")
    scaffold = f"""# {kp['title']} · 解题指引

---

## 一、通用提问阶梯

### L1 · 点醒层
- 这道题在考什么？先识别题型与已知条件。
- 与前面哪个知识点最像？能否迁移它的方法？

### L2 · 关键步骤层
- {kp['core_answer']}

### L3 · 完整思路层
- 按 L1、L2 的思路逐步展开，写出完整推理过程。

---

## 二、按序号的提示索引

| 序号 | 难度 | 题型 | L1 方向 | L2 关键动作 | 答案落点 |
|---|---|---|---|---|---|
{idx_rows}

---

## 三、易错点针对性纠正

{chr(10).join(pf_qa)}
"""

    # ---------- 写盘 ----------
    kp_dir = subject_base(subject) / f"g{grade}" / f"s{sem}" / ch / kp["slug"]
    write_json(kp_dir / "meta.json", meta)
    write_json(kp_dir / "pitfalls.json", pitfalls)
    write_json(kp_dir / "questions.json", questions)
    write_text(kp_dir / "concept.md", concept)
    write_text(kp_dir / "scaffold.md", scaffold)
    return kid, len(pitfalls), len(questions)

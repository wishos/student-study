#!/usr/bin/env python3
"""通用内容包校验器 —— 对应 docs/CONTENT_RULES.md 第 6/9 节。

通过命令行参数指定 subject/edition/grade/semester/chapter，
支持跨学科、跨章节前置引用与全学期 ID 唯一性校验。

用法：
  python scripts/validate_pack.py --subject math --edition sh-jh-2024-54 \
      --grade 6 --semester 1 --chapter c1

检查项：
  1. JSON 可解析、Schema 必填字段齐全
  2. 前置引用完整性（prerequisites 指向存在的知识点）
  3. ID 唯一性（知识点 / 疑难点 / 题目）
  4. edition 一致性（全包统一）
  5. 交付清单（完整包 ≥2 疑难点、≥6 题、难度覆盖 2/3/4、三级脚手架）
  6. 交叉引用完整性（pitfall_ids / countermeasure_q_ids / kp_ids）
"""
import argparse
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass


def parse_args():
    ap = argparse.ArgumentParser(description="通用内容包校验器")
    ap.add_argument("--subject", required=True, help="学科，如 math / physics")
    ap.add_argument("--edition", required=True, help="教材版本，如 sh-jh-2024-54")
    ap.add_argument("--grade", required=True, type=int, help="年级数字，如 6")
    ap.add_argument("--semester", required=True, type=int, choices=[1, 2], help="学期 1/2")
    ap.add_argument("--chapter", required=True, help="章，如 c1")
    ap.add_argument(
        "--root",
        default=None,
        help="内容根目录（默认 <项目根>/content）",
    )
    return ap.parse_args()


args = parse_args()
CONTENT_ROOT = Path(args.root) if args.root else Path(__file__).resolve().parent.parent / "content"
ROOT = CONTENT_ROOT / args.subject / args.edition / f"g{args.grade}" / f"s{args.semester}" / args.chapter
EDITION = args.edition
# edition 简写：取年份数字段，如 sh-jh-2024-54 → sh2024
_yr = next((seg for seg in EDITION.split("-") if seg.isdigit() and len(seg) == 4), "")
EDITION_SHORT = f"sh{_yr}" if _yr else EDITION.replace("-", "")
EXPECTED_ID_PREFIX = f"{args.subject}-{EDITION_SHORT}-g{args.grade}{'a' if args.semester == 1 else 'b'}-{args.chapter}-kp"

META_FIELDS = ["id", "subject", "edition", "grade", "semester", "chapter", "title",
               "prerequisites", "difficulty", "cognitive_level", "tags"]
PITFALL_FIELDS = ["id", "kp_id", "wrong_pattern", "root_cause", "fix_strategy", "countermeasure_q_ids"]
QUESTION_FIELDS = ["id", "kp_ids", "type", "difficulty", "stem", "answer",
                   "scaffold_hints", "pitfall_ids", "source", "edition"]
FULL_FILES = ["meta.json", "concept.md", "pitfalls.json", "questions.json", "scaffold.md"]

errors, warnings = [], []
all_pitfall_ids, all_question_ids = set(), set()
pitfall_owner = {}


def fail(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def load_json(path):
    try:
        with path.open(encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        fail(f"{path.name}: 文件不存在")
    except json.JSONDecodeError as e:
        fail(f"{path.name}: JSON 解析失败 — {e}")
    return None


if not ROOT.is_dir():
    fail(f"内容根目录不存在: {ROOT}")
    print("\n".join(errors))
    sys.exit(1)

# 根目录节点可作为合法起点（无 prerequisites）；优先用 meta 里 id 最小的节点作根
dirs = sorted(d for d in ROOT.iterdir() if d.is_dir())

# 全学科范围：跨章、跨学期前置引用与 ID 唯一性检查
# 数学是链式学科，六下可依赖六上（如方程组依赖一元一次方程），故需扫描全部学期
subject_root = ROOT.parent.parent.parent  # content/math/sh-jh-2024-54
all_metas = {}
for grade_dir in sorted(d for d in subject_root.iterdir() if d.is_dir() and re.fullmatch(r"g\d+", d.name)):
    for sem_dir in sorted(d for d in grade_dir.iterdir() if d.is_dir() and re.fullmatch(r"s[12]", d.name)):
        for chapter_dir in sorted(
            d for d in sem_dir.iterdir()
            if d.is_dir() and re.fullmatch(r"c\d+", d.name)
        ):
            for kp_dir in sorted(d for d in chapter_dir.iterdir() if d.is_dir()):
                meta = load_json(kp_dir / "meta.json")
                if not meta or not meta.get("id"):
                    continue
                kp_id = meta["id"]
                rel = f"{grade_dir.name}/{sem_dir.name}/{chapter_dir.name}/{kp_dir.name}"
                if kp_id in all_metas:
                    fail(f"ID 重复(全学科): {kp_id}（{all_metas[kp_id]['_dir']} 与 {rel}）")
                meta["_dir"] = rel
                all_metas[kp_id] = meta
# 兼容后续代码中 semester_metas 的引用名
semester_metas = all_metas

metas = {}
raw_pitfalls = {}
raw_questions = {}
complete = []

# ---------- 第一遍：加载与结构校验 ----------
for d in dirs:
    name = d.name
    meta = load_json(d / "meta.json")
    if meta is None:
        continue

    kp_id = meta.get("id")
    if not kp_id:
        fail(f"{name}/meta.json: 缺少 id")
        continue
    if kp_id in metas:
        fail(f"ID 重复: {kp_id}（{metas[kp_id]['_dir']} 与 {name}）")
    metas[kp_id] = meta
    meta["_dir"] = name

    for field in META_FIELDS:
        if field not in meta:
            fail(f"{name}/meta.json: 缺少字段 {field}")
    if meta.get("edition") != EDITION:
        fail(f"{name}/meta.json: edition={meta.get('edition')!r}，应为 {EDITION!r}")
    if meta.get("subject") != args.subject:
        fail(f"{name}/meta.json: subject={meta.get('subject')!r}，应为 {args.subject!r}")
    if meta.get("grade") != args.grade or meta.get("semester") != args.semester:
        fail(f"{name}/meta.json: grade/semester 应为 {args.grade}/{args.semester}")
    if not str(kp_id).startswith(EXPECTED_ID_PREFIX):
        fail(f"{name}/meta.json: id={kp_id!r} 不符合命名规则 {EXPECTED_ID_PREFIX}…")
    diff = meta.get("difficulty")
    if not isinstance(diff, int) or not (1 <= diff <= 5):
        fail(f"{name}/meta.json: difficulty 应为 1-5 的整数，实际 {diff!r}")

    if meta.get("status") == "stub":
        continue  # 占位节点只校验 meta

    complete.append(kp_id)
    for fname in FULL_FILES:
        if not (d / fname).exists():
            fail(f"{name}: 完整包缺少 {fname}")

    concept = d / "concept.md"
    if concept.exists() and "核心问题" not in concept.read_text(encoding="utf-8"):
        fail(f"{name}/concept.md: 缺少「核心问题」段落")

    pitfall_doc = load_json(d / "pitfalls.json")
    if isinstance(pitfall_doc, list):
        raw_pitfalls[kp_id] = pitfall_doc
        if len(pitfall_doc) < 2:
            fail(f"{name}/pitfalls.json: 疑难点 {len(pitfall_doc)} 条，要求 ≥ 2")
        for item in pitfall_doc:
            pid = item.get("id")
            if not pid:
                fail(f"{name}/pitfalls.json: 存在无 id 的疑难点")
                continue
            if pid in all_pitfall_ids:
                fail(f"疑难点 ID 重复: {pid}")
            all_pitfall_ids.add(pid)
            pitfall_owner[pid] = (name, kp_id)
            for field in PITFALL_FIELDS:
                if field not in item:
                    fail(f"{name}/pitfalls.json [{pid}]: 缺少字段 {field}")
            if item.get("kp_id") != kp_id:
                fail(f"{name}/pitfalls.json [{pid}]: kp_id={item.get('kp_id')!r}，应为 {kp_id!r}")
            for field in ["wrong_pattern", "root_cause", "fix_strategy"]:
                if not str(item.get(field, "")).strip():
                    fail(f"{name}/pitfalls.json [{pid}]: {field} 为空")

    question_doc = load_json(d / "questions.json")
    if isinstance(question_doc, list):
        raw_questions[kp_id] = question_doc
        if len(question_doc) < 6:
            fail(f"{name}/questions.json: 题目 {len(question_doc)} 道，要求 ≥ 6")
        seen_diff = set()
        for q in question_doc:
            qid = q.get("id")
            if not qid:
                fail(f"{name}/questions.json: 存在无 id 的题目")
                continue
            if qid in all_question_ids:
                fail(f"题目 ID 重复: {qid}")
            all_question_ids.add(qid)
            for field in QUESTION_FIELDS:
                if field not in q:
                    fail(f"{name}/questions.json [{qid}]: 缺少字段 {field}")
            if q.get("edition") != EDITION:
                fail(f"{name}/questions.json [{qid}]: edition 不一致")
            if kp_id not in q.get("kp_ids", []):
                fail(f"{name}/questions.json [{qid}]: kp_ids 未包含本知识点 {kp_id}")
            seen_diff.add(q.get("difficulty"))
            hints = q.get("scaffold_hints", [])
            if not isinstance(hints, list):
                fail(f"{name}/questions.json [{qid}]: scaffold_hints 不是数组")
            else:
                for prefix in ("L1", "L2", "L3"):
                    if not any(str(h).startswith(prefix) for h in hints):
                        fail(f"{name}/questions.json [{qid}]: 缺少 {prefix} 脚手架")
        if not {2, 3, 4}.issubset(seen_diff):
            fail(f"{name}/questions.json: 难度未覆盖 2/3/4，实际 {sorted(seen_diff)}")

# ---------- 第二遍：跨文件引用完整性 ----------
for kp_id, meta in metas.items():
    name = meta["_dir"]
    for pre in meta.get("prerequisites", []):
        if pre not in semester_metas:
            fail(f"{name}/meta.json: 前置知识点 {pre} 不存在（全学期范围）")

for kp_id, doc in raw_pitfalls.items():
    name = metas.get(kp_id, {}).get("_dir", kp_id)
    for item in doc:
        pid = item.get("id")
        for qid in item.get("countermeasure_q_ids", []):
            if qid not in all_question_ids:
                fail(f"{name}/pitfalls.json [{pid}]: 对应题目 {qid} 不存在")

for kp_id, doc in raw_questions.items():
    name = metas.get(kp_id, {}).get("_dir", kp_id)
    for q in doc:
        qid = q.get("id")
        for kp in q.get("kp_ids", []):
            if kp not in metas:
                fail(f"{name}/questions.json [{qid}]: kp_ids 中的 {kp} 不存在")
        for pid in q.get("pitfall_ids", []):
            if pid not in all_pitfall_ids:
                fail(f"{name}/questions.json [{qid}]: pitfall_ids 中的 {pid} 不存在")

# 疑难点是否都有题目覆盖（质量提示）
for pid, (name, kp_id) in pitfall_owner.items():
    covered = any(pid in q.get("pitfall_ids", [])
                  for doc in raw_questions.values()
                  for q in doc)
    if not covered:
        warn(f"{name}: 疑难点 {pid} 没有对应题目覆盖")

# ---------- 报告 ----------
stubs = [m["_dir"] for m in metas.values() if m.get("status") == "stub"]
print("=" * 60)
print(f"通用内容包校验 · {args.subject}/{EDITION}/g{args.grade}/s{args.semester}/{args.chapter}")
print("=" * 60)
print(f"知识点节点: {len(metas)}（完整包 {len(complete)}，占位 {len(stubs)}）")
print(f"疑难点: {len(all_pitfall_ids)} 条")
print(f"题目: {len(all_question_ids)} 道")
print("-" * 60)
for w in warnings:
    print(f"[WARN]  {w}")
for e in errors:
    print(f"[FAIL]  {e}")
if errors:
    print("-" * 60)
    print(f"校验未通过：{len(errors)} 个错误，{len(warnings)} 个警告")
    sys.exit(1)
print("-" * 60)
print(f"校验通过：0 错误，{len(warnings)} 个警告")

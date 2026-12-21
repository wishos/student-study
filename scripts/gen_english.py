#!/usr/bin/env python3
"""英语内容生成驱动：读取 eng_data.SEMESTERS，展开为内容包并渲染。

前置依赖按同册链式：每个单元依赖紧邻的前一单元（按章内 kp_no 顺序），
跨章则依赖上一章最后一个单元；全册第一个单元无前置。
"""
import importlib
import json
import sys
from collections import defaultdict
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SCRIPTS / "data"))

from gen_pack_lib import build_pack, subject_base, kp_id
from eng_lib import E, expand
import eng_data

SUBJECT = "english"
EDITION = "sh-jh-2024-54"


def build_kp_ids(unit_rows, grade, sem):
    """(chapter, kp_no) -> 绝对 id 映射。"""
    return {
        (ch, no): kp_id(grade, sem, ch, no, SUBJECT)
        for (ch, slug, no, *_) in unit_rows
    }


def main():
    total_kp = total_pf = total_q = 0
    for term, unit_rows in eng_data.SEMESTERS.items():
        grade = int(term[1])
        sem = int(term[3])
        catalog_path = subject_base(SUBJECT) / f"g{grade}" / f"s{sem}" / "catalog.json"
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        chapter_titles = {ch["code"]: ch["title"] for ch in catalog["chapters"]}

        # 按章内顺序重算 kp_no（catalog 采用每章从 kp01 开始的编号），
        # 并记录 (chapter, 章内序号) -> 绝对 id，供前置引用。
        chapter_counter = defaultdict(int)
        numbered = []
        for row in unit_rows:
            ch = row[0]
            chapter_counter[ch] += 1
            numbered.append((ch, chapter_counter[ch]))
        all_ids = {
            (ch, no): kp_id(grade, sem, ch, no, SUBJECT)
            for (ch, no) in numbered
        }

        # 生成前置链：按全册顺序，第一个单元无前置，其余依赖前一个单元（章内编号）
        seq = defaultdict(lambda: {"pf": 0, "q": 0})
        for i, row in enumerate(unit_rows):
            ch, slug, _orig_no, title, gname, rule, example, vocab, meaning = row
            no = numbered[i][1]
            pre = [numbered[i - 1]] if i > 0 else []
            u = E(ch, slug, no, title, gname, rule, example, vocab, meaning,
                  preqs=pre, difficulty=2 if grade <= 7 else 3,
                  cognitive="理解" if grade <= 7 else "应用")
            kp = expand(u, grade, sem, SUBJECT, chapter_titles[ch],
                        lambda c, n: kp_id(grade, sem, c, n, SUBJECT), all_ids)
            kp["subject"] = SUBJECT
            kp["grade"] = grade
            kp["semester"] = sem
            kp["chapter_title"] = chapter_titles[ch]
            kid, npf, nq = build_pack(kp, seq[ch])
            total_kp += 1
            total_pf += npf
            total_q += nq
            print(f"  {term} {kid} 疑难点{npf} 题{nq}")
    print(f"英语合计: {total_kp} 知识点 / {total_pf} 疑难点 / {total_q} 题")


if __name__ == "__main__":
    main()

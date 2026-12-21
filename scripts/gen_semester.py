#!/usr/bin/env python3
"""通用内容生成驱动：读取某学期 data 模块的 PACKS，渲染全部内容包。

用法： python scripts/gen_semester.py g6s2
导入 scripts/data/<学期>.py 的 PACKS 列表，逐包调用 gen_pack_lib.build_pack。
seq_state 按 (章, 学期) 维护 pf/q 连续序号，保证全学期 ID 唯一。
"""
import importlib
import sys
from collections import defaultdict
from pathlib import Path

from gen_pack_lib import build_pack, subject_base, DEFAULT_SUBJECT

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SCRIPTS / "data"))


def main():
    if len(sys.argv) < 2:
        print("用法: python scripts/gen_semester.py <学期>，如 g6s2")
        sys.exit(1)
    term = sys.argv[1]
    mod = importlib.import_module(term)
    packs = mod.PACKS
    grade, semester = mod.G, mod.S
    subject = getattr(mod, "SUBJECT", DEFAULT_SUBJECT)

    # 从对应学科的 catalog.json 读取章代码→章标题映射
    import json
    catalog_path = (
        subject_base(subject) / f"g{grade}" / f"s{semester}" / "catalog.json"
    )
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    chapter_titles = {ch["code"]: ch["title"] for ch in catalog["chapters"]}

    # 注入 subject/grade/semester/chapter_title（教学要素文件只写章内相对信息）
    for kp in packs:
        kp["subject"] = subject
        kp["grade"] = grade
        kp["semester"] = semester
        kp["chapter_title"] = chapter_titles[kp["chapter"]]

    # 按章维护序号计数：同章内 pf/q 连续，跨章重置（ID 含章代码，不冲突）
    seq = defaultdict(lambda: {"pf": 0, "q": 0})
    total_kp = total_pf = total_q = 0
    for kp in packs:
        ch = kp["chapter"]
        state = seq[ch]
        kid, npf, nq = build_pack(kp, state)
        total_kp += 1
        total_pf += npf
        total_q += nq
        print(f"  生成 {kid}  疑难点{npf} 题{nq}")
    print(f"{term}: 共 {total_kp} 知识点 / {total_pf} 疑难点 / {total_q} 题")


if __name__ == "__main__":
    main()

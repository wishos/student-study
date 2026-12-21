#!/usr/bin/env python3
"""生成物理学科 g8s1/g8s2 的 catalog.json（沪科版五四制 2024 新教材）。

目录来源：docs/research/textbook-catalog-2024-physics-g8.md（多来源交叉核实）。
上海五四制体系里物理从八年级开始，六年级为科学课，故不建 g6 物理。
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "content" / "physics" / "sh-jh-2024-54"
SOURCE_DOC = "docs/research/textbook-catalog-2024-physics-g8.md"

COHORTS = {
    "2028届起": "全新教材（本目录适用；物理自八年级起独立分科）",
}

# (年级, 学期, [(章code, 章标题, [(节号, 节标题, [知识点标题...])])])
SEMESTERS = [
    (8, 1, [
        ("c1", "1 测量", [
            ("1.1", "长度的测量", ["长度的测量"]),
            ("1.2", "时间的测量", ["时间的测量"]),
            ("1.3", "质量的测量", ["质量的测量"]),
            ("实践", "体质的测量与评价", ["体质的测量与评价"]),
        ]),
        ("c2", "2 机械运动", [
            ("2.1", "运动与静止", ["运动与静止"]),
            ("2.2", "运动的快慢", ["运动的快慢"]),
            ("2.3", "速度的测量", ["速度的测量"]),
        ]),
        ("c3", "3 声现象", [
            ("3.1", "声音的产生和传播", ["声音的产生和传播"]),
            ("3.2", "声音的特性", ["声音的特性"]),
            ("3.3", "声波的应用和控制", ["声波的应用和控制"]),
            ("实践", "简单乐器的制作", ["简单乐器的制作"]),
        ]),
        ("c4", "4 光现象", [
            ("4.1", "光的反射", ["光的反射"]),
            ("4.2", "平面镜成像", ["平面镜成像"]),
            ("4.3", "光的折射", ["光的折射"]),
            ("4.4", "凸透镜成像", ["凸透镜成像"]),
            ("4.5", "透镜的应用", ["透镜的应用"]),
        ]),
        ("c5", "5 运动和力", [
            ("5.1", "力", ["力"]),
            ("5.2", "弹力 重力", ["弹力与重力"]),
            ("5.3", "二力合成 二力平衡", ["二力合成与二力平衡"]),
            ("5.4", "摩擦力", ["摩擦力"]),
            ("5.5", "牛顿第一定律", ["牛顿第一定律"]),
        ]),
    ]),
    (8, 2, [
        ("c1", "6 密度与压强", [
            ("6.1", "物质的密度", ["物质的密度"]),
            ("6.2", "固体、液体密度的测量", ["固体和液体密度的测量"]),
            ("6.3", "压力与压强", ["压力与压强"]),
            ("6.4", "液体压强", ["液体压强"]),
            ("6.5", "大气压强", ["大气压强"]),
            ("6.6", "流体压强与流速的关系", ["流体压强与流速的关系"]),
        ]),
        ("c2", "7 浮力", [
            ("7.1", "浮力", ["浮力"]),
            ("7.2", "阿基米德原理", ["阿基米德原理"]),
            ("7.3", "浮沉的条件及应用", ["浮沉的条件及应用"]),
            ("实践", "我国造船技术的发展", ["我国造船技术的发展"]),
        ]),
        ("c3", "8 简单机械 功和能", [
            ("8.1", "杠杆", ["杠杆"]),
            ("8.2", "滑轮", ["滑轮"]),
            ("8.3", "功与功率", ["功与功率"]),
            ("8.4", "机械能及其转化", ["机械能及其转化"]),
            ("8.5", "机械效率", ["机械效率"]),
            ("实践", "斜拉桥的原理与模型制作", ["斜拉桥的原理与模型制作"]),
        ]),
        ("c4", "9 物态变化", [
            ("9.1", "温度", ["温度"]),
            ("9.2", "汽化和液化", ["汽化和液化"]),
            ("9.3", "熔化和凝固", ["熔化和凝固"]),
            ("9.4", "升华和凝华", ["升华和凝华"]),
        ]),
    ]),
]

# 知识点标题 → slug
SLUG_MAP = {
    "长度的测量": "length-measurement",
    "时间的测量": "time-measurement",
    "质量的测量": "mass-measurement",
    "体质的测量与评价": "fitness-measurement",
    "运动与静止": "motion-and-rest",
    "运动的快慢": "motion-speed",
    "速度的测量": "speed-measurement",
    "声音的产生和传播": "sound-production-propagation",
    "声音的特性": "sound-properties",
    "声波的应用和控制": "wave-application-control",
    "简单乐器的制作": "simple-instrument-making",
    "光的反射": "light-reflection",
    "平面镜成像": "plane-mirror-imaging",
    "光的折射": "light-refraction",
    "凸透镜成像": "convex-lens-imaging",
    "透镜的应用": "lens-applications",
    "力": "force-intro",
    "弹力与重力": "elastic-gravity",
    "二力合成与二力平衡": "two-force-balance",
    "摩擦力": "friction",
    "牛顿第一定律": "newton-first-law",
    "物质的密度": "density-intro",
    "固体和液体密度的测量": "density-measurement",
    "压力与压强": "pressure-intro",
    "液体压强": "liquid-pressure",
    "大气压强": "atmospheric-pressure",
    "流体压强与流速的关系": "fluid-pressure-speed",
    "浮力": "buoyancy-intro",
    "阿基米德原理": "archimedes-principle",
    "浮沉的条件及应用": "floating-sinking",
    "我国造船技术的发展": "shipbuilding-tech",
    "杠杆": "lever",
    "滑轮": "pulley",
    "功与功率": "work-power",
    "机械能及其转化": "mechanical-energy",
    "机械效率": "mechanical-efficiency",
    "斜拉桥的原理与模型制作": "cable-stayed-bridge",
    "温度": "temperature",
    "汽化和液化": "vaporization-liquefaction",
    "熔化和凝固": "melting-solidification",
    "升华和凝华": "sublimation-deposition",
}


def main():
    for grade, semester, chapters in SEMESTERS:
        catalog = {
            "subject": "physics",
            "edition": "sh-jh-2024-54",
            "grade": grade,
            "semester": semester,
            "research_date": "2026-12-19",
            "source_doc": SOURCE_DOC,
            "cohorts": COHORTS,
            "chapters": [],
            "version_diff": [
                {
                    "old": "旧教材第一章走进物理世界 / 第二章声音与环境 / 第三章光和眼睛 / 第四章物质的形态及其变化 / 第五章质量与密度",
                    "new": "新教材第1章测量 / 第2章机械运动 / 第3章声现象 / 第4章光现象 / 第5章运动和力（八上）；第6-9章（八下）",
                }
            ],
            "pending_verification": [
                "节名精确用字以纸质教材为准",
                "物理自八年级起独立分科，六年级为科学课，本学科不建 g6",
            ],
        }
        for code, title, sections in chapters:
            sec_objs = []
            kp_seq = 0  # 章内全局累加序号，与实际内容包编号一致
            for no, sec_title, kp_titles in sections:
                suffix = "a" if semester == 1 else "b"
                kp_ids = []
                for _ in kp_titles:
                    kp_seq += 1
                    kp_ids.append(
                        f"physics-sh2024-g{grade}{suffix}-{code}-kp{str(kp_seq).zfill(2)}"
                    )
                sec_objs.append({
                    "no": no,
                    "title": sec_title,
                    "kp_ids": kp_ids,
                    "_kp_titles": kp_titles,
                })
            catalog["chapters"].append({"code": code, "title": title, "sections": sec_objs})

        clean = json.loads(json.dumps(catalog, ensure_ascii=False))
        for ch in clean["chapters"]:
            for sec in ch["sections"]:
                sec.pop("_kp_titles", None)

        out = BASE / f"g{grade}" / f"s{semester}" / "catalog.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(clean, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n_kp = sum(len(sec["kp_ids"]) for ch in clean["chapters"] for sec in ch["sections"])
        print(f"生成 {out.relative_to(BASE)}: {len(chapters)} 章 / {n_kp} 知识点")


if __name__ == "__main__":
    main()

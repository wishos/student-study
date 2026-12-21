#!/usr/bin/env python3
"""生成英语学科 g6s1..g9s2 的 catalog.json（牛津上海版五四制·现行修订版）。

目录来源：docs/research/textbook-catalog-english.md（多来源交叉核实）。
英语自六年级起为独立学科，覆盖六至九年级共八学期；章=Module，知识点=Unit。
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "content" / "english" / "sh-jh-2024-54"
SOURCE_DOC = "docs/research/textbook-catalog-english.md"

COHORTS = {
    "六年级起分科": "英语自六年级（预备年级）起为独立学科，覆盖六至九年级八学期",
}

# (年级, 学期, [(章code, 章标题, [(节号, 节标题, [知识点标题...])])])
SEMESTERS = [
    (6, 1, [
        ("c1", "Module 1 Family and friends", [
            ("Unit 1", "Family and relatives", ["Family and relatives"]),
            ("Unit 2", "I have a good friend", ["I have a good friend"]),
            ("Unit 3", "Spending a day out together", ["Spending a day out together"]),
        ]),
        ("c2", "Module 2 Places and activities", [
            ("Unit 4", "What would you like to be?", ["What would you like to be?"]),
            ("Unit 5", "Open Day", ["Open Day"]),
            ("Unit 6", "Going to school", ["Going to school"]),
            ("Unit 7", "Rules round us", ["Rules round us"]),
        ]),
        ("c3", "Module 3 Food and drink", [
            ("Unit 8", "The food we eat", ["The food we eat"]),
            ("Unit 9", "Picnics are fun", ["Picnics are fun"]),
            ("Unit 10", "Healthy eating", ["Healthy eating"]),
            ("Unit 11", "Let's make a pizza", ["Let's make a pizza"]),
        ]),
    ]),
    (6, 2, [
        ("c1", "Module 1 City life", [
            ("Unit 1", "Great cities in Asia", ["Great cities in Asia"]),
            ("Unit 2", "At the airport", ["At the airport"]),
            ("Unit 3", "Dragon Boat Festival", ["Dragon Boat Festival"]),
            ("Unit 4", "Staying healthy", ["Staying healthy"]),
        ]),
        ("c2", "Module 2 Changes", [
            ("Unit 5", "What will I be like?", ["What will I be like?"]),
            ("Unit 6", "Seasonal changes", ["Seasonal changes"]),
            ("Unit 7", "Travelling in Garden City", ["Travelling in Garden City"]),
        ]),
        ("c3", "Module 3 The natural world", [
            ("Unit 8", "Windy weather", ["Windy weather"]),
            ("Unit 9", "Sea water and rain water", ["Sea water and rain water"]),
            ("Unit 10", "Forests and land", ["Forests and land"]),
            ("Unit 11", "Controlling fire", ["Controlling fire"]),
        ]),
    ]),
    (7, 1, [
        ("c1", "Module 1 Relationships", [
            ("Unit 1", "Relatives in Beijing", ["Relatives in Beijing"]),
            ("Unit 2", "Our animal friends", ["Our animal friends"]),
            ("Unit 3", "Friends from other countries", ["Friends from other countries"]),
        ]),
        ("c2", "Module 2 My neighbourhood", [
            ("Unit 4", "Jobs people do", ["Jobs people do"]),
            ("Unit 5", "Choosing a new flat", ["Choosing a new flat"]),
            ("Unit 6", "Different places", ["Different places"]),
            ("Unit 7", "Signs around us", ["Signs around us"]),
        ]),
        ("c3", "Module 3 Diet and health", [
            ("Unit 8", "Growing healthy, growing strong", ["Growing healthy, growing strong"]),
            ("Unit 9", "International Food Festival", ["International Food Festival"]),
            ("Unit 10", "A birthday party", ["A birthday party"]),
            ("Unit 11", "My food project", ["My food project"]),
        ]),
    ]),
    (7, 2, [
        ("c1", "Module 1 Garden City and its neighbours", [
            ("Unit 1", "Writing a travel guide", ["Writing a travel guide"]),
            ("Unit 2", "Going to see a film", ["Going to see a film"]),
            ("Unit 3", "A visit to Garden City", ["A visit to Garden City"]),
            ("Unit 4", "Let's go shopping", ["Let's go shopping"]),
        ]),
        ("c2", "Module 2 Better future", [
            ("Unit 5", "What can we learn from others?", ["What can we learn from others?"]),
            ("Unit 6", "Hard work for a better life", ["Hard work for a better life"]),
            ("Unit 7", "In the future", ["In the future"]),
            ("Unit 8", "A more enjoyable school life", ["A more enjoyable school life"]),
        ]),
        ("c3", "Module 3 The natural elements", [
            ("Unit 9", "The wind is blowing", ["The wind is blowing"]),
            ("Unit 10", "Water Festival", ["Water Festival"]),
            ("Unit 11", "Electricity", ["Electricity"]),
        ]),
    ]),
    (8, 1, [
        ("c1", "Module 1 My life", [
            ("Unit 1", "Penfriends", ["Penfriends"]),
            ("Unit 2", "Work and play", ["Work and play"]),
            ("Unit 3", "Trouble!", ["Trouble!"]),
        ]),
        ("c2", "Module 2 Amazing things", [
            ("Unit 4", "Numbers", ["Numbers"]),
            ("Unit 5", "Encyclopaedias", ["Encyclopaedias"]),
        ]),
        ("c3", "Module 3 Science fiction", [
            ("Unit 6", "Nobody wins (I)", ["Nobody wins (I)"]),
            ("Unit 7", "Nobody wins (II)", ["Nobody wins (II)"]),
        ]),
    ]),
    (8, 2, [
        ("c1", "Module 1 Nature and environment", [
            ("Unit 1", "Trees", ["Trees"]),
            ("Unit 2", "Water", ["Water"]),
            ("Unit 3", "Electricity", ["Electricity"]),
        ]),
        ("c2", "Module 2 Mass media", [
            ("Unit 4", "Newspapers", ["Newspapers"]),
            ("Unit 5", "Magazine articles", ["Magazine articles"]),
        ]),
        ("c3", "Module 3 Leisure time", [
            ("Unit 6", "Travel", ["Travel"]),
            ("Unit 7", "Poems", ["Poems"]),
        ]),
    ]),
    (9, 1, [
        ("c1", "Module 1 Myths, traditions and opinions", [
            ("Unit 1", "Ancient Greece", ["Ancient Greece"]),
            ("Unit 2", "Traditional skills", ["Traditional skills"]),
            ("Unit 3", "Pets", ["Pets"]),
        ]),
        ("c2", "Module 2 Computers vs humans", [
            ("Unit 4", "Computers", ["Computers"]),
            ("Unit 5", "The human brain", ["The human brain"]),
        ]),
        ("c3", "Module 3 Fighting crime", [
            ("Unit 6", "Detectives", ["Detectives"]),
            ("Unit 7", "Escaping from kidnappers", ["Escaping from kidnappers"]),
        ]),
    ]),
    (9, 2, [
        ("c1", "Module 1 Environment and life", [
            ("Unit 1", "Saving the Earth", ["Saving the Earth"]),
            ("Unit 2", "Life in the future", ["Life in the future"]),
        ]),
        ("c2", "Module 2 Recreation and entertainment", [
            ("Unit 3", "Going places", ["Going places"]),
            ("Unit 4", "All about films and TV", ["All about films and TV"]),
            ("Unit 5", "A story by Mark Twain", ["A story by Mark Twain"]),
        ]),
    ]),
]


def main():
    for grade, semester, chapters in SEMESTERS:
        catalog = {
            "subject": "english",
            "edition": "sh-jh-2024-54",
            "grade": grade,
            "semester": semester,
            "research_date": "2026-12-21",
            "source_doc": SOURCE_DOC,
            "cohorts": COHORTS,
            "chapters": [],
            "version_diff": [
                {
                    "old": "7B 旧版按 Food and drinks / Garden City / Change / Natural elements 编排",
                    "new": "现行修订版按 Garden City and its neighbours / Better future / Natural elements 编排；2024 新版六上起改为板块式 Unit 结构",
                }
            ],
            "pending_verification": [
                "单元内板块标题以纸质教材为准",
                "2024 新版逐年铺开，本目录采用现行修订版 Module→Unit 结构保持八学期口径一致",
            ],
        }
        for code, title, sections in chapters:
            sec_objs = []
            kp_seq = 0
            for no, sec_title, kp_titles in sections:
                kp_ids = []
                for _ in kp_titles:
                    kp_seq += 1
                    kp_ids.append(f"english-sh2024-g{grade}{'a' if semester == 1 else 'b'}-{code}-kp{str(kp_seq).zfill(2)}")
                sec_objs.append({"no": no, "title": sec_title, "kp_ids": kp_ids})
            catalog["chapters"].append({"code": code, "title": title, "sections": sec_objs})

        out = BASE / f"g{grade}" / f"s{semester}" / "catalog.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n_kp = sum(len(sec["kp_ids"]) for ch in catalog["chapters"] for sec in ch["sections"])
        print(f"生成 {out.relative_to(BASE)}: {len(chapters)} Module / {n_kp} Unit")


if __name__ == "__main__":
    main()

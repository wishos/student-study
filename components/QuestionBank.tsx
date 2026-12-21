"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import { kpHref, subjectLabel } from "@/lib/href";
import ScaffoldQuestion from "./ScaffoldQuestion";
import type { KnowledgePoint, Question } from "@/lib/types";

type Bundle = { subject: string; questions: Question[]; kps: KnowledgePoint[] };

/** 题型库：跨学科只读筛选展示，不记录作答。 */
export default function QuestionBank({ bundles }: { bundles: Bundle[] }) {
  const [subject, setSubject] = useState("全部");
  const [type, setType] = useState("全部");
  const [diff, setDiff] = useState("全部");
  const [kpId, setKpId] = useState("全部");

  const activeBundles =
    subject === "全部" ? bundles : bundles.filter((b) => b.subject === subject);
  const questions = useMemo(
    () => activeBundles.flatMap((b) => b.questions),
    [bundles, subject]
  );
  const kps = useMemo(
    () => activeBundles.flatMap((b) => b.kps),
    [bundles, subject]
  );

  const types = useMemo(
    () => ["全部", ...Array.from(new Set(questions.map((q) => q.type)))],
    [questions]
  );

  const filtered = questions.filter(
    (q) =>
      (type === "全部" || q.type === type) &&
      (diff === "全部" || String(q.difficulty) === diff) &&
      (kpId === "全部" || q.kp_ids.includes(kpId))
  );

  const kpMap = new Map(kps.map((k) => [k.id, k]));

  return (
    <>
      <div className="page-head">
        <h1>题型库</h1>
        <p className="sub">按学科与卷面题型筛选浏览全学科题目</p>
      </div>

      <div className="card">
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", alignItems: "center" }}>
          <span className="small muted">学科</span>
          {["全部", ...bundles.map((b) => b.subject)].map((s) => (
            <button
              key={s}
              className={`btn ${subject === s ? "active" : ""}`}
              onClick={() => { setSubject(s); setKpId("全部"); }}
              style={{ padding: "5px 12px", fontSize: 13 }}
            >
              {s === "全部" ? "全部" : subjectLabel(s)}
            </button>
          ))}
          <span className="small muted" style={{ marginLeft: 8 }}>题型</span>
          {types.map((t) => (
            <button key={t} className={`btn ${type === t ? "active" : ""}`} onClick={() => setType(t)} style={{ padding: "5px 12px", fontSize: 13 }}>
              {t}
            </button>
          ))}
          <span className="small muted" style={{ marginLeft: 8 }}>难度</span>
          {["全部", "2", "3", "4"].map((d) => (
            <button key={d} className={`btn ${diff === d ? "active" : ""}`} onClick={() => setDiff(d)} style={{ padding: "5px 12px", fontSize: 13 }}>
              {d}
            </button>
          ))}
          <span className="small muted" style={{ marginLeft: 8 }}>知识点</span>
          <select
            value={kpId}
            onChange={(e) => setKpId(e.target.value)}
            style={{ padding: "6px 10px", borderRadius: 8, border: "1px solid var(--border)", background: "var(--bg-card)", color: "var(--text)", fontSize: 13 }}
          >
            <option value="全部">全部</option>
            {kps.filter((k) => k.status !== "stub").map((k) => (
              <option key={k.id} value={k.id}>{k.title}</option>
            ))}
          </select>
          <span className="small faint" style={{ marginLeft: "auto" }}>{filtered.length} 道</span>
        </div>
      </div>

      <div className="mt16">
        {filtered.length === 0 ? (
          <div className="empty">没有符合条件的题目。</div>
        ) : (
          filtered.map((q) => (
            <div key={q.id}>
              <div className="small faint mt8" style={{ marginBottom: 4 }}>
                知识点：
                {q.kp_ids.map((id, i) => {
                  const kp = kpMap.get(id);
                  return (
                    <span key={id}>
                      {i > 0 ? "、" : ""}
                      {kp ? <Link href={kpHref(kp)}>{kp.title}</Link> : id}
                    </span>
                  );
                })}
              </div>
              <ScaffoldQuestion question={q} />
            </div>
          ))
        )}
      </div>
    </>
  );
}

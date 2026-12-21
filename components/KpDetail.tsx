"use client";

import Link from "next/link";
import Markdown from "./Markdown";
import ScaffoldQuestion from "./ScaffoldQuestion";
import type { ContentPackage, KnowledgePoint, Question } from "@/lib/types";

const TYPE_ORDER = ["选择", "填空", "解答", "综合与实践"];

function groupByType(questions: Question[]) {
  const groups = new Map<string, Question[]>();
  for (const q of questions) {
    const list = groups.get(q.type) ?? [];
    list.push(q);
    groups.set(q.type, list);
  }
  return Array.from(groups.entries()).sort((a, b) => {
    const ai = TYPE_ORDER.indexOf(a[0]);
    const bi = TYPE_ORDER.indexOf(b[0]);
    return (ai < 0 ? 99 : ai) - (bi < 0 ? 99 : bi);
  });
}

/** 知识点详情：内容 + 疑难点 + 中考题型 + 脚手架素材，全部静态只读。 */
export default function KpDetail({
  pkg,
  allKps,
}: {
  pkg: ContentPackage;
  allKps: KnowledgePoint[];
}) {
  const { kp, concept, pitfalls, questions, scaffold, complete } = pkg;
  const kpMap = new Map(allKps.map((k) => [k.id, k]));
  const typeGroups = groupByType(questions);

  const preTitles = kp.prerequisites
    .map((id) => kpMap.get(id))
    .filter(Boolean)
    .map((k) => k!.title);

  const mapHref = `/${kp.subject || "math"}/g${kp.grade}/s${kp.semester}`;

  if (!complete) {
    return (
      <>
        <div className="page-head">
          <h1>{kp.title}</h1>
        </div>
        <div className="card">
          <p className="small muted">该知识点目前只有目录占位，完整内容待补齐。</p>
          <Link href={mapHref} className="btn mt8">← 返回知识地图</Link>
        </div>
      </>
    );
  }

  return (
    <>
      <div className="page-head">
        <div style={{ display: "flex", gap: 8, alignItems: "center", flexWrap: "wrap" }}>
          <Link href={mapHref} className="small" style={{ color: "var(--text-sub)" }}>知识地图 /</Link>
          <span className="badge">{kp.chapter}</span>
        </div>
        <h1 style={{ marginTop: 8 }}>{kp.title}</h1>
        <p className="sub">
          难度 {kp.difficulty}/5 · {kp.cognitive_level} ·
          前置：{preTitles.length ? preTitles.join("、") : "无（起点）"}
        </p>
        <div className="tag-row mt8">
          {kp.tags.map((t) => <span className="badge" key={t}>#{t}</span>)}
        </div>
      </div>

      <div className="card mt16">
        <h2 style={{ fontSize: 18 }}>一、课程内容</h2>
        <Markdown content={concept} />
      </div>

      <div className="card mt16">
        <h2 style={{ fontSize: 18 }}>二、疑难点（{pitfalls.length} 条）</h2>
        <p className="small muted">列出典型错法、错因与纠正方法。</p>
        {pitfalls.map((p) => (
          <div className="pitfall" key={p.id}>
            <h4>{p.wrong_pattern}</h4>
            <div className="pf-row"><span className="pf-label">错因</span>{p.root_cause}</div>
            <div className="pf-row"><span className="pf-label">纠正</span>{p.fix_strategy}</div>
          </div>
        ))}
      </div>

      <div className="card mt16">
        <h2 style={{ fontSize: 18 }}>三、中考题型（{questions.length} 道）</h2>
        <p className="small muted">按上海中考卷面题型分组：选择题 / 填空题 / 解答题 / 综合与实践。</p>
        {typeGroups.map(([type, list]) => (
          <div key={type} style={{ marginTop: 18 }}>
            <h3 style={{ fontSize: 16, marginBottom: 8 }}>
              {type}<span className="small faint" style={{ marginLeft: 8 }}>{list.length} 道</span>
            </h3>
            {list.map((q) => (
              <ScaffoldQuestion key={q.id} question={q} pitfalls={pitfalls} />
            ))}
          </div>
        ))}
      </div>

      <div className="card mt16">
        <h2 style={{ fontSize: 18 }}>四、脚手架素材</h2>
        <Markdown content={scaffold} />
      </div>
    </>
  );
}

"use client";

import Link from "next/link";
import { kpHref } from "@/lib/href";
import type { KnowledgePoint, SemesterCatalog } from "@/lib/types";

/** 学期知识地图：整册目录 + 知识点清单，不读取掌握度。 */
export default function GraphMap({
  kps,
  catalog,
  allKps,
}: {
  kps: KnowledgePoint[];
  catalog: SemesterCatalog | null;
  allKps?: KnowledgePoint[];
}) {
  const kpMap = new Map(kps.map((k) => [k.id, k]));
  const titleMap = new Map((allKps ?? kps).map((k) => [k.id, k.title]));

  // 知识点清单按教材章节分组：章节顺序取目录，章节内按小节编排顺序，带小节编号
  const chapterGroups = (() => {
    const result: {
      key: string;
      title: string;
      kps: { kp: KnowledgePoint; no: string }[];
    }[] = [];
    const covered = new Set<string>();
    if (catalog) {
      for (const ch of catalog.chapters) {
        const chapterKps: { kp: KnowledgePoint; no: string }[] = [];
        for (const sec of ch.sections) {
          for (const id of sec.kp_ids) {
            const kp = kpMap.get(id);
            if (kp && !covered.has(id)) {
              chapterKps.push({ kp, no: sec.no || "" });
              covered.add(id);
            }
          }
        }
        if (chapterKps.length) result.push({ key: ch.code, title: ch.title, kps: chapterKps });
      }
    }
    // 目录未覆盖的知识点兜底，保证不丢
    const rest = kps.filter((k) => !covered.has(k.id));
    if (rest.length) {
      result.push({ key: "other", title: "其他", kps: rest.map((kp) => ({ kp, no: "" })) });
    }
    return result;
  })();

  const sectionState = (ids: string[]) => {
    if (!ids.length) return { label: "待建", cls: "badge stub" };
    const states = ids.map((id) => kpMap.get(id)?.status ?? "missing");
    if (states.some((s) => s === "complete")) return { label: "已覆盖", cls: "badge zone-comfort" };
    if (states.some((s) => s === "stub")) return { label: "占位", cls: "badge stub" };
    return { label: "待建", cls: "badge stub" };
  };

  return (
    <>
      <div className="page-head">
        <h1>知识地图</h1>
      </div>

      {catalog && (
        <div className="card" id="catalog">
          <h2>整册目录 · 覆盖状态</h2>
          {catalog.chapters.map((ch) => (
            <div key={ch.code} style={{ marginTop: 14 }}>
              <div className="row" style={{ display: "flex", gap: 8, alignItems: "baseline" }}>
                <strong>{ch.title}</strong>
              </div>
              <div style={{ display: "flex", flexWrap: "wrap", gap: 6, marginTop: 8 }}>
                {ch.sections.map((sec) => {
                  const st = sectionState(sec.kp_ids);
                  return (
                    <span key={sec.no || sec.title} className={st.cls} title={sec.title}>
                      {sec.no ? `${sec.no} ` : ""}{sec.title.length > 14 ? sec.title.slice(0, 14) + "…" : sec.title} · {st.label}
                    </span>
                  );
                })}
              </div>
            </div>
          ))}
        </div>
      )}

      <div className="card mt16">
        <h2 style={{ fontSize: 17 }}>知识点清单</h2>
        {chapterGroups.map((group) => (
          <div key={group.key} style={{ marginTop: 16 }}>
            <h3 style={{ fontSize: 15, margin: "0 0 10px", color: "var(--brand)" }}>
              {group.title}
            </h3>
            <div className="grid-2 grid mt8">
              {group.kps.map(({ kp: k, no }) => {
                const isStub = k.status === "stub";
                return (
                  <Link key={k.id} className="kp-card" href={isStub ? "#catalog" : kpHref(k)}>
                    <h3>{no ? `${no}  ${k.title}` : k.title}</h3>
                    <div className="row">
                      <span className={`badge ${isStub ? "stub" : "zone-comfort"}`}>
                        {isStub ? "占位" : "已覆盖"}
                      </span>
                      <span className="badge diff">难度 {k.difficulty}</span>
                    </div>
                    <div className="small faint mt8">
                      前置：{k.prerequisites.length
                        ? (k.prerequisites.map((id) => titleMap.get(id)).filter(Boolean).join("、") || "无（起点）")
                        : "无（起点）"}
                    </div>
                  </Link>
                );
              })}
            </div>
          </div>
        ))}
      </div>
    </>
  );
}

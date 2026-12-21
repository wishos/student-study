import { notFound } from "next/navigation";
import {
  loadAllKnowledgePoints,
  loadCatalog,
} from "@/lib/content";
import { semestersOf } from "@/lib/href";
import GraphMap from "@/components/GraphMap";
import SemesterTabs from "@/components/SemesterTabs";

const SUBJECT = "chemistry";

/** 化学学期知识地图：动态 grade/semester */
export default async function ChemistrySemesterMapPage({
  params,
}: {
  params: Promise<{ grade: string; semester: string }>;
}) {
  const { grade: g, semester: s } = await params;
  if (!/^g\d+$/.test(g) || !/^s[12]$/.test(s)) notFound();
  const grade = parseInt(g.slice(1), 10);
  const semester = parseInt(s.slice(1), 10);

  const allKps = loadAllKnowledgePoints(undefined, undefined, SUBJECT);
  const kps = loadAllKnowledgePoints(grade, semester, SUBJECT);
  if (!kps.length) notFound();
  const catalog = loadCatalog(grade, semester, SUBJECT);

  const semesters = semestersOf(SUBJECT);
  return (
    <>
      <SemesterTabs
        semesters={semesters}
        current={{ grade, semester }}
        subject={SUBJECT}
        counts={Object.fromEntries(
          semesters.map((x) => [
            `${x.grade}-${x.semester}`,
            allKps.filter((k) => k.grade === x.grade && k.semester === x.semester).length,
          ])
        )}
      />
      <GraphMap kps={kps} catalog={catalog} allKps={allKps} />
    </>
  );
}

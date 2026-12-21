import { listSubjects, loadAllKnowledgePoints, loadAllQuestions } from "@/lib/content";
import QuestionBank from "@/components/QuestionBank";

// 题型库运行时读取全部题目，避免构建期扫描导致云端构建超时。
export const dynamic = "force-dynamic";

export default function QuestionBankPage() {
  const subjects = listSubjects();
  const bundles = subjects.map((subject) => ({
    subject,
    questions: loadAllQuestions(subject),
    kps: loadAllKnowledgePoints(undefined, undefined, subject),
  }));
  return <QuestionBank bundles={bundles} />;
}

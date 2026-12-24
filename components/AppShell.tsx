"use client";

import { usePathname } from "next/navigation";
import type { ReactNode } from "react";

/** 详情页启用更宽的两栏容器，其余页面保持原单列宽度 */
const DETAIL_RE = /^\/(math|physics|chemistry|english)\/g\d+\/s[12]\/c\d+\/[^/]+$/;

export default function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  return (
    <div className={`app-shell${DETAIL_RE.test(pathname) ? " with-sidebar" : ""}`}>
      {children}
    </div>
  );
}

import type { Metadata } from "next";
import "./globals.css";
import SiteNav from "@/components/SiteNav";
import AppShell from "@/components/AppShell";

export const metadata: Metadata = {
  title: "上海版中学学习站",
  description: "上海五四制 2024 全学科学习平台：数学（沪教版六至九年级）、物理（沪科版八年级）的学习内容、知识图谱与中考题型",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="zh-CN">
      <head>
        <script async src="https://cdn.jsdelivr.net/npm/@tencent-ai/workbuddy-analytics@latest/lib/analytics.global.js" />
      </head>
      <body>
        <SiteNav />
        <AppShell>{children}</AppShell>
      </body>
    </html>
  );
}

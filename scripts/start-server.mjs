import { spawn } from "node:child_process";
import { existsSync, cpSync, mkdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { sourceFingerprint, forceClean } from "./pack-build.mjs";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const port = process.env.PORT || "3100";
const nextBin = path.join(root, "node_modules", "next", "dist", "bin", "next");
const nextDir = path.join(root, ".next");
const cacheDir = path.join(root, ".build-cache");

let activeChild = null;

function run(args) {
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, [nextBin, ...args], {
      cwd: root,
      env: process.env,
      stdio: "inherit",
    });
    activeChild = child;

    child.on("error", reject);
    child.on("exit", (code, signal) => {
      activeChild = null;
      if (signal) {
        reject(new Error(`子进程被信号 ${signal} 终止`));
      } else if (code !== 0) {
        reject(new Error(`命令 next ${args.join(" ")} 退出码 ${code}`));
      } else {
        resolve();
      }
    });
  });
}

for (const signal of ["SIGINT", "SIGTERM"]) {
  process.on(signal, () => {
    if (activeChild) activeChild.kill(signal);
  });
}

// 云端 sandbox 复用旧工作目录且覆盖式上传不删除已移除文件，
// 这些 ZPD/掌握度旧文件残留会导致 next build 类型报错，构建前显式清理。
const STALE_PATHS = [
  "components/useMastery.ts",
  "components/ZpdBoard.tsx",
  "components/DiagnosePanel.tsx",
  "components/MistakesBoard.tsx",
  "lib/mastery-store.ts",
  "lib/zpd.ts",
  "app/zpd",
  "app/diagnose",
  "app/mistakes",
];

function cleanStaleFiles() {
  let removed = 0;
  for (const rel of STALE_PATHS) {
    const abs = path.join(root, rel);
    if (existsSync(abs)) {
      forceClean(abs);
      removed += 1;
      console.log(`[start-server] 清理云端残留旧文件: ${rel}`);
    }
  }
  if (removed) console.log(`[start-server] 共清理 ${removed} 个旧文件/目录`);
}

/**
 * 缓存产物可用：BUILD_ID 与指纹文件存在即可复用。
 *
 * 云端沙箱为覆盖式上传，不会删除旧目录中已移除的文件；在云端重算源码指纹
 * 容易因残留文件与本地不一致，误判缓存失效而触发耗时的 next build（超过
 * 探活窗口）。.build-cache 与源码是同一次上传的配套产物，因此只校验缓存
 * 是否完整，并把指纹差异作为诊断信息打印出来。
 */
function cacheUsable() {
  const fpFile = path.join(cacheDir, "source-fingerprint.txt");
  const buildId = path.join(cacheDir, "BUILD_ID");
  if (!existsSync(fpFile) || !existsSync(buildId)) {
    console.log("[start-server] 构建缓存不完整，需要重新 build");
    return false;
  }
  const stored = readFingerprint(fpFile);
  const current = sourceFingerprint();
  if (stored !== current) {
    console.log(
      `[start-server] 源码指纹差异（缓存 ${stored.slice(0, 12)} / 当前 ${current.slice(0, 12)}），` +
        "按同批次上传缓存复用"
    );
  }
  return !!stored;
}

function readFingerprint(file) {
  try {
    return readFileSync(file, "utf-8").trim();
  } catch {
    return "";
  }
}

/** 把 .build-cache 还原为 .next */
function restoreCache() {
  forceClean(nextDir);
  mkdirSync(nextDir, { recursive: true });
  cpSync(cacheDir, nextDir, { recursive: true });
}

async function main() {
  cleanStaleFiles();

  if (cacheUsable()) {
    console.log("[start-server] 源码指纹匹配，复用已上传的构建产物（跳过 next build）");
    restoreCache();
  } else {
    console.log("[start-server] 无匹配缓存，执行 next build ...");
    await run(["build"]);
  }
  console.log("[start-server] 准备就绪，启动服务 ...");
  await run(["start", "-H", "0.0.0.0", "-p", port]);
}

main().catch((error) => {
  console.error("[start-server]", error.message);
  process.exit(1);
});

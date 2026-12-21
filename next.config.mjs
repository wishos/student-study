/** @type {import('next').NextConfig} */
const nextConfig = {
  // 内容包是构建时静态读取的 JSON/MD，运行时不依赖外部服务。
  // 后续阶段 B 接推荐服务时再在此处加 rewrites。
  reactStrictMode: true,
};

export default nextConfig;

# 安全清理改造确认清单

## 已落地且不改变功能

- 后台默认密码检查日志不再输出 `DEFAULT_ADMIN_PASSWORD` 的值。
- 首次创建 admin 用户时不再在日志里输出 `admin123` 明文。
- `/send-message` API 密钥校验失败时不再把提交的密钥写入日志。
- 新增 `.env.example`，记录后续安全部署应使用的环境变量。
- 初始 admin 密码改为强制读取 `ADMIN_PASSWORD`，拒绝 `admin123` 等弱值。
- `/send-message` 的硬编码默认密钥已移除，系统设置为空时使用 `QQ_REPLY_SECRET_KEY` 或 `API_SECRET_KEY`。
- 版本检查默认关闭，仅在 `ALLOW_REMOTE_VERSION_CHECK=true` 时访问远程版本接口。
- Docker Compose 移除了 `admin123` 和 `default-secret-key` 弱默认值。
- `/send-message` 的 `zhinina_test_key` 测试绕过已删除。
- 邮箱验证码第三方 API 兜底已删除，只使用用户自己的 SMTP。
- 备份下载接口不再接受 URL `?token=`，只接受 Authorization Header。
- 商品详情第三方 API 配置已移除，改为使用本地浏览器提取商品详情。

## 暂不改动，需逐项确认

| 项目 | 当前行为 | 安全替代 | 影响点 |
|---|---|---|---|
| 混淆 `exec()` 模块 | 仍保留动态执行模块 | 改为只使用可读源码实现 | 自动确认/免拼相关能力需验证替代完整性 |

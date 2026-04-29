from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def read_text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


class ConfirmedSecurityReplacementTests(unittest.TestCase):
    def test_admin_password_is_not_hardcoded_in_runtime_code(self):
        combined = read_text("db_manager.py") + "\n" + read_text("reply_server.py")

        self.assertNotIn('DEFAULT_ADMIN_PASSWORD = "admin123"', combined)
        self.assertNotIn('hashlib.sha256("admin123".encode()).hexdigest()', combined)

    def test_send_message_default_secret_is_not_hardcoded(self):
        reply_server = read_text("reply_server.py")
        db_manager = read_text("db_manager.py")

        self.assertNotIn('API_SECRET_KEY = "xianyu_api_secret_2024"', reply_server)
        self.assertNotIn("异常情况下使用默认秘钥验证", reply_server)
        self.assertNotIn("'xianyu_qq_reply_2024'", db_manager)

    def test_version_check_is_guarded_by_explicit_env_switch(self):
        reply_server = read_text("reply_server.py")

        self.assertIn("allow_remote_version_check", reply_server)
        self.assertIn("远程版本检查默认关闭", reply_server)

    def test_docker_compose_has_no_weak_secret_defaults(self):
        combined = read_text("docker-compose.yml") + "\n" + read_text("docker-compose-cn.yml")

        self.assertNotIn("ADMIN_PASSWORD:-admin123", combined)
        self.assertNotIn("JWT_SECRET_KEY:-default-secret-key", combined)
        self.assertIn("ADMIN_PASSWORD:?", combined)

    def test_test_api_key_bypass_is_removed(self):
        reply_server = read_text("reply_server.py")

        self.assertNotIn("zhinina_test_key", reply_server)
        self.assertNotIn("使用测试秘钥，直接返回成功", reply_server)

    def test_third_party_email_fallback_is_removed(self):
        db_manager = read_text("db_manager.py")

        self.assertNotIn("https://dy.zhinianboke.com/api/emailSend", db_manager)
        self.assertNotIn("_send_email_via_api", db_manager)
        self.assertNotIn("SMTP配置不完整，使用API方式发送验证码邮件", db_manager)
        self.assertNotIn("SMTP发送失败，尝试使用API方式发送", db_manager)

    def test_backup_downloads_do_not_accept_url_tokens(self):
        reply_server = read_text("reply_server.py")

        self.assertNotIn("token: str = None", reply_server)
        self.assertNotIn("URL 参数 (?token=xxx)", reply_server)
        self.assertNotIn("elif token:", reply_server)

    def test_item_detail_uses_browser_source_without_third_party_api(self):
        global_config = read_text("global_config.yml")
        xianyu_auto = read_text("XianyuAutoAsync.py")

        self.assertNotIn("selfapi.zhinianboke.com", global_config)
        self.assertNotIn("getItemDetail", global_config)
        self.assertIn("source: browser", global_config)
        self.assertIn("_extract_item_detail_from_page", xianyu_auto)


if __name__ == "__main__":
    unittest.main()

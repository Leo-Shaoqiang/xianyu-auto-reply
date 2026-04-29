from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def read_text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


class SecurityLoggingTests(unittest.TestCase):
    def test_admin_default_password_is_not_logged(self):
        db_manager = read_text("db_manager.py")
        reply_server = read_text("reply_server.py")

        self.assertNotIn("创建默认admin用户，密码: admin123", db_manager)
        self.assertNotIn("DEFAULT_ADMIN_PASSWORD={DEFAULT_ADMIN_PASSWORD}", reply_server)

    def test_send_message_api_key_is_not_logged_on_failure(self):
        reply_server = read_text("reply_server.py")

        self.assertNotIn("API秘钥验证失败: {cleaned_api_key}", reply_server)


if __name__ == "__main__":
    unittest.main()

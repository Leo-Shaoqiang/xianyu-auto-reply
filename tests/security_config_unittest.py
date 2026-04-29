import importlib
import sys
import unittest


class SecurityConfigTests(unittest.TestCase):
    def reload_module(self, **env):
        keys = {
            "ADMIN_PASSWORD",
            "API_SECRET_KEY",
            "QQ_REPLY_SECRET_KEY",
            "ALLOW_REMOTE_VERSION_CHECK",
        }
        for key in keys:
            __import__("os").environ.pop(key, None)
        for key, value in env.items():
            __import__("os").environ[key] = value

        sys.modules.pop("security_config", None)
        import security_config

        return importlib.reload(security_config)

    def tearDown(self):
        for key in {
            "ADMIN_PASSWORD",
            "API_SECRET_KEY",
            "QQ_REPLY_SECRET_KEY",
            "ALLOW_REMOTE_VERSION_CHECK",
        }:
            __import__("os").environ.pop(key, None)

    def test_initial_admin_password_rejects_missing_or_weak_values(self):
        mod = self.reload_module()
        with self.assertRaises(mod.SecurityConfigError):
            mod.get_initial_admin_password()

        mod = self.reload_module(ADMIN_PASSWORD="admin123")
        with self.assertRaises(mod.SecurityConfigError):
            mod.get_initial_admin_password()

    def test_initial_admin_password_accepts_strong_env_value(self):
        mod = self.reload_module(ADMIN_PASSWORD="strong-admin-password-2026")

        self.assertEqual(mod.get_initial_admin_password(), "strong-admin-password-2026")

    def test_send_message_secret_prefers_qq_secret_then_api_secret(self):
        mod = self.reload_module(
            API_SECRET_KEY="api-secret-value-123456",
            QQ_REPLY_SECRET_KEY="qq-secret-value-123456",
        )
        self.assertEqual(mod.get_send_message_secret(), "qq-secret-value-123456")

        mod = self.reload_module(API_SECRET_KEY="api-secret-value-123456")
        self.assertEqual(mod.get_send_message_secret(), "api-secret-value-123456")

    def test_send_message_secret_rejects_weak_default(self):
        mod = self.reload_module(API_SECRET_KEY="xianyu_api_secret_2024")

        with self.assertRaises(mod.SecurityConfigError):
            mod.get_send_message_secret()

    def test_remote_version_check_is_disabled_by_default(self):
        mod = self.reload_module()

        self.assertFalse(mod.allow_remote_version_check())

    def test_remote_version_check_can_be_enabled_explicitly(self):
        mod = self.reload_module(ALLOW_REMOTE_VERSION_CHECK="true")

        self.assertTrue(mod.allow_remote_version_check())


if __name__ == "__main__":
    unittest.main()

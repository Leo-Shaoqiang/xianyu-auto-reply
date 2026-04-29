import os
from typing import Optional


class SecurityConfigError(RuntimeError):
    pass


WEAK_SECRET_VALUES = {
    "",
    "admin",
    "admin123",
    "password",
    "123456",
    "default-secret-key",
    "xianyu_api_secret_2024",
    "xianyu_qq_reply_2024",
    "zhinina_test_key",
}


def _env(name: str) -> Optional[str]:
    value = os.getenv(name)
    if value is None:
        return None
    value = value.strip()
    return value or None


def _bool_env(name: str, default: bool = False) -> bool:
    value = _env(name)
    if value is None:
        return default
    return value.lower() in {"1", "true", "yes", "on"}


def _validate_secret(name: str, value: str, min_length: int) -> str:
    if value.lower() in WEAK_SECRET_VALUES or len(value) < min_length:
        raise SecurityConfigError(f"环境变量 {name} 过弱，请设置至少 {min_length} 位的随机值")
    return value


def require_secret(name: str, min_length: int = 16) -> str:
    value = _env(name)
    if not value:
        raise SecurityConfigError(f"环境变量 {name} 未设置")
    return _validate_secret(name, value, min_length)


def optional_secret(name: str, min_length: int = 16) -> Optional[str]:
    value = _env(name)
    if not value:
        return None
    return _validate_secret(name, value, min_length)


def get_initial_admin_password() -> str:
    return require_secret("ADMIN_PASSWORD", min_length=12)


def get_send_message_secret() -> Optional[str]:
    qq_secret = optional_secret("QQ_REPLY_SECRET_KEY", min_length=16)
    if qq_secret:
        return qq_secret
    return optional_secret("API_SECRET_KEY", min_length=16)


def allow_remote_version_check() -> bool:
    return _bool_env("ALLOW_REMOTE_VERSION_CHECK", default=False)

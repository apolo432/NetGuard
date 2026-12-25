from dataclasses import dataclass
import yaml

class ConfigError(Exception):
    pass

@dataclass(frozen=True)
class Target:
    name: str
    host: str
    port: int
    tls: bool = False
    verify: bool = True
    timeout: float = 3.0
    warn_days: int = 14


def validate(t):
    rules = {
        "name": isinstance(t.name, str) and t.name != "",
        "host": isinstance(t.host, str) and t.host != "",
        "port": type(t.port) is int and 1 <= t.port <= 65535,
        "tls": type(t.tls) is bool,
        "verify": type(t.verify) is bool,
        "timeout": type(t.timeout) in (int, float) and t.timeout > 0,
        "warn_days": type(t.warn_days) is int and t.warn_days >= 0,
    }
    for field, ok in rules.items():
        if not ok:
            raise ConfigError(f"{t.name}: неверное поле {field}")

def load_targets(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except (OSError, UnicodeError, yaml.YAMLError) as error:
        raise ConfigError(f"не читается {path}: {error}")

    items = data.get("targets") if isinstance(data, dict) else None
    if not isinstance(items, list) or not items:
        raise ConfigError("нет списка targets")

    targets = []
    names = set()
    for item in items:
        try:
            target = Target(**item)
        except TypeError as error:
            raise ConfigError(f"{item}: {error}")
        validate(target)
        if target.name in names:
            raise ConfigError(f"{target.name}: name повторяется")
        names.add(target.name)
        targets.append(target)
    return targets

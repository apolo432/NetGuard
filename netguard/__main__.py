import sys

from netguard.checks import check_ports
from netguard.config import ConfigError, load_targets


def main():
    try:
        targets = load_targets("targets.yml")
    except ConfigError as error:
        print(f"Ошибка конфига: {error}", file=sys.stderr)
        return 2

    exit_code = 0
    for target in targets:
        if check_ports(target.host, target.port, target.timeout):
            status = "OK"
        else:
            status = "CLOSED"
            exit_code = 1
        print(target.name, target.host, target.port, status)
    return exit_code


raise SystemExit(main())

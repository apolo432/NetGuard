from netguard.checks import check_ports
from netguard.config import load_targets

def main():
    exit_code = 0
    for target in load_targets("targets.yml"):
        if not target.get("enabled", True):
            continue
        if check_ports(target["host"], target["port"]):
            status = "OK"
        else:
            status = "CLOSED"
            exit_code = 1
        print(target["name"], target["host"], target["port"], status)
    return exit_code


raise SystemExit(main())

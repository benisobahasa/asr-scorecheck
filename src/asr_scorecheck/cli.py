import argparse
import importlib
import json
import os
import sys

from . import __version__
from .check import applicable_faults, check, selftest
from .protocol import Protocol


def main(argv=None):
    parser = argparse.ArgumentParser(prog="asr-scorecheck")
    parser.add_argument("--version", action="version", version=f"asr-scorecheck {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="check your scoring function")
    run.add_argument("target", help="module:function")
    run.add_argument("--json", action="store_true")
    self_cmd = sub.add_parser("selftest", help="check the cases detect seeded faults")
    for cmd in (run, self_cmd):
        cmd.add_argument("--protocol", help="path to a protocol JSON file")
    args = parser.parse_args(argv)
    protocol = Protocol.load(args.protocol) if args.protocol else Protocol()

    if args.command == "selftest":
        detected = selftest(protocol)
        names = applicable_faults(protocol)
        for name in names:
            print(f"{'DETECTED' if detected[name] else 'MISSED  '} {name}: {', '.join(detected[name])}")
        caught = sum(bool(detected[n]) for n in names)
        print(f"{caught}/{len(names)} seeded faults detected")
        return 0 if caught == len(names) else 1

    module_name, _, func_name = args.target.partition(":")
    if not func_name:
        parser.error("target must look like module:function")
    sys.path.insert(0, os.getcwd())
    scorer = getattr(importlib.import_module(module_name), func_name)
    results = check(scorer, protocol)
    if args.json:
        print(json.dumps([r.__dict__ for r in results], indent=2))
    else:
        for r in results:
            actual = f"{r.actual:.4f}" if isinstance(r.actual, float) else r.actual
            print(f"{'PASS' if r.passed else 'FAIL'} {r.case}: expected {r.expected:.4f}, got {actual}")
        print(f"{sum(r.passed for r in results)}/{len(results)} cases passed")
    return 0 if all(r.passed for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())

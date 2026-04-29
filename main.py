import argparse
from omegaconf import OmegaConf
from injector import Injector

from config_loader import load_config, apply_cli_overrides
from di_loader import ConfigDrivenModule
from components import A


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--config", "-c", default="conf/child.yaml")
    p.add_argument("--set", "-s", action="append", default=[],
                   metavar="KEY=VALUE")
    p.add_argument("--print-config", action="store_true")
    return p.parse_args()


def main():
    args = parse_args()
    cfg = load_config(args.config)
    cfg = apply_cli_overrides(cfg, args.set)

    if args.print_config:
        print(OmegaConf.to_yaml(cfg))
        return

    inj = Injector([ConfigDrivenModule(cfg)])

    print("Resolving A (whole graph builds from here):")
    a = inj.get(A)

    print("\n--- inspecting the graph through A ---")
    print(f"a.version              : {a.version}")
    print(f"a.b.threshold          : {a.b.threshold}")
    print(f"a.b.label              : {a.b.label}")
    print(f"a.b.c.name             : {a.b.c.name}")
    print(f"a.d.tag                : {a.d.tag}")
    print(f"len(a.children)        : {len(a.children)}")
    print(f"a.f.f                  : {a.f.f}")
    for i, child in enumerate(a.children):
        print(f"a.children[{i}].version : {child.version}")
        print(f"a.children[{i}].children: {child.children}")
    if a.children:
        same_c = all(a.b.c is ch.b.c for ch in a.children)
        print(f"all share C singleton  : {same_c}")


if __name__ == "__main__":
    main()
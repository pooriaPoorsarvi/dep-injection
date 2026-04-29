from __future__ import annotations
from typing import Optional


class C:
    def __init__(self, name: str):
        self.name = name
        print(f"  [C.__init__] name={name} id={id(self)}")


class B:
    def __init__(self, c: C, threshold: int, label: str):
        self.c = c
        self.threshold = threshold
        self.label = label
        print(f"  [B.__init__] threshold={threshold} label={label} "
              f"using C id={id(c)}")


class D:
    def __init__(self, tag: str):
        self.tag = tag
        print(f"  [D.__init__] tag={tag}")


class A:
    def __init__(
        self,
        b: B,
        d: D,
        f: F,
        version: str,
        children: Optional[list[A]] = None,
    ):
        self.b = b
        self.d = d
        self.f = f
        self.version = version
        self.children = children or []
        n = len(self.children)
        print(f"  [A.__init__] version={version} ({n} children)")

class F:
    f: int
    def __init__(self, f: int):
        self.f = f
        print(f"  [F.__init__] f={f}")

def init_f(f: int) -> F:
    print(f"  [F.__init__] f={f}")
    return F(f=f)
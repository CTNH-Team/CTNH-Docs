"""Interpret a bounded subset of CTNH scene Java. Never execute project code."""
import json
import operator
import re

import tree_sitter_java
from tree_sitter import Language, Parser

parser = Parser(Language(tree_sitter_java.language()))
ops = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.floordiv,
       "%": operator.mod, "<": operator.lt, ">": operator.gt, "<=": operator.le,
       ">=": operator.ge, "==": operator.eq, "!=": operator.ne}
directions = dict(UP=(0, 1, 0), DOWN=(0, -1, 0), WEST=(-1, 0, 0),
                  EAST=(1, 0, 0), NORTH=(0, 0, -1), SOUTH=(0, 0, 1))


def text(n):
    return n.text.decode() if n else ""


def field(n, key):
    return n.child_by_field_name(key)


def nodes(n, kind):
    if n.type == kind:
        yield n
    else:
        for child in n.named_children:
            yield from nodes(child, kind)


def arguments(n):
    return [a for a in field(n, "arguments").named_children if not a.type.endswith("comment")]


def chain(n):
    while n and n.type == "method_invocation":
        yield text(field(n, "name")), arguments(n)
        n = field(n, "object")


def block_id(expression):
    m = re.search(r"(\w+)\.([A-Z][A-Z_0-9]+)\b", expression)
    if not m:
        return None
    owner, name = m.groups()
    ns = {"Blocks": "minecraft", "AllBlocks": "create", "AEBlocks": "ae2"}.get(owner)
    if not ns and owner.startswith("GT"):
        ns = "gtceu"
    return ns + ":" + name.lower() if ns else None


class Story:
    def __init__(self, source, blocks):
        root = parser.parse(source).root_node
        self.methods = {(text(field(m, "name")), len(field(m, "parameters").named_children)): m
                        for m in nodes(root, "method_declaration")}
        self.env = {}
        self.blocks = blocks
        self.events = []
        self.warnings = set()
        self.tick = 0
        self.steps = {0}
        self.links = {}
        self.pivots = {}
        self.depth = 0
        self.remaining = 12000
        self.title = None
        for declaration in nodes(root, "field_declaration"):
            self.declare(declaration)

    def declare(self, n):
        for v in nodes(n, "variable_declarator"):
            value = field(v, "value")
            if value:
                self.env[text(field(v, "name"))] = self.value(value)

    def value(self, n):
        if not n:
            return None
        s = text(n)
        kind = n.type
        if kind == "identifier":
            return self.env.get(s)
        if kind == "string_literal":
            try:
                return json.loads(s)
            except ValueError:
                return s[1:-1]
        if kind == "decimal_integer_literal":
            return int(s.rstrip("lL"))
        if kind == "decimal_floating_point_literal":
            return float(s.rstrip("dDfF"))
        if kind in ("cast_expression", "parenthesized_expression"):
            return self.value(n.named_children[-1])
        if kind == "unary_expression" and s.startswith("-"):
            x = self.value(n.named_children[-1])
            return -x if isinstance(x, (int, float)) else None
        if kind == "binary_expression":
            a, b = self.value(field(n, "left")), self.value(field(n, "right"))
            op = text(field(n, "operator"))
            if op in ops and a is not None and b is not None:
                if isinstance(a, str) or isinstance(b, str):
                    return str(a) + str(b) if op == "+" else None
                try:
                    return ops[op](a, b)
                except (TypeError, ArithmeticError):
                    return None
        if kind == "field_access":
            return s.split(".")[-1]
        if kind in ("array_initializer", "array_creation_expression"):
            return [self.value(c) for c in n.named_children] if kind == "array_initializer" else self.value(field(n, "value"))
        if kind == "array_access":
            a, i = self.value(field(n, "array")), self.value(field(n, "index"))
            if isinstance(a, list) and isinstance(i, int) and 0 <= i < len(a):
                return a[i]
        if kind not in ("method_invocation", "object_creation_expression"):
            return None
        name = text(field(n, "name") or field(n, "type"))
        args = [self.value(x) for x in arguments(n)]
        base = self.value(field(n, "object"))
        if name == "select" and len(args) == 2 and isinstance(args[1], list):
            return set().union(*(self.box(b[:3], b[3:]) for b in args[1] if isinstance(b, list) and len(b)==6))
        if name == "surface" and len(args) in (4, 5):
            args = [tuple(args[1:4]), args[4] if len(args)==5 else "UP"]
            name = "blockSurface"
        if name in ("of", "asList"):
            return args
        if name in ("everywhere", "all"):
            return set(range(len(self.blocks)))
        if None in args:
            return None
        if name in ("at", "BlockPos", "Vec3", "ofCenter", "centerOf", "blockSurface", "position", "topOf"):
            if not args:
                return None
            p = args[0] if isinstance(args[0], tuple) else tuple(args[:3])
            if len(p) != 3 or not all(isinstance(x, (int, float)) for x in p):
                return None
            if name == "position":
                return self.box(p, p)
            if name in ("centerOf", "ofCenter", "blockSurface", "topOf"):
                d = directions.get(args[-1] if name == "blockSurface" else "UP" if name == "topOf" else "", (0, 0, 0))
                return tuple(v + .5 + m * .5 for v, m in zip(p, d))
            return p
        if name == "fromTo":
            if len(args) == 6:
                return self.box(args[:3], args[3:])
            if len(args) == 2 and all(isinstance(p, tuple) for p in args):
                return self.box(*args)
        if name in ("layer", "layersFrom"):
            return {i for i, b in enumerate(self.blocks) if b[1] == args[0] or
                    (name == "layersFrom" and b[1] > args[0])}
        if isinstance(base, set) and args and isinstance(args[0], set):
            if name == "add":
                return base | args[0]
            if name in ("substract", "subtract"):
                return base - args[0]
        if isinstance(base, tuple):
            if name == "scale" and isinstance(args[0], (float, int)):
                return tuple(v * args[0] for v in base)
            if name in ("getX", "getY", "getZ"):
                return base["XYZ".index(name[-1])]
            if name in ("offset", "add") and len(args) == 3:
                return tuple(x + y for x, y in zip(base, args))
            key = {"above": "UP", "below": "DOWN"}.get(name, name.upper())
            if key in directions:
                return tuple(x + y * (args or [1])[0] for x, y in zip(base, directions[key]))
        return None

    def box(self, a, b):
        bounds = [(min(x, y), max(x, y)) for x, y in zip(a, b)]
        return {i for i, p in enumerate(self.blocks) if all(lo <= p[j] <= hi for j, (lo, hi) in enumerate(bounds))}

    def run(self, n):
        if n is None or self.remaining <= 0:
            return
        self.remaining -= 1
        kind = n.type
        if kind in ("block", "expression_statement"):
            for c in n.named_children:
                self.run(c)
        elif kind == "local_variable_declaration":
            self.declare(n)
            for v in nodes(n, "variable_declarator"):
                if "showIndependentSection" in text(v):
                    self.run(field(v, "value"))
        elif kind == "for_statement":
            self.run(field(n, "init"))
            for _ in range(256):
                condition = self.value(field(n, "condition"))
                if condition is None:
                    self.warnings.add("for: " + text(field(n, "condition")))
                if not condition or not self.remaining:
                    break
                self.run(field(n, "body"))
                self.run(field(n, "update"))
            else:
                self.warnings.add("for: limit")
        elif kind == "enhanced_for_statement":
            items = self.value(field(n, "value"))
            if not isinstance(items, list):
                self.warnings.add("for: " + text(field(n, "value")))
                return
            for item in items[:256]:
                self.env[text(field(n, "name"))] = item
                self.run(field(n, "body"))
        elif kind == "if_statement":
            test = self.value(field(n, "condition"))
            if test is None:
                self.warnings.add("if: " + text(field(n, "condition")))
            else:
                self.run(field(n, "consequence" if test else "alternative"))
        elif kind == "update_expression":
            k = text(n.named_children[0])
            if isinstance(self.env.get(k), int):
                self.env[k] += 1 if "++" in text(n) else -1
        elif kind == "assignment_expression":
            if "showIndependentSection" in text(n):
                self.run(field(n, "right"))
                return
            k = text(field(n, "left"))
            v = self.value(field(n, "right"))
            op = text(field(n, "operator"))
            if op in ("+=", "-=") and isinstance(v, int) and isinstance(self.env.get(k), int):
                v = ops[op[0]](self.env[k], v)
            self.env[k] = v
        elif kind == "method_invocation":
            try:
                self.call(n)
            except (TypeError, ValueError, IndexError, KeyError):
                self.warnings.add(f"L{n.start_point.row+1} {text(field(n,'name'))}")
        elif not kind.endswith("comment"):
            self.warnings.add(kind)

    def call(self, n):
        calls = dict(reversed(list(chain(n))))
        name = next(iter(calls))
        if name in ("world", "overlay", "effects", "special"):
            calls.pop(name)
            name = next(iter(calls), "")
        raw = calls[name]
        a = [self.value(x) for x in raw]
        def arg(key):
            return self.value(calls[key][0]) if calls.get(key) else None
        def emit(kind, *values):
            self.events.append([self.tick, kind, *values])
        if "attachKeyFrame" in calls or "addKeyframe" in calls:
            self.steps.add(self.tick)
        if name == "title":
            self.title = [a[0], a[-1], a[-2], a[2], a[1]]
        elif name == "idle":
            self.tick += int(a[0])
        elif name == "rotateCameraY":
            emit("turn", float(a[0]))
        elif name == "rotateAround":
            for _ in range(4):
                emit("turn", 90)
                self.tick += int(a[0]) // 4
        elif name in ("showBasePlate", "init5x5", "init7x7", "init9x9", "initAll"):
            emit("show", [i for i, b in enumerate(self.blocks) if b[1] == 0], "UP")
        elif name in ("showSection", "hideSection", "showIndependentSection", "showSectionAndConnect",
                      "hideSectionAndDisconnect", "showOutline", "showSelectionWithText"):
            selection = a[2] if name == "showOutline" else a[0]
            if isinstance(selection, int) and len(a) in (4, 7):
                selection = self.box(a[:3], a[-4:-1])
            if isinstance(selection, tuple):
                selection = self.box(selection, a[1] if isinstance(a[1], tuple) else selection)
            if not isinstance(selection, set):
                raise ValueError()
            if name == "showOutline":
                emit("outline", sorted(selection), a[0], int(a[-1]))
            else:
                if name == "showIndependentSection":
                    self.links[text(field(n.parent, "name") or field(n.parent, "left"))] = sorted(selection)
                emit("hide" if name.startswith("hide") else "show", sorted(selection), a[-1] if isinstance(a[-1], str) else "")
        elif name in ("configureCenterOfRotation", "rotateSection", "moveSection"):
            link = text(raw[0])
            indices = self.links[link]
            if name == "configureCenterOfRotation":
                if not isinstance(a[1], tuple):
                    raise ValueError()
                self.pivots[link] = a[1]
            elif name == "moveSection":
                if not isinstance(a[1], tuple):
                    raise ValueError()
                emit("move", indices, a[1], int(a[-1]))
            else:
                emit("rotate", indices, list(map(float, a[1:4])), int(a[-1]), self.pivots.get(link))
        elif name == "showText":
            if not all(isinstance(x, str) for x in a[1:3]) or len(a) < 3:
                raise ValueError()
            anchor = arg("pointAt")
            if "pointAt" in calls and not anchor:
                self.warnings.add("pointAt")
            emit("text", int(a[0]), a[2], a[1], anchor, arg("colored"))
        elif name == "showControls":
            item = text(calls["withItem"][0]) if "withItem" in calls else ""
            emit("control", int(a[-1]), a[0], "leftClick" in calls, item[:90], "whileSneaking" in calls)
        elif name in ("showUI", "showToolGrid"):
            self.warnings.add(name + " (示意)")
            writes = []
            target = ""
            for key, params in reversed(list(chain(n))):
                if key in ("slot", "tank"):
                    target = ("S" if key == "slot" else "T") + text(params[0])
                elif key in ("withItem", "withFluid", "recipe"):
                    label = " ".join(text(params[0]).split())
                    amount = re.search(r"(?:,\s*|getFluid\()(\d+)\s*\)$", label)
                    item = re.search(r"(?:Items|Materials|Fluids)\.(\w+)", label)
                    writes.append([target, item[1] if item else label.strip('"'),
                                   int(amount[1]) if amount else None,
                                   self.value(params[1]) if len(params)>1 else 0])
            emit("panel", int(arg("show")), arg("at") if name == "showUI" else a[0],
                 text(raw[0]) if name == "showUI" else "3×3", arg("outline"), writes)
        elif name in ("setBlock", "replaceBlocks", "setBlocks", "destroyBlock"):
            bid = "minecraft:air" if name == "destroyBlock" else block_id(text(raw[1]))
            if not bid or not isinstance(a[0], (tuple, set)):
                raise ValueError()
            positions = [a[0]] if isinstance(a[0], tuple) else [self.blocks[i][:3] for i in sorted(a[0])]
            for pos in positions:
                if not self.box(pos, pos):
                    self.blocks.append([*pos, "minecraft:air", "north", 0])
                    emit("show", [len(self.blocks)-1], "")
                emit("set", pos, bid)
            self.warnings.add("setBlock (推断材质)")
        elif (name, len(a)) in self.methods and self.depth < 8:
            method = self.methods[name, len(a)]
            old = self.env
            self.env = old.copy()
            for param, val in zip(field(method, "parameters").named_children, a):
                self.env[text(field(param, "name"))] = val
            self.depth += 1
            try:
                self.run(field(method, "body"))
            finally:
                self.depth -= 1
                self.env = old
        elif name not in ("attachKeyFrame", "markAsFinished", "configureBasePlate", "addKeyframe"):
            self.warnings.add(name)

    def compile(self, method):
        self.run(field(self.methods[method, 2], "body"))
        if not self.remaining:
            self.warnings.add("instruction limit")
        if not any(e[1] == "show" and e[2] for e in self.events):
            self.warnings.add("静态结构")
            self.events.insert(0, [0, "show", list(range(len(self.blocks))), ""])
        end = max([self.tick, 1] + [e[0]+e[2] for e in self.events if e[1] in ("text", "control", "panel")])
        return dict(title=self.title, events=self.events, steps=sorted(self.steps),
                    duration=end, warnings=sorted(self.warnings))

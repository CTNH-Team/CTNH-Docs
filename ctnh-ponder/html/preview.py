"""Build an offline CTNH scene browser directly from Java and structure NBT."""
import argparse
import base64
import json
import os
import re
import sys
import zipfile
from pathlib import Path

HOME = Path(__file__).resolve().parent
DEPS = HOME / ".deps"
sys.path[:0] = [str(DEPS), str(HOME.parent / "scripts")]
from build_storyboard_nbt import read_nbt
from story import Story, arguments, field, nodes, parser, text


def collect(modules):
    for module in sorted(modules.iterdir()):
        src = module / "src/main"
        if not module.name.startswith(("CTNH-", "CTPP")):
            continue
        java = {p.stem: p for p in (src / "java").glob("**/client/ponder/**/*.java")}
        boards = {p.relative_to(root).with_suffix("").as_posix(): p
                  for root in (src / "resources/assets").glob("*/ponder") for p in root.rglob("*.nbt")}
        seen = set()
        for name, registry in java.items():
            if not name.endswith("PonderScenes"):
                continue
            root = parser.parse(registry.read_bytes()).root_node
            for ref in nodes(root, "method_reference"):
                call = ref.parent.parent
                if call.type != "method_invocation" or text(field(call, "name")) != "addStoryBoard":
                    continue
                key = text(arguments(call)[0]).strip('"')
                cls, method = text(ref).split("::")
                if (key, cls, method) in seen:
                    continue
                seen.add((key, cls, method))
                if key not in boards or cls not in java:
                    print("Missing:", module.name, key, cls, file=sys.stderr)
                    continue
                nbt = read_nbt(boards[key].read_bytes())
                blocks = []
                for entry in nbt["blocks"]:
                    state = nbt["palette"][entry["state"]]
                    if state["Name"] in ("minecraft:air", "minecraft:structure_void", "minecraft:cave_air"):
                        continue
                    props = state.get("Properties", {})
                    mask = sum(1 << i for i, side in enumerate(("down","up","north","south","west","east"))
                               if props.get(side) == "true")
                    tile = entry.get("nbt", {})
                    cable = tile.get("cable", {})
                    links = cable.get("visual", {}).get("connections", [])
                    if links:
                        mask = sum(1 << i for i, side in enumerate(("down","up","north","south","west","east"))
                                   if side in links)
                    blocks.append([*entry["pos"], cable.get("id", state["Name"]), props.get("facing", "north"),
                                   tile.get("connections", mask)])
                story = Story(java[cls].read_bytes(), blocks)
                scene = story.compile(method)
                if not scene["title"] or not all(scene["title"]):
                    scene["title"] = [cls+"."+method, key, key, method, method]
                    scene["warnings"].append("title")
                scene.update(module=module.name, path=key, source=cls+"::"+method, blocks=blocks)
                yield scene


def textures(modules, ids):
    index = {}
    archives = []
    def add(path, resource):
        if "/textures/block/" not in path or not path.endswith(".png"):
            return
        ns, name = path.split("/textures/block/", 1)
        parts = name[:-4].split("/")
        index.setdefault((ns, parts[-1]), resource)
        if len(parts) > 1:
            index[ns, "/".join(parts[-2:])] = resource

    cache = Path(os.environ.get("GRADLE_USER_HOME", Path.home()/".gradle")) / "caches/modules-2/files-2.1"
    for dep in ("appeng/appliedenergistics2-forge", "vazkii.botania/Botania", "com.simibubi.create/create-1.20.1"):
        archives.extend(sorted((cache/dep).glob("*/*/*.jar"), reverse=True))
    archives.extend(modules.glob("*/build/moddev/artifacts/client-extra-1.20.1-*.jar"))
    for jar in archives:
        if jar.stem.endswith(("sources", "javadoc", "slim")) or not zipfile.is_zipfile(jar):
            continue
        with zipfile.ZipFile(jar) as z:
            for path in z.namelist():
                if path.startswith("assets/"):
                    add(path[7:], (jar, path))
        if jar.name.startswith("client-extra"):
            break
    for root in [modules.parent.parent/"assets", *modules.glob("*/src/main/resources/assets")]:
        for p in root.glob("*/textures/block/**/*.png"):
            add(p.relative_to(root).as_posix(), p)

    aliases = {"coke_oven_bricks":"machine_coke_bricks", "coke_oven":"machine_coke_bricks",
               "coke_oven_hatch":"machine_coke_bricks", "snow_block":"snow", "cleanroom":"plascrete",
               "water":"water_still", "lava":"lava_still", "solid_machine_casing":"machine_casing_solid_steel",
               "iron_door":"iron_door_bottom", "oak_fence":"oak_planks", "oak_stairs":"oak_planks"}
    def encode(resource):
        if isinstance(resource, tuple):
            with zipfile.ZipFile(resource[0]) as z:
                raw = z.read(resource[1])
        else:
            raw = resource.read_bytes()
        return base64.b64encode(raw).decode()
    result = {}
    for bid in sorted(ids):
        ns, name = bid.split(":", 1)
        short = re.sub(r"^(ulv|lv|mv|hv|ev|iv|luv|zpm|uv|uhv)_", "", name)
        faces = {}
        for face, candidates in {
            "side":[aliases.get(name, name), name+"_side", name+"/side", name+"_block", short],
            "top":[name+"_top", name+"/top"],
            "front":[name+"_front", name+"/front", name+"/overlay_front", short+"/overlay_front"]
        }.items():
            for candidate in candidates:
                if (ns, candidate) in index:
                    faces[face] = encode(index[ns, candidate])
                    break
        result[bid] = faces
    return result


def build(modules, output, query):
    scenes = [s for s in collect(modules) if not query or query.lower() in
              " ".join([s["module"], s["path"], s["source"], *s["title"]]).lower()]
    if not scenes:
        raise SystemExit("No scenes matched")
    scenes.sort(key=lambda s: (s["title"][0] != "cleanroom_building", s["module"], s["path"]))
    def ids(s):
        return {b[3] for b in s["blocks"]} | {e[3] for e in s["events"] if e[1] == "set"}
    images = textures(modules, set().union(*(ids(s) for s in scenes)))
    for s in scenes:
        s["missing"] = sorted(i for i in ids(s) if not images[i] and i != "minecraft:air")
        print(s["module"], s["title"][0], len(s["blocks"]), s["duration"],
              sum(e[1]=="text" for e in s["events"]), len(s["warnings"]))
    html = (HOME/"viewer.html").read_text(encoding="utf8")
    for lib, path in [("three", "build/three.min.js"), ("lucide", "dist/umd/lucide.min.js")]:
        root = DEPS/"node_modules"/lib
        code = (root/path).read_text(encoding="utf8")
        license_text = (root/"LICENSE").read_text(encoding="utf8")
        html = html.replace(f"/*{lib}*/", f"/*{license_text}*/\n{code}\n")
    data = json.dumps([scenes, images], ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html.replace("/*DATA*/null", data), encoding="utf8")
    print(f"{len(scenes)} scenes -> {output}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--modules", type=Path, default=HOME.parents[2]/"CTNH-Modules/modules")
    cli.add_argument("--scene", default="")
    cli.add_argument("-o", type=Path, default=HOME/"exports/ctnh.html")
    args = cli.parse_args()
    build(args.modules.resolve(), args.o, args.scene)

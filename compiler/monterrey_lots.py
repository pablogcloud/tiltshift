"""Import reviewed standalone examples into a Monterrey city checkout.

No recipe is executed here. Run the source gate before compiling the result.
Lot geometry is in metres in the recipe frame, never WGS84 deltas. Preserve
the original model body and replacement masks. Change only the lot-specific
metadata and bind each data citation to the city's pinned register.
"""
import argparse
import ast
import json
from pathlib import Path
import tempfile

from common import City, ROOT
from monterrey import TERRAIN_LANDMARKS
from lot import ring as lot_ring
from provenance import SLUG, data_source, provenance, read, register, require, unique, validate


def convert_recipe(source: str, origin: list) -> str:
    """Replace the standalone lot with a tree/furniture mask in local metres."""
    tree = ast.parse(source)
    places = [s.value for s in tree.body if isinstance(s, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == "PLACE" for t in s.targets)]
    require(len(places) == 1, "Expected a single PLACE declaration")

    def fields(node):
        if isinstance(node, ast.Dict):
            return {ast.literal_eval(k): v for k, v in zip(node.keys, node.values)}
        require(isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id == "dict" and not node.args, "Unsupported metadata expression")
        return {k.arg: k.value for k in node.keywords}

    place = places[0]
    require(isinstance(place, ast.Call), "Expected a standalone PLACE = dict(...)")
    meta = fields(place)
    require("lot" in meta and "clear" not in meta and None not in meta, "Expected a standalone lot")
    require(list(ast.literal_eval(meta["at"])) == origin, "Lot origin differs from recipe placement")
    lot = fields(meta["lot"])
    require(set(lot) <= {"ground", "surface"}, "Inspect driveway or custom lot settings first")
    ring = lot["ground"]
    # lot.py accepts bounding rectangles as west/south/east/north. The city
    # mask convention instead means center and dimensions. Expand explicitly.
    if isinstance(ring, (ast.Tuple, ast.List)):
        coords = ast.literal_eval(ring)
        if len(coords) == 4 and all(isinstance(v, (int, float)) for v in coords):
            coords = lot_ring(coords)
        require(len(coords) >= 3 and all(len(p) == 2 for p in coords), "Invalid ground ring")
        value = repr(coords)
    else:
        require(isinstance(ring, ast.Name) and ring.id == "GROUND", "Unsupported ground expression")
        value = ring.id

    kw = next(k for k in place.keywords if k.arg == "lot")
    edits = [(kw, f"clear=[{value}]")]
    if isinstance(meta["replace"], (ast.Tuple, ast.List)):
        for mask in meta["replace"].elts:
            if isinstance(mask, (ast.List, ast.Tuple)) and len(mask.elts) == 4:
                try:
                    bounds = ast.literal_eval(mask)
                except ValueError:
                    continue
                if all(isinstance(v, (int, float)) for v in bounds):
                    edits.append((mask, repr(lot_ring(bounds))))
    # Some recipes reuse the lot ring for actual paving. Keep their geometry
    # attached to the same polygon. Reject any other live lot dependency.
    for node in ast.walk(tree):
        if isinstance(node, ast.Subscript) and ast.unparse(node) == "PLACE['lot']['ground']":
            edits.append((node, 'PLACE["clear"][0]'))
    # AST columns are UTF-8 byte offsets. Apply edits backwards to preserve
    # original locations of the unmodified code.
    result = source.encode()
    for node, replacement in sorted(edits, key=lambda e: (e[0].lineno, e[0].col_offset), reverse=True):
        lines = result.splitlines(keepends=True)
        before = b"".join(lines[:node.lineno-1]) + lines[node.lineno-1][:node.col_offset]
        after = lines[node.end_lineno-1][node.end_col_offset:] + b"".join(lines[node.end_lineno:])
        result = before + replacement.encode() + after
    result = result.decode()
    for node in ast.walk(ast.parse(result)):
        if isinstance(node, ast.Subscript):
            require(ast.unparse(node) != "PLACE['lot']", "Unconverted lot dependency")
    return result


def city_citations(doc, key, original, city_register):
    """Change credit wording only for independently pinned copies of the same archive."""
    links = []
    for entry in doc["sources"]:
        if entry["kind"] == "reference":
            links.append(entry)
            continue
        name = entry["dataset"]
        require(name in city_register and name in original, f"Missing regional input {name}")
        require(all(original[name][field] == city_register[name][field]
                    for field in ("url", "terms", "termsUrl", "sha256")),
                f"Different regional snapshot or terms for {name}")
        links.append(data_source(city_register, name, entry["record"], entry["use"]))
    identity = "monterrey/" + key
    return validate(dict(doc, id=identity, sources=links), identity, city_register)


def prepare(city, examples: Path, terrain_city: Path | None = None):
    """Validate all selected inputs before touching the target tree."""
    layers = register(city.path)
    staged, excluded = {}, []
    for project in sorted(examples.glob("monterrey-*")):
        require(SLUG.fullmatch(project.name), f"Invalid example {project.name}")
        key = project.name.removeprefix("monterrey-")
        local = project/"cities"/project.name
        folder = local/"landmarks"/key
        lot = json.loads((folder/"lot.json").read_text(), object_pairs_hook=unique)
        require(lot["id"] == project.name and lot["place"]["id"] == key,
                f"Incorrect lot identity in {project.name}")
        origin = lot["origin"]
        require(origin == json.loads((local/"city.json").read_text(), object_pairs_hook=unique)["origin"], f"Stale lot frame for {key}")
        ox, oy = city.xy(*origin)
        if not city.contains(ox, oy):
            excluded.append(key)
            continue
        require(all(city.contains(ox+x, oy+y) for x, y in lot["ground"]), f"Partial city lot {key}")
        original = register(local)
        doc = provenance(folder, original)
        recipe = folder/"model.py"
        require(recipe.is_file() and not recipe.is_symlink(), f"Missing Python recipe for {key}")
        source = convert_recipe(recipe.read_text(), origin)
        staged[key] = (source, city_citations(doc, key, original, layers))
    require(staged, "No in-frame Monterrey examples")
    if terrain_city is not None:
        original = register(terrain_city)
        for key in TERRAIN_LANDMARKS:
            require(key not in staged, f"Conflicting terrain identity {key}")
            folder = terrain_city/"landmarks"/key
            doc = provenance(folder, original)
            recipe = folder/"model.py"
            require(recipe.is_file() and not recipe.is_symlink(), f"Missing terrain recipe for {key}")
            staged[key] = (recipe.read_text().rstrip()+"\n", city_citations(doc, key, original, layers))
    return staged, excluded


def stage(base, staged, check=False):
    """Idempotent import. Never overwrite divergent edits or other city objects."""
    pending = {}
    for key, (recipe, doc) in staged.items():
        folder = base/key
        if folder.exists():
            require(not folder.is_symlink() and (folder/"model.py").read_text() == recipe
                    and read(folder/"source.json") == doc, f"Conflicting recipe or provenance for {key}")
        else:
            pending[key] = (recipe, doc)
    if check:
        require(not pending, f"Missing {len(pending)} imported landmarks")
        return 0
    base.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        for key, (recipe, doc) in pending.items():
            folder = Path(tmp)/key
            folder.mkdir()
            (folder/"model.py").write_text(recipe)
            (folder/"source.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False)+"\n")
        for key in pending:
            (Path(tmp)/key).rename(base/key)
    return len(pending)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--examples", type=Path, default=ROOT/"examples", help="Reviewed examples tree")
    cli.add_argument("--terrain-city", type=Path, help="Additional approved cities/monterrey source tree")
    cli.add_argument("--check", action="store_true", help="Compare all files without writing")
    args = cli.parse_args()
    from monterrey_inputs import CITY as city
    staged, excluded = prepare(city, args.examples, args.terrain_city)
    count = stage(city.path/"landmarks", staged, args.check)
    print(json.dumps(dict(eligible=len(staged), created=count, outside=excluded)))

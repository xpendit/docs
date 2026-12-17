"""Refresh api/openapi.json from xcore.

Usage: git -C ../xcore show origin/main:public_api/openapi.json | python3 scripts/sync-openapi.py

Mintlify orders the sidebar by path order, so paths are sorted by the tag order of the overlay.
Fails when an endpoint has no Spanish title or description, instead of publishing it in English.
Warns when the English description of an endpoint changed, because the Spanish one may be outdated.
"""

import json
import pathlib
import sys

API = pathlib.Path(__file__).resolve().parent.parent / "api"

# drf-spectacular's default pagination example points to a placeholder host.
raw = sys.stdin.read().replace("http://api.example.org/accounts/", "https://xcore.xpendit.com/public/v1/...")
spec = json.loads(raw)

# Not for general use: dropped from the file too, because readers can download it.
HIDDEN_TAG = "Budgets"
spec["tags"] = [tag for tag in spec["tags"] if tag["name"] != HIDDEN_TAG]
spec["paths"] = {
    path: operations
    for path, operations in spec["paths"].items()
    if next(iter(operations.values()))["tags"][0] != HIDDEN_TAG
}

overlay = json.loads((API / "overlay-es.json").read_text())

tag_order = next(
    [tag["name"] for tag in action["update"]["tags"]]
    for action in overlay["actions"]
    if "tags" in action.get("update", {})
)
translated = {action["target"]: action.get("update", {}) for action in overlay["actions"]}


def operations_by_target(document):
    return {
        f"$.paths['{path}'].{method}": operation
        for path, operations in document["paths"].items()
        for method, operation in operations.items()
    }


existing = operations_by_target(spec)
missing = sorted(
    target
    for target in existing
    if not ((update := translated.get(target, {})).get("summary") and update.get("description"))
)
stale = sorted(target for target in translated.keys() - existing.keys() if target.startswith("$.paths"))
unknown_tags = sorted({operation["tags"][0] for operation in existing.values()} - set(tag_order))
if missing or stale or unknown_tags:
    sys.exit(f"Update api/overlay-es.json.\nMissing: {missing}\nStale: {stale}\nUnknown tags: {unknown_tags}")

spec["paths"] = dict(
    sorted(spec["paths"].items(), key=lambda item: tag_order.index(next(iter(item[1].values()))["tags"][0]))
)
output = API / "openapi.json"
previous = operations_by_target(json.loads(output.read_text())) if output.exists() else {}
output.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n")
print(f"{len(existing)} endpoints synced")

for target in sorted(existing.keys() & previous.keys()):
    if existing[target].get("description") != previous[target].get("description"):
        print(f"Warning: the English description changed, check the Spanish one: {target}")

import json, pathlib, zipfile
root=pathlib.Path(__file__).resolve().parents[1]
market=json.loads((root/".claude-plugin/marketplace.json").read_text())
assert {p["name"] for p in market["plugins"]} == {"storyengine-integration","storyengine-inputs"}
for p in market["plugins"]:
    name=p["name"]; plugin=root/p["source"]
    meta=json.loads((plugin/".claude-plugin/plugin.json").read_text())
    with zipfile.ZipFile(root/"approved"/f"{name}-claude.zip") as z:
        expected={n.split("/",1)[1]:z.read(n) for n in z.namelist() if not n.endswith("/")}
    folder=plugin/"skills"/name
    actual={str(f.relative_to(folder)):f.read_bytes() for f in folder.rglob("*") if f.is_file() and "__pycache__" not in f.parts}
    assert actual==expected, f"{name}: marketplace must match approved ZIP"
    release=json.loads(actual["release.json"])
    assert meta["name"]==name and meta["version"]==release["version"]
    print(name,meta["version"],"matches approved ZIP")

# ChatGPT workspace marketplace (chatgpt/): every JSON parses, and each plugin folder matches its approved ZIP and version.
cg=root/"chatgpt"
if cg.exists():
    for f in cg.rglob("*.json"):
        json.loads(f.read_text())
    cmarket=json.loads((cg/".agents/plugins/marketplace.json").read_text())
    for p in cmarket["plugins"]:
        name=p["name"]; plugin=cg/"plugins"/name
        meta=json.loads((plugin/".codex-plugin/plugin.json").read_text())
        with zipfile.ZipFile(root/"approved"/f"{name}-chatgpt.zip") as z:
            expected={n.split("/",1)[1]:z.read(n) for n in z.namelist() if not n.endswith("/")}
        folder=plugin/"skills"/name
        actual={str(f.relative_to(folder)):f.read_bytes() for f in folder.rglob("*") if f.is_file() and "__pycache__" not in f.parts}
        assert actual==expected, f"chatgpt {name}: workspace plugin must match approved ZIP"
        release=json.loads(actual["release.json"])
        assert meta["name"]==name and meta["version"]==release["version"], f"chatgpt {name}: plugin.json version must match release.json"
        print("chatgpt",name,meta["version"],"matches approved ZIP")

"""Drives the MCP server over stdio the way a client does, and checks what comes back.

Usage: python tools/mcp_smoke.py [server executable]
"""
import base64, json, os, shutil, subprocess, sys, time

server = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "out/blood_visual_mcp.exe")
p = subprocess.Popen([server], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8")
ids = 0

def send(method, params=None, reply=True):
    global ids
    message = {"jsonrpc": "2.0", "method": method}
    if params is not None: message["params"] = params
    if reply:
        ids += 1
        message["id"] = ids
    p.stdin.write(json.dumps(message) + "\n"); p.stdin.flush()
    if reply:
        answer = json.loads(p.stdout.readline())
        assert answer["id"] == ids, answer
        assert "result" in answer, answer
        return answer["result"]

def call(tool, **arguments):
    start = time.time()
    r = send("tools/call", {"name": tool, "arguments": arguments})
    print(f"{tool:20} {'error' if r.get('isError') else 'ok':6} {time.time() - start:5.1f} s")
    return r

SIGNATURE = "pub fn draw(move fonts: visual.Fonts) -> visual.Scene fails { visual.Error } {\n"
GOOD = SIGNATURE + """    let s = visual.Scene.new(640, 400, move fonts)?
    s.background(visual.Paint.of(0x14213D))
    s.fill(visual.Path.svg("M320 60 L400 220 H240 Z")?, visual.Paint.of(0xFCA311))
    let _ = s.text("Made by an agent", 320.0, 320.0, visual.TextStyle { size: 44.0, weight: 700, align: .Center }, visual.Paint.of(0xFFFFFF))?
    s
}
"""
info = send("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "smoke", "version": "1"}})
assert info["serverInfo"]["name"] == "blood_visual"
send("notifications/initialized", reply=False)
names = {t["name"] for t in send("tools/list")["tools"]}
assert names == {"get_capabilities", "get_api_reference", "render", "validate", "get_image_metadata", "get_render_errors", "list_presets"}, names

caps = call("get_capabilities")["structuredContent"]
assert "png" in caps["formats"] and len(caps["fonts"]) > 5
assert len(call("list_presets")["structuredContent"]["presets"]) == 12
assert "visual.Scene.new" in call("get_api_reference")["content"][0]["text"]
assert call("get_api_reference", topic="../secrets").get("isError")

r = call("render", source=GOOD, name="smoke", format="png")
assert not r.get("isError"), r["content"][0]
report = r["structuredContent"]["report"]
assert (report["width"], report["height"], report["findings"]) == (640, 400, []), report
assert base64.b64decode(r["content"][-1]["data"])[:2] == b"\xff\xd8"
meta = call("get_image_metadata", path="out/smoke.png")["structuredContent"]
assert (meta["width"], meta["height"], meta["transparent_pixels"]) == (640, 400, 0), meta
assert call("get_image_metadata", path="out/../package.blood").get("isError")

r = call("validate", source=GOOD.replace("320.0, 320.0", "620.0, 320.0"), name="smoke_bad")
assert [f["kind"] for f in r["structuredContent"]["report"]["findings"]] == ["TextOffCanvas"], r["structuredContent"]

r = call("render", source=SIGNATURE + "    visual.Scene.missing()\n}\n", name="smoke_broken")
assert r["isError"] and r["structuredContent"]["stage"] == "compile" and "drawing.blood:3" in r["structuredContent"]["diagnostics"], r
assert call("get_render_errors", name="smoke_broken")["structuredContent"]["stage"] == "compile"

# One drawing's syntax error must not break the next drawing.
r = call("render", source="pub fn draw( {", name="smoke_syntax")
assert r["isError"] and r["structuredContent"]["stage"] == "compile", r

# A drawing must not be able to reach the machine it runs on.
r = call("render", source=GOOD.replace("fails {", "needs { std.sys.Fs } fails {", 1), name="smoke_reach")
assert r["isError"] and r["structuredContent"]["stage"] == "compile", r
assert call("render", source=GOOD, name="../evil").get("isError")
r = call("render", source=GOOD, name="smoke", format="webp", scale=2)
assert r["structuredContent"]["report"]["width"] == 1280, r

p.stdin.close()
for name in ["smoke", "smoke_bad", "smoke_broken", "smoke_syntax", "smoke_reach"]:
    shutil.rmtree(f"drawings/src/{name}", ignore_errors=True)
assert p.wait(10) == 0
print("all MCP checks passed")

"""Renders every ```blood block in agent-skill/ through the MCP server, so the docs cannot rot.

Usage: python tools/check_docs.py [server executable]
Images go to out/doc_*.png. Fails if a block does not compile or validation finds an issue.
"""
import concurrent.futures, json, os, pathlib, re, subprocess, sys

server = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "out/blood_visual_mcp.exe")
blocks = []
for path in sorted(pathlib.Path("agent-skill").rglob("*.md")):
    for i, code in enumerate(re.findall(r"```blood\n(.*?)```", path.read_text("utf-8"), re.S)):
        blocks.append((f"doc_{path.stem.lower().replace('-', '_')}_{i}", code))
hello = {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "docs", "version": "1"}}

def render(name, code):
    lines = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": hello}, {"jsonrpc": "2.0", "method": "notifications/initialized"},
             {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "render", "arguments": {"source": code, "name": name}}}]
    done = subprocess.run([server], input="".join(json.dumps(l) + "\n" for l in lines), capture_output=True, text=True, encoding="utf-8")
    result = json.loads(done.stdout.splitlines()[-1])["result"]["structuredContent"]
    ok = result["stage"] == "done" and not result["report"]["findings"]
    print("ok    " if ok else "FAILED", name, "" if ok else json.dumps(result, indent=1).replace("\\n", "\n")[:2500])
    return ok

# Three at a time keeps the machine responsive.
with concurrent.futures.ThreadPoolExecutor(3) as pool:
    results = list(pool.map(lambda b: render(*b), blocks))
sys.exit(0 if blocks and all(results) else 1)

import json, os
from pathlib import Path
root = Path(__file__).resolve().parent.parent
key = "ravix_studio"
config = {"command":str(root/"runtime/python.exe"),"args":[str(root/"agent/mcp.py")]}
(root/"mcp.local.json").write_text(json.dumps({"mcpServers":{key:config}},indent=2),encoding="utf8")
(root/"codex.local.toml").write_text("[mcp_servers."+key+"]\n"+"".join(k+" = "+json.dumps(v)+"\n" for k,v in config.items()),encoding="utf8")
print("Copy the entry in codex.local.toml or mcp.local.json into your MCP client's configuration.")
import subprocess
panel = Path(os.environ["APPDATA"])/"Adobe/CEP/extensions/RAVIXStudio"
panel.parent.mkdir(parents=True,exist_ok=True)
if not os.path.lexists(panel):
    subprocess.run(["cmd.exe","/d","/c","mklink","/J",str(panel),str(root)],check=True)
elif panel.resolve()!=root:
    raise SystemExit("An existing panel occupies "+str(panel)+". No files replaced.")
print("Open Window > Extensions > RAVIX Studio in Premiere.")

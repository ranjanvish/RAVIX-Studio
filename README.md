## Standalone Windows x64 · v10.0.148

[Download RAVIX-Studio with MCP and runtime](https://github.com/ranjanvish/RAVIX-Studio/releases/download/v10.0.148/RAVIX-Studio-Windows.zip) · [Release checksums](https://github.com/ranjanvish/RAVIX-Studio/releases/tag/v10.0.148)

1. Extract the entire ZIP to a permanent folder. Run Setup.cmd. No RAVIX Pro, separate Python or Node installation required.
2. Open the RAVIX Studio panel in a CEP-compatible Premiere Pro installation that allows unsigned panels. Setup links this folder into Adobe CEP. Keep it in place.
3. Merge the generated codex.local.toml entry into your Codex config or mcp.local.json entry into a local stdio MCP client. Restart the client. Keep one server per tool on port 17843. The listener ends with the client.
4. Ask your agent to call ravix_studio with action guide, then status. Available actions include eye, catalog, catalog_call, timeline, command, script, history. Check job results before retrying, especially for paid requests and edits.

The repository URL is a download page. Cloud-only agents need a local execution connection. Never expose this port publicly. Only grant trusted agents access. Jobs and media can persist under %LOCALAPPDATA%\RAVIX-studio. Use the release ZIP for the bundled runtime. Older hub instructions below apply to legacy setups.

<p align="center">
  <img src="docs/images/ravix-logo.png" width="320" alt="RAVIX Studio Logo" />
</p>

# RAVIX Studio

> **Author**: Ranjan Vishwakarma ([@ranjanvish](https://github.com/ranjanvish))  
> **Repository**: [https://github.com/ranjanvish/RAVIX-Studio](https://github.com/ranjanvish/RAVIX-Studio)  
> **Version**: `10.0.148`  
> **Extension Bundle ID**: `com.ravix.studio`  
> **Host Target**: Adobe Premiere Pro (v14.0 - 99.9+)

---

## 🖼️ User Interface

<p align="center">
  <img src="docs/images/ui-premiere-studio.png" width="380" alt="RAVIX Studio CEP Panel" />
</p>

---

## Overview

**RAVIX Studio** is an advanced CEP (Common Extensibility Platform) panel extension for Adobe Premiere Pro. It forms the timeline execution and automation layer of the **RAVIX** ecosystem, enabling real-time bi-directional synchronization between Premiere Pro, the local **RAVIX Hub** (`http://127.0.0.1:17843`), and coding agents.

### Key Capabilities
- **Timeline Telepathy**: Live-inspects active sequence, format, playhead position, marker points, and video/audio tracks.
- **Automated Media Import & Placement**: Seamlessly places generated footage, WhisperX-aligned audio beats, and layered sound effects directly onto sequence tracks.
- **Marker & Callout Dispatch**: Injects synchronized cues, labels, and chapter markers into Premiere timelines automatically.
- **Non-Destructive Active Timeline Edits**: Executes surgical timeline operations directly on the user's active sequence without creating duplicate project clones.

---

## Installation

1. Copy or symlink this folder to your Adobe CEP extensions folder:
   ```powershell
   # Windows CEP directory:
   %APPDATA%\Adobe\CEP\extensions\RAVIXStudio
   ```
2. Enable Adobe CEP PlayerDebugMode in Windows Registry:
   ```reg
   reg add "HKEY_CURRENT_USER\Software\Adobe\CSXS.11" /v PlayerDebugMode /t REG_SZ /d 1 /f
   ```
3. Launch Adobe Premiere Pro.
4. Go to **Window > Extensions > RAVIX Studio**.

---

## License

Copyright © 2026 Ranjan Vishwakarma. All rights reserved.  
Licensed for personal and automated production workflows.

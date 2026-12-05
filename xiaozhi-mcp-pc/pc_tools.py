"""PC tools for the Xiaozhi assistant (MCP server over stdio).

Gives the assistant a few safe abilities on your PC:
  - report PC status (CPU, RAM, disk, battery)
  - media keys (play/pause, next, previous, volume)
  - open a website or an app from an allow-list
  - lock the screen
  - a simple to-do list saved in todo.json

Run it through bridge.py, which connects it to your xiaozhi.me MCP endpoint.
"""
import json
import logging
import os
import subprocess
import sys
import time
import webbrowser
from datetime import datetime

import psutil
from fastmcp import FastMCP

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

# Logs must go to stderr: stdout carries the MCP protocol.
logging.basicConfig(level=logging.INFO, stream=sys.stderr,
                    format="%(asctime)s pc_tools %(levelname)s %(message)s")
log = logging.getLogger("pc_tools")

HERE = os.path.dirname(os.path.abspath(__file__))
TODO_FILE = os.path.join(HERE, "todo.json")

# Apps the assistant may open. Key = name it can say, value = command to run.
# Add your own, e.g. "spotify": "spotify" or a full path to an .exe.
APPS = {
    "notepad": "notepad",
    "calculator": "calc",
    "paint": "mspaint",
    "explorer": "explorer",
    "chrome": "chrome",
    "edge": "msedge",
    "spotify": "spotify",
}

mcp = FastMCP("PC Tools")


@mcp.tool()
def get_pc_status() -> dict:
    """Get the status of the user's computer: CPU usage, RAM, disk space, battery and uptime.
    Use when the user asks how their PC/computer is doing (เช็คคอมพิวเตอร์, คอมเป็นยังไงบ้าง)."""
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage(os.path.abspath(os.sep))
    batt = psutil.sensors_battery() if hasattr(psutil, "sensors_battery") else None
    up = int(time.time() - psutil.boot_time())
    return {
        "cpu_percent": psutil.cpu_percent(interval=0.5),
        "ram_used_percent": mem.percent,
        "ram_free_gb": round(mem.available / 1e9, 1),
        "disk_used_percent": disk.percent,
        "disk_free_gb": round(disk.free / 1e9, 1),
        "battery_percent": round(batt.percent) if batt else None,
        "charging": batt.power_plugged if batt else None,
        "uptime": f"{up // 3600} h {up % 3600 // 60} min",
    }


# Windows virtual-key codes for media keys
_VK = {
    "play_pause": 0xB3,
    "next": 0xB0,
    "previous": 0xB1,
    "stop": 0xB2,
    "volume_up": 0xAF,
    "volume_down": 0xAE,
    "mute": 0xAD,
}


@mcp.tool()
def media_control(action: str, times: int = 1) -> dict:
    """Control music/video playing on the user's computer.
    action: one of play_pause, next, previous, stop, volume_up, volume_down, mute.
    times: how many presses (e.g. volume_up 5 times = louder). Max 20.
    Use for requests like เล่น/หยุดเพลง, เพลงถัดไป, เพิ่มเสียงคอม."""
    if action not in _VK:
        return {"success": False, "error": f"unknown action, use one of {list(_VK)}"}
    if sys.platform != "win32":
        return {"success": False, "error": "media keys are only supported on Windows"}
    import ctypes
    times = max(1, min(int(times), 20))
    for _ in range(times):
        ctypes.windll.user32.keybd_event(_VK[action], 0, 0, 0)
        ctypes.windll.user32.keybd_event(_VK[action], 0, 2, 0)
        time.sleep(0.05)
    log.info("media %s x%d", action, times)
    return {"success": True, "action": action, "times": times}


@mcp.tool()
def open_website(url: str) -> dict:
    """Open a website in the user's web browser. url must start with http:// or https://.
    Example: https://www.youtube.com"""
    if not url.lower().startswith(("http://", "https://")):
        return {"success": False, "error": "url must start with http:// or https://"}
    webbrowser.open(url)
    log.info("open website %s", url)
    return {"success": True, "opened": url}


@mcp.tool(description="Open an application on the user's computer (เปิดโปรแกรม). "
                       "Allowed names: " + ", ".join(APPS))
def open_app(name: str) -> dict:
    key = name.strip().lower()
    if key not in APPS:
        return {"success": False, "error": f"not allowed, choose one of {list(APPS)}"}
    try:
        if sys.platform == "win32":
            # 'start' finds apps registered in Windows (chrome, spotify, ...)
            subprocess.Popen(f'start "" {APPS[key]}', shell=True)
        else:
            subprocess.Popen([APPS[key]])
    except Exception as e:
        return {"success": False, "error": str(e)}
    log.info("open app %s", key)
    return {"success": True, "opened": key}


@mcp.tool()
def lock_pc() -> dict:
    """Lock the user's computer screen (ล็อกหน้าจอคอม)."""
    if sys.platform != "win32":
        return {"success": False, "error": "only supported on Windows"}
    import ctypes
    ctypes.windll.user32.LockWorkStation()
    log.info("locked workstation")
    return {"success": True}


def _load_todos():
    try:
        with open(TODO_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def _save_todos(items):
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


@mcp.tool()
def todo_add(text: str) -> dict:
    """Add an item to the user's to-do list (เพิ่มสิ่งที่ต้องทำ / จดไว้ให้หน่อย)."""
    items = _load_todos()
    items.append({"text": text.strip(), "added": datetime.now().strftime("%Y-%m-%d %H:%M")})
    _save_todos(items)
    return {"success": True, "count": len(items)}


@mcp.tool()
def todo_list() -> dict:
    """Read the user's to-do list (มีอะไรต้องทำบ้าง). Items are numbered from 1."""
    items = _load_todos()
    return {"items": [f"{i+1}. {t['text']}" for i, t in enumerate(items)], "count": len(items)}


@mcp.tool()
def todo_done(number: int) -> dict:
    """Remove a finished item from the to-do list by its number (from todo_list)."""
    items = _load_todos()
    if not 1 <= number <= len(items):
        return {"success": False, "error": f"no item {number}, list has {len(items)} items"}
    done = items.pop(number - 1)
    _save_todos(items)
    return {"success": True, "removed": done["text"], "remaining": len(items)}


if __name__ == "__main__":
    mcp.run(transport="stdio", show_banner=False)

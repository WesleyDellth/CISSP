"""Connect pc_tools.py to your xiaozhi.me MCP endpoint.

Reads MCP_ENDPOINT from the .env file next to this script, opens the
WebSocket, starts pc_tools.py, and passes messages both ways.
Reconnects automatically if the connection drops.
"""
import asyncio
import logging
import os
import subprocess
import sys

import websockets
from dotenv import load_dotenv

HERE = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(HERE, ".env"))

logging.basicConfig(level=logging.INFO, format="%(asctime)s bridge %(levelname)s %(message)s")
log = logging.getLogger("bridge")

SERVER = [sys.executable, os.path.join(HERE, "pc_tools.py")]


async def run_once(url):
    async with websockets.connect(url, ping_interval=20, ping_timeout=20) as ws:
        log.info("Connected to Xiaozhi MCP endpoint")
        proc = subprocess.Popen(SERVER, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=sys.stderr, text=True, encoding="utf-8", bufsize=1)

        async def ws_to_proc():
            async for msg in ws:
                if isinstance(msg, bytes):
                    msg = msg.decode("utf-8")
                proc.stdin.write(msg.rstrip("\n") + "\n")
                proc.stdin.flush()

        async def proc_to_ws():
            while True:
                line = await asyncio.to_thread(proc.stdout.readline)
                if not line:
                    raise RuntimeError("pc_tools.py exited")
                await ws.send(line)

        try:
            tasks = [asyncio.create_task(ws_to_proc()), asyncio.create_task(proc_to_ws())]
            done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
            for t in pending:
                t.cancel()
            for t in done:
                t.result()  # re-raise errors
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()


async def main():
    url = os.environ.get("MCP_ENDPOINT", "").strip()
    if not url.startswith(("ws://", "wss://")) or "PASTE_YOUR_TOKEN_HERE" in url:
        log.error("Put your endpoint in .env as: MCP_ENDPOINT=wss://api.xiaozhi.me/mcp/?token=...")
        sys.exit(1)
    # Show a masked version so the user can check the right token was read.
    base, _, token = url.partition("token=")
    log.info("Using endpoint %stoken=%s...%s (token length %d)", base, token[:6], token[-6:], len(token))
    if url.count("wss://") > 1 or " " in url or not token:
        log.error("The endpoint in .env looks wrong (pasted twice, has spaces, or no token). Fix .env.")
        sys.exit(1)
    delay = 1
    while True:
        try:
            await run_once(url)
            delay = 1
        except Exception as e:
            log.warning("Disconnected: %s. Retrying in %ss", e, delay)
        await asyncio.sleep(delay)
        delay = min(delay * 2, 60)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log.info("Stopped")

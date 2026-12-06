# Xiaozhi PC Tools (MCP)

Lets your Xiaozhi assistant do things on your Windows PC by voice.

| Say (Thai or English) | Tool |
|---|---|
| "คอมเป็นยังไงบ้าง" / "How is my PC?" | `get_pc_status`: CPU, RAM, disk, battery |
| "หยุดเพลง", "เพลงถัดไป", "เพิ่มเสียงคอม" | `media_control`: play/pause, next, previous, volume, mute |
| "เปิดเพลง Bodyslam ความเชื่อ", "อยากฟังเพลงชิลๆ" | `play_music`: finds the best YouTube match and plays it in your browser |
| "หาเพลงของ Three Man Down ให้หน่อย" | `search_youtube`: reads out the top 5 results without playing |
| "เปิด YouTube" | `open_website` |
| "เปิด Notepad" / "เปิด Spotify" | `open_app` (only apps in the `APPS` list in `pc_tools.py`) |
| "ล็อกคอม" | `lock_pc` |
| "จดไว้ว่าซื้ออาหารแมว", "มีอะไรต้องทำบ้าง", "ข้อ 1 เสร็จแล้ว" | `todo_add` / `todo_list` / `todo_done` (saved in `todo.json`) |

There is deliberately no shutdown, file delete or "run any command" tool.

## Setup (Windows, once)

1. Install **Python 3.10+** from python.org and tick **Add python.exe to PATH**.
2. Put this folder somewhere on your PC, e.g. `C:\xiaozhi-mcp-pc`.
3. On xiaozhi.me open **Configure → Extensions → MCP Endpoint** and click the **copy** button.
4. Copy `.env.example` to a new file named `.env` and paste the endpoint after `MCP_ENDPOINT=`.
   Keep `.env` private. Anyone with that token can use your assistant's tools.
5. Double-click **`start.bat`**. The first run installs the packages, which takes about a minute.
   Wait until it shows `Connected to Xiaozhi MCP endpoint`.
6. In the console, click the refresh icon next to **Endpoint Status**. It should show **Connected**,
   and the tool list should show all 10 tools (`get_pc_status`, `media_control`, ...).
7. Restart the board, then ask explicitly the first time: "ใช้เครื่องมือเช็คสถานะคอมให้หน่อย"
   ("Use the PC status tool"). Check **History** in the console: a real tool call shows real
   numbers from your PC. If the model just makes up an answer, the tool wasn't called.

If it goes offline later, check that the PC didn't sleep and the `start.bat` window is still open.
If it's connected but shows no tools, look for errors in the `start.bat` window.

The window has to stay open for the tools to work. To start it with Windows, press `Win+R`,
type `shell:startup`, and put a shortcut to `start.bat` in that folder.

## Add your own apps

Edit `APPS` in `pc_tools.py`, e.g. `"line": r"C:\Users\<you>\AppData\Local\LINE\bin\LineLauncher.exe"`,
then restart `start.bat`.

## Music tips

- Music plays on the PC, not on the board. Use the PC speakers or a Bluetooth speaker.
- "หยุดเพลง", "เพลงถัดไป" and "เพิ่มเสียงคอม" control the YouTube tab through the media keys.
- The first time, the browser may block autoplay. Click play once on youtube.com, and after that
  it usually starts by itself.
- If YouTube changes its page and no video is picked, the tool opens the search results instead.

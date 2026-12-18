from __future__ import annotations

import os
from pathlib import Path
import socket
import sys
import threading
import time
import webbrowser

import uvicorn

from shortlist_b2a.web import set_shutdown_callback

HOST = "127.0.0.1"
PORT = 8000
URL = f"http://{HOST}:{PORT}"
PROJECT_ROOT = Path(__file__).resolve().parent


def _is_port_listening(host: str, port: int, timeout: float = 0.5) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((host, port)) == 0


def _open_browser_when_ready(host: str, port: int, url: str, max_wait: float = 15.0) -> None:
    deadline = time.monotonic() + max_wait
    while time.monotonic() < deadline:
        if _is_port_listening(host, port, timeout=0.3):
            webbrowser.open(url)
            return
        time.sleep(0.2)


def main() -> None:
    os.chdir(PROJECT_ROOT)

    logs_dir = PROJECT_ROOT / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_path = logs_dir / "web.log"

    if sys.stdout is None or sys.stderr is None:
        log_file = open(log_path, mode="a", encoding="utf-8", buffering=1)
        if sys.stdout is None:
            sys.stdout = log_file
        if sys.stderr is None:
            sys.stderr = log_file

    if _is_port_listening(HOST, PORT):
        webbrowser.open(URL)
        return

    opener = threading.Thread(
        target=_open_browser_when_ready,
        args=(HOST, PORT, URL),
        daemon=True,
    )
    opener.start()

    config = uvicorn.Config(
        "shortlist_b2a.web:app",
        host=HOST,
        port=PORT,
        log_level="warning",
        use_colors=False,
    )
    server = uvicorn.Server(config)
    set_shutdown_callback(lambda: setattr(server, "should_exit", True))
    server.run()


if __name__ == "__main__":
    main()

"""One-click local server launcher for the Jibin George Sebastian website."""
import functools
import os
import socket
import sys
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(ROOT, "web")


def find_free_port(start: int = 8080, end: int = 8095) -> int:
    for port in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
    return 0


def main():
    if not os.path.isdir(WEB_DIR):
        print(f"Error: web directory not found at {WEB_DIR}", file=sys.stderr)
        sys.exit(1)

    port = find_free_port()
    handler = functools.partial(SimpleHTTPRequestHandler, directory=WEB_DIR)
    server = ThreadingHTTPServer(("127.0.0.1", port), handler)
    actual_port = server.server_address[1]
    url = f"http://127.0.0.1:{actual_port}/index.html"

    print("============================================================", flush=True)
    print("  JIBIN GEORGE SEBASTIAN — OFFICIAL WEBSITE LOCAL SERVER", flush=True)
    print(f"  Serving : {WEB_DIR}", flush=True)
    print(f"  Open URL: {url}", flush=True)
    print("  Press Ctrl+C to stop the server.", flush=True)
    print("============================================================", flush=True)

    if "--no-browser" not in sys.argv:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping local server...")
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()

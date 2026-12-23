import argparse
import threading
import webbrowser

from .app import Watcher, make_server


def main():
    p = argparse.ArgumentParser(prog="watcher", description="Auction Watcher")
    p.add_argument("--port", type=int, default=8766)
    p.add_argument("--no-browser", action="store_true")
    a = p.parse_args()
    w = Watcher()
    server = make_server(w, a.port)
    threading.Thread(target=w.run, daemon=True).start()
    url = f"http://127.0.0.1:{a.port}/"
    print(f"Auction Watcher is running at {url}\nKeep this window open. Press Ctrl+C to stop.")
    if not a.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        w.save()


main()

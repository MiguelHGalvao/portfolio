"""Serve apenas dist em loopback, inclusive a página 404 e os cabeçalhos."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from .content import ROOT


class Preview(SimpleHTTPRequestHandler):
    def list_directory(self, path):
        self.send_error(404)
        return None

    def end_headers(self):
        from pathlib import Path

        for line in (Path(self.directory) / "_headers").read_text("utf-8").splitlines():
            if line.startswith("  "):
                name, value = line.strip().split(": ", 1)
                self.send_header(name, value)
        super().end_headers()

    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        from pathlib import Path

        body = (Path(self.directory) / "404.html").read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)


def server(directory, port=0):
    return ThreadingHTTPServer(("127.0.0.1", port), partial(Preview, directory=str(directory)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8765)
    with server(ROOT / "dist", parser.parse_args().port) as httpd:
        httpd.serve_forever()

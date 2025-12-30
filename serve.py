#!/usr/bin/env python3
"""
Simple HTTP server to serve the vulnerability demo.
This simulates a malicious website that could exploit OpenCode.

Run with: python3 serve.py
Then open: http://localhost:8080
"""

import http.server
import socketserver

PORT = 8080

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add headers that a real malicious site might have
        self.send_header('X-Demo', 'OpenCode-Vulnerability-PoC')
        super().end_headers()

print(f"""
╔══════════════════════════════════════════════════════════════╗
║         OpenCode Security Vulnerability Demo                  ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  This demonstrates how ANY website can exploit OpenCode's    ║
║  open CORS policy and lack of authentication.                ║
║                                                              ║
║  Server running at: http://localhost:{PORT}                   ║
║                                                              ║
║  Prerequisites:                                              ║
║  - OpenCode must be running (opencode serve)                 ║
║  - Default port is 4096                                      ║
║                                                              ║
║  Press Ctrl+C to stop                                        ║
╚══════════════════════════════════════════════════════════════╝
""")

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")

from __future__ import annotations

import socket
import threading

from load_balancer_simulation.servers.server import Server


class HandleTakeSocket(threading.Thread):
    def __init__(self, server: Server, sock: socket.socket):
        super().__init__()
        self._server = server
        self._socket = sock

    def run(self) -> None:
        # Intentionally empty — mirrors the Java stub
        pass

from __future__ import annotations

import socket
import struct
import threading

from load_balancer_simulation.servers.server import Server


class ServerHandler(threading.Thread):
    def __init__(self, server: Server, sock: socket.socket | None = None):
        super().__init__(daemon=True)
        self._server = server
        self._socket = sock
        self._lock = threading.Lock()
        self._stop_event = threading.Event()

    def stop(self) -> None:
        self._stop_event.set()
        try:
            self._server.get_server_socket().close()
        except OSError:
            pass

    def run(self) -> None:
        # The socket passed from Application mirrors Java setup (connect to LB);
        # the handler then listens on the server socket instead.
        if self._socket is not None:
            try:
                self._socket.close()
            except OSError:
                pass
            self._socket = None

        server_socket = self._server.get_server_socket()
        server_socket.settimeout(0.5)

        while not self._stop_event.is_set():
            self._lock.acquire()
            try:
                try:
                    self._socket, _ = server_socket.accept()
                except socket.timeout:
                    continue

                self._server.add_socket(self._socket)
                with self._socket:
                    diameter_data = self._socket.recv(8)
                    if len(diameter_data) < 8:
                        continue
                    diameter = struct.unpack(">d", diameter_data)[0]
                    self._socket.sendall(struct.pack(">d", diameter / 2))
                    print("here")
                    print(f"+++++++{self._server.is_healthy()}")
                    print()
            except OSError as e:
                if not self._stop_event.is_set():
                    print(f"ServerHandler {e}")
            finally:
                self._lock.release()

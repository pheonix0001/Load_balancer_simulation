from __future__ import annotations

import os
import random
import socket
import struct
import threading


class ClientHandler(threading.Thread):
    def __init__(self, client_addr, request_count: int | None = None):
        super().__init__()
        self._lock = threading.Lock()
        self._client_addr = client_addr
        if request_count is not None:
            self._request_count = request_count
        else:
            self._request_count = int(os.environ.get("REQUEST_COUNT", "1000"))

    @staticmethod
    def _gen_diameter() -> float:
        return random.random()

    def run(self) -> None:
        for i in range(self._request_count):
            self._lock.acquire()
            try:
                with socket.create_connection(
                    (self._client_addr.get_host(), self._client_addr.get_load_balancer_port())
                ) as client:
                    port_data = client.recv(4)
                    if len(port_data) < 4:
                        raise OSError("Failed to receive server port from load balancer")
                    server_port = struct.unpack(">i", port_data)[0]
                    print(f"Received port {server_port}")

                    with socket.create_connection(("localhost", server_port)) as ss:
                        diameter = self._gen_diameter()
                        ss.sendall(struct.pack(">d", diameter))

                        radius_data = ss.recv(8)
                        if len(radius_data) < 8:
                            raise OSError("Failed to receive radius from server")
                        radius = struct.unpack(">d", radius_data)[0]
                        print(
                            f"{i + 1}. The diameter of a circle {diameter} has a radius {radius}"
                        )
            except OSError as e:
                print(f"Error from ClientHandler {e}")
            finally:
                self._lock.release()

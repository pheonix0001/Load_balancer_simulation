from __future__ import annotations

import socket
import struct
import threading
from typing import Optional

from load_balancer_simulation.lb.linked_list import LinkedList
from load_balancer_simulation.lb.property import Property
from load_balancer_simulation.servers.server import Server


class LoadBalancers(threading.Thread):
    _cur: Optional[LinkedList.Node] = None

    def __init__(
        self,
        servers: LinkedList | Property | None = None,
        property_: Property | None = None,
    ):
        super().__init__(daemon=True)
        self._lock = threading.Lock()

        # Support LoadBalancers(property) and LoadBalancers(servers, property)
        if isinstance(servers, Property) and property_ is None:
            self._property = servers
            self._servers = LinkedList()
        elif servers is None:
            self._property = property_ or Property({})
            self._servers = LinkedList()
        else:
            self._servers = servers
            self._property = property_

        LoadBalancers._cur = self._servers.get_head()
        self._stop_event = threading.Event()

    def round_robin_routing(self) -> Server:
        with self._lock:
            if LoadBalancers._cur is None:
                LoadBalancers._cur = self._servers.get_head()
            current = LoadBalancers._cur
            LoadBalancers._cur = LoadBalancers._cur.get_next()
            return current.get_server()

    def sticky_round_robin_routing(self) -> None:
        pass

    def get_server_err_log_file_path(self) -> str:
        with self._lock:
            return self._property.get_server_err_log_file()

    def get_server_log_file_path(self) -> str:
        with self._lock:
            return self._property.get_server_log_file()

    def stop(self) -> None:
        self._stop_event.set()

    def run(self) -> None:
        # Bind once outside the accept loop (Java version re-bound each iteration)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as balancer_server:
            balancer_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            balancer_server.bind(("", self._property.get_load_balancer_port()))
            balancer_server.listen()
            balancer_server.settimeout(0.5)

            while not self._stop_event.is_set():
                try:
                    client_sock, _ = balancer_server.accept()
                except socket.timeout:
                    continue
                except OSError as e:
                    raise RuntimeError(e) from e

                with client_sock:
                    server = self.round_robin_routing()
                    port = server.get_server_socket().getsockname()[1]
                    client_sock.sendall(struct.pack(">i", port))
                    print(f"sent {port}")
                    print(f"Server Details {server}")
                    print()

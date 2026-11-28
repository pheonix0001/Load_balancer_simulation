from __future__ import annotations

import socket
import threading


class Server:
    _is_healthy: bool = True
    _failure_rate: float = 0.0
    _success_rate: float = 0.0

    def __init__(
        self,
        server_id: int,
        server_name: str,
        port: int,
        server_socket: socket.socket | None = None,
    ):
        self._server_id = server_id
        self._server_name = server_name
        self._port = port
        self._lock = threading.Lock()
        self._condition = threading.Condition(self._lock)
        self._total_response_time = 0
        self._average_response_time = 0

        if server_socket is not None:
            self._server_socket = server_socket
        else:
            self._server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self._server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self._server_socket.bind(("", port))
            self._server_socket.listen()

    def get_server_socket(self) -> socket.socket:
        return self._server_socket

    def is_healthy(self) -> bool:
        return Server._is_healthy

    def add_socket(self, sock: socket.socket) -> None:
        pass

    def failure_rate(self) -> float:
        return Server._failure_rate

    def increase_failure_rate_count(self) -> None:
        pass

    def success_rate(self) -> float:
        return Server._success_rate

    def increase_success_rate_count(self) -> None:
        pass

    def remove_socket(self) -> socket.socket:
        return socket.socket()

    def handle_data_communication(self) -> None:
        pass

    def __str__(self) -> str:
        return (
            f"Server{{serverName='{self._server_name}', serverID={self._server_id}, "
            f"port={self._port}, serverSocket={self._server_socket}}}"
        )

    def __repr__(self) -> str:
        return self.__str__()

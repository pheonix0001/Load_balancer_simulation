from __future__ import annotations

from typing import Optional

from load_balancer_simulation.servers.server import Server


class LinkedList:
    class Node:
        def __init__(self, server: Server):
            self._server = server
            self.next: Optional[LinkedList.Node] = None

        def get_server(self) -> Server:
            return self._server

        def get_next(self) -> Optional[LinkedList.Node]:
            return self.next

    def __init__(self):
        self._head: Optional[LinkedList.Node] = None

    def add(self, server: Server) -> None:
        current = self._head
        if current is None:
            self._head = LinkedList.Node(server)
        else:
            while current.next is not None:
                current = current.next
            current.next = LinkedList.Node(server)

    def get_head(self) -> Optional[LinkedList.Node]:
        return self._head

"""Entry point for the load balancer simulation."""

from __future__ import annotations

import socket
import time

from load_balancer_simulation.clients.client import Client
from load_balancer_simulation.clients.client_handler import ClientHandler
from load_balancer_simulation.lb.linked_list import LinkedList
from load_balancer_simulation.lb.load_balancers import LoadBalancers
from load_balancer_simulation.lb.property import Property
from load_balancer_simulation.servers.server_handler import ServerHandler


def main() -> None:
    property_ = Property({})
    server_list = LinkedList()

    for server in property_.prepare_servers():
        server_list.add(server)

    load_balancer = LoadBalancers(server_list, property_)
    load_balancer.start()
    time.sleep(0.2)  # allow LB to bind before connecting

    client = Client("a")
    handlers: list[ServerHandler] = []

    cur = server_list.get_head()
    while cur is not None:
        # Mirror Java: open a socket to the LB host/port when starting each handler
        lb_socket = socket.create_connection(
            (client.get_host(), client.get_load_balancer_port())
        )
        handler = ServerHandler(cur.get_server(), lb_socket)
        handlers.append(handler)
        handler.start()
        cur = cur.get_next()

    time.sleep(0.2)
    client_handler = ClientHandler(client)
    client_handler.start()
    client_handler.join()

    for handler in handlers:
        handler.stop()
        handler.join(timeout=2)
    load_balancer.stop()
    load_balancer.join(timeout=2)


if __name__ == "__main__":
    main()

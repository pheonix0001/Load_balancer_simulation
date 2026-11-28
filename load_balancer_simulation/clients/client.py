from dataclasses import dataclass


@dataclass(frozen=True)
class Client:
    client_name: str

    def get_host(self) -> str:
        return "localhost"

    def get_load_balancer_port(self) -> int:
        return 11000

from __future__ import annotations

from pathlib import Path

from load_balancer_simulation.servers.server import Server


class Property:
    def __init__(self, properties: dict | None = None):
        self._properties: dict[str, str] = dict(properties or {})
        self._load_props()

    def _load_props(self) -> None:
        candidates = [
            Path("application.properties"),
            Path("src/application.properties"),
            Path(__file__).resolve().parents[2] / "application.properties",
        ]
        path = next((p for p in candidates if p.is_file()), None)
        if path is None:
            raise RuntimeError("application.properties not found")

        with path.open() as f:
            for raw in f:
                line = raw.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                self._properties[key.strip()] = value.strip()
        print("Property Loaded!")

    def prepare_servers(self) -> list[Server]:
        return [
            Server(
                int(self._properties["server.one.id"]),
                self._properties["server.one.name"],
                int(self._properties["server.one.port"]),
            ),
            Server(
                int(self._properties["server.two.id"]),
                self._properties["server.two.name"],
                int(self._properties["server.two.port"]),
            ),
            Server(
                int(self._properties["server.three.id"]),
                self._properties["server.three.name"],
                int(self._properties["server.three.port"]),
            ),
        ]

    def get_server_err_log_file(self) -> str:
        if self._properties.get("server.rr.log") is not None:
            return str(self._properties.get("server.err.log"))
        return "Does Not Exist."

    def get_server_log_file(self) -> str:
        if self._properties.get("logs.server") is not None:
            return str(self._properties.get("logs.server"))
        return "Does Not Exist."

    def get_load_balancer_port(self) -> int:
        return int(self._properties["load.balancer.port"])

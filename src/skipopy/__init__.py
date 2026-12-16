from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional
from gutpy import is_blank
from flokspy import FloksRuntime

@dataclass(frozen=True)
class SkipoAppContract:
    id: str
    name: str
    version: str = "0.1.0"

    def is_valid(self) -> bool:
        return not is_blank(self.id) and not is_blank(self.name)

class LibraryCatalog:
    def __init__(self) -> None:
        self.layers = ["GutPY", "KrnlPY", "FrnlPY", "KloksPY", "FloksPY", "SkipoPY"]

    def count(self) -> int:
        return len(self.layers)

class ProviderRegistry:
    def __init__(self) -> None:
        self._providers: Dict[str, Dict[str, Any]] = {}

    def register(self, name: str, kind: str, config: Optional[Dict[str, Any]] = None) -> None:
        self._providers[name] = {"name": name, "kind": kind, "config": dict(config or {})}

    def get(self, name: str) -> Optional[Dict[str, Any]]:
        return self._providers.get(name)

class SkipoAgentRuntime:
    def __init__(self) -> None:
        self._tools: Dict[str, Callable[..., Any]] = {}
        self.traces: List[str] = []

    def register_tool(self, name: str, fn: Callable[..., Any]) -> None:
        self._tools[name] = fn

    def run_task(self, tool_name: str, *args: Any) -> Any:
        self.traces.append(f"call:{tool_name}")
        return self._tools[tool_name](*args)

class SkipoApp:
    def __init__(self, contract: SkipoAppContract, floks: Optional[FloksRuntime] = None) -> None:
        self.contract = contract
        self.floks = floks or FloksRuntime()
        self.libraries = LibraryCatalog()
        self.providers = ProviderRegistry()
        self.agent = SkipoAgentRuntime()

    def status(self) -> Dict[str, Any]:
        return {
            "app": self.contract.name,
            "valid": self.contract.is_valid(),
            "layers": self.libraries.count(),
            "panels": len(self.floks.ui.panels),
        }

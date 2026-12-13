"""Skipo application builder and composition engine for Python."""

from __future__ import annotations

from dataclasses import dataclass

from flokspy import ComponentRegistry
from frnlpy import StateStore
from klokspy import CapabilityRegistry
from krnlpy import KernelRegistry


@dataclass
class SkipoApp:
    name: str
    kernel: KernelRegistry
    store: StateStore
    capabilities: CapabilityRegistry
    components: ComponentRegistry


class ApplicationComposer:
    """Composes ULTRST-Armada Python libraries into a unified Skipo application."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.kernel = KernelRegistry()
        self.store = StateStore()
        self.capabilities = CapabilityRegistry(self.kernel)
        self.components = ComponentRegistry(self.store)

    def build(self) -> SkipoApp:
        return SkipoApp(
            name=self.name,
            kernel=self.kernel,
            store=self.store,
            capabilities=self.capabilities,
            components=self.components,
        )


__all__ = ["ApplicationComposer", "SkipoApp"]

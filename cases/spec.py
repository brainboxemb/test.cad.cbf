"""Model source and independent expectations, in millimeters."""

from dataclasses import dataclass

Point = tuple[float, float, float]


@dataclass(frozen=True)
class Case:
    """A model that must build, or be refused for a specified reason."""

    id: str
    description: str
    source: str
    volume: float | None = None
    bounds: tuple[Point, Point] | None = None
    probes: tuple[tuple[Point, bool], ...] = ()
    origin: str = "New extended case"
    error: str | None = None
    solids: int | None = None
    tolerance: float = 0.02

"""A model path and independent expectations, in millimeters."""

from dataclasses import dataclass
from pathlib import Path

Point = tuple[float, float, float]


@dataclass(frozen=True)
class Part:
    """Expected solid at one assembly placement, independent of export order."""

    name: str
    volume: float
    bounds: tuple[Point, Point]


@dataclass(frozen=True)
class NativeAssembly:
    """Expected native component definitions, placements and editable parameters.

    Each child is a component name and the number of occurrences. Two
    occurrences here mean an original at identity and a 180° Z rotation.
    Parameter entries give name, numeric value and unit.
    """

    root: str
    children: tuple[tuple[str, int], ...]
    parameters: tuple[tuple[str, float, str], ...]
    root_transform: tuple[tuple[float, ...], ...] = ((1,0,0,0),(0,1,0,0),(0,0,1,0))
    feature_counts: tuple[tuple[str,int], ...] = ()


@dataclass(frozen=True)
class Edit:
    """One native parameter change and the geometry expected afterwards."""

    name: str
    value: str
    volume: float
    bounds: tuple[Point, Point]
    probes: tuple[tuple[Point, bool], ...]
    solids: int = 1
    tolerance: float = 0.02
    operation: str = "parameter"
    parts: tuple[Part, ...] = ()


@dataclass(frozen=True)
class Case:
    """A model that must build, or be refused for a specified reason."""

    id: str
    description: str
    volume: float | None = None
    bounds: tuple[Point, Point] | None = None
    probes: tuple[tuple[Point, bool], ...] = ()
    origin: str = "New extended case"
    error: str | None = None
    solids: int | None = None
    tolerance: float = 0.02
    edits: tuple[Edit, ...] = ()
    history: str | None = None
    feature_steps: tuple[int | None, ...] = ()
    model_source: str | None = None
    parts: tuple[Part, ...] = ()
    native_assembly: NativeAssembly | None = None
    cylindrical_walls: tuple[tuple[float,float,float,float,float], ...] = ()

    @property
    def model_path(self) -> Path:
        """Return the checked-in model file, independent of the working directory."""
        return Path(__file__).resolve().parent / (self.model_source or self.id) / "model.py"

    @property
    def source(self) -> str:
        """Read the model for display only; never construct CAD code in a verifier."""
        return self.model_path.read_text(encoding="utf-8")

"""Domain registry. Adding a domain means adding one register() call."""
from dataclasses import dataclass

# Dimensions the scoring system (Phase 8) is allowed to weight.
DIMENSIONS = frozenset({
    "accuracy", "completion", "time_efficiency", "decision_quality",
    "prioritization", "communication", "consistency",
})


@dataclass(frozen=True)
class Domain:
    key: str
    name: str
    weights: dict[str, float]

    def __post_init__(self):
        unknown = set(self.weights) - DIMENSIONS
        if unknown:
            raise ValueError(f"{self.key}: unknown dimensions {sorted(unknown)}")
        if any(w < 0 for w in self.weights.values()):
            raise ValueError(f"{self.key}: weights cannot be negative")
        if abs(sum(self.weights.values()) - 1) > 1e-9:
            raise ValueError(f"{self.key}: weights must sum to 1")


_registry: dict[str, Domain] = {}


def register(domain: Domain) -> None:
    if domain.key in _registry:
        raise ValueError(f"duplicate domain: {domain.key}")
    _registry[domain.key] = domain


def all_domains() -> list[Domain]:
    return list(_registry.values())


# Starting weights are design choices, not validated measures.
register(Domain("sports", "Sports and athletics", {
    "time_efficiency": .35, "accuracy": .3, "decision_quality": .2, "consistency": .15}))
register(Domain("fitness", "Gym and fitness", {
    # No time_efficiency: speed must never drive physical intensity.
    "consistency": .5, "completion": .35, "accuracy": .15}))
register(Domain("placement", "College and placement preparation", {
    "accuracy": .35, "time_efficiency": .2, "communication": .25, "completion": .2}))
register(Domain("corporate", "Corporate professionals", {
    "prioritization": .3, "completion": .25, "accuracy": .2, "communication": .25}))
register(Domain("leadership", "Leadership and management", {
    "decision_quality": .4, "prioritization": .2, "communication": .3, "completion": .1}))

from dataclasses import dataclass

@dataclass(frozen=True)
class AIState:
    inventory: frozenset
    knowledge: frozenset
    discovered: frozenset
    power_on: bool
    door_unlocked: bool

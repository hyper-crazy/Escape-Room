from collections import deque
import heapq
from itertools import count
from ai_state import AIState
from room_data import ROOM


def successors(state):
    next_states = []

    # Desk
    if "note_time" not in state.inventory:
        next_states.append((
            "inspect_desk",
            AIState(
                state.inventory | {"note_time"},
                state.knowledge | {"note_time"},
                state.discovered,
                state.power_on,
                False
            ),
            1
        ))

    # Clock
    if "clock_time" not in state.knowledge:
        next_states.append((
            "inspect_clock",
            AIState(
                state.inventory,
                state.knowledge | {"clock_time"},
                state.discovered,
                state.power_on,
                False
            ),
            1
        ))

    # Bookshelf
    if "note_series" not in state.inventory:
        next_states.append((
            "inspect_bookshelf",
            AIState(
                state.inventory | {"note_series"},
                state.knowledge | {"note_series"},
                state.discovered,
                state.power_on,
                False
            ),
            1
        ))

    # Painting
    if "wall_safe" not in state.discovered:
        next_states.append((
            "inspect_painting",
            AIState(
                state.inventory,
                state.knowledge,
                state.discovered | {"wall_safe"},
                state.power_on,
                False
            ),
            1
        ))

    # Drawer
    if "drawer_safe" not in state.discovered:
        next_states.append((
            "inspect_drawer",
            AIState(
                state.inventory,
                state.knowledge,
                state.discovered | {"drawer_safe"},
                state.power_on,
                False
            ),
            1
        ))

    # Deductions
    for rule in ROOM["deductions"]:
        if rule["requires"].issubset(state.inventory | state.knowledge):
            if rule["produces"] not in state.knowledge:
                next_states.append((
                    f"deduce_{rule['produces']}",
                    AIState(
                        state.inventory,
                        state.knowledge | {rule["produces"]},
                        state.discovered,
                        state.power_on,
                        False
                    ),
                    2
                ))

    # Wall safe
    if "wall_safe" in state.discovered and "code_wall" in state.knowledge and "key_power" not in state.inventory:
        next_states.append((
            "open_wall_safe",
            AIState(
                state.inventory | {"key_power"},
                state.knowledge,
                state.discovered,
                state.power_on,
                False
            ),
            2
        ))

    # Control box
    if "key_power" in state.inventory and not state.power_on:
        next_states.append((
            "turn_on_power",
            AIState(
                state.inventory,
                state.knowledge,
                state.discovered,
                True,
                False
            ),
            1
        ))

    # Drawer safe
    if "drawer_safe" in state.discovered and "code_drawer" in state.knowledge and "key_exit" not in state.inventory:
        next_states.append((
            "open_drawer_safe",
            AIState(
                state.inventory | {"key_exit"},
                state.knowledge,
                state.discovered,
                state.power_on,
                False
            ),
            2
        ))

    # Door
    if "key_exit" in state.inventory and state.power_on and not state.door_unlocked:
        next_states.append((
            "unlock_door",
            AIState(
                state.inventory,
                state.knowledge,
                state.discovered,
                state.power_on,
                True
            ),
            1
        ))

    return next_states


def solve_bfs():
    start = AIState(frozenset(), frozenset(), frozenset(), False, False)
    frontier = deque([(start, [])])
    visited = set()

    while frontier:
        state, path = frontier.popleft()
        if state.door_unlocked:
            return path

        if state in visited:
            continue
        visited.add(state)

        for action, nxt, _ in successors(state):
            frontier.append((nxt, path + [action]))


def solve_dfs():
    start = AIState(frozenset(), frozenset(), frozenset(), False, False)
    stack = [(start, [])]
    visited = set()

    while stack:
        state, path = stack.pop()
        if state.door_unlocked:
            return path

        if state in visited:
            continue
        visited.add(state)

        for action, nxt, _ in successors(state):
            stack.append((nxt, path + [action]))


def solve_ucs():
    start = AIState(frozenset(), frozenset(), frozenset(), False, False)
    counter = count()
    frontier = [(0, next(counter), start, [])]
    visited = set()

    while frontier:
        cost, _, state, path = heapq.heappop(frontier)
        if state.door_unlocked:
            return path, cost

        if state in visited:
            continue
        visited.add(state)

        for action, nxt, step_cost in successors(state):
            heapq.heappush(
                frontier,
                (cost + step_cost, next(counter), nxt, path + [action])
            )

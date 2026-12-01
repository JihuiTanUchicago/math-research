"""Replayable strict lexicographic improvements determined by a known prefix."""
from functools import lru_cache
from incidence import transforms


@lru_cache(None)
def group():
    return tuple(transforms(3))


def improves(prefix, action):
    for dest, (src, rename) in enumerate(action[:len(prefix)]):
        if src >= len(prefix):
            return False
        image = rename[int(prefix[src])]
        original = int(prefix[dest])
        if image != original:
            return image < original
    return False


def prune(state):
    pending = []
    for leaf in state["pending"]:
        for index, action in enumerate(group()):
            if improves(leaf["prefix"], action):
                state.setdefault("incidence_skips", []).append({**leaf, "action": index})
                break
        else:
            pending.append(leaf)
    state["pending"] = pending

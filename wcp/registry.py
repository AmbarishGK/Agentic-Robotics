"""Name -> class/function registries. Plug-ins register themselves with a decorator.

    from wcp.registry import register
    @register("proposer", "my_proposer")
    class MyProposer: ...

Then use {"type": "my_proposer", ...} in a config file.
"""
_REGISTRIES = {"proposer": {}, "edit": {}, "verifier": {}, "rule": {}, "adapter": {}, "context": {}}


def register(kind, name):
    def deco(obj):
        reg = _REGISTRIES[kind]
        if name in reg:
            raise ValueError(f"{kind} '{name}' is already registered")
        reg[name] = obj
        return obj

    return deco


def get(kind, name):
    try:
        return _REGISTRIES[kind][name]
    except KeyError:
        known = ", ".join(sorted(_REGISTRIES[kind])) or "none"
        raise KeyError(f"unknown {kind} '{name}'. Known: {known}") from None


def build(kind, spec, **extra):
    """Build a plug-in from a config dict like {"type": "name", ...kwargs}."""
    spec = dict(spec)
    cls = get(kind, spec.pop("type"))
    return cls(**spec, **extra)


def names(kind):
    return sorted(_REGISTRIES[kind])

from .._lazy import lazy_exports

_EXPORTS = {"anime4k": ("aniworld.anime4k.anime4k", "anime4k")}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)

from .._lazy import lazy_exports

_EXPORTS = {"start_web_ui": ("aniworld.web.app", "start_web_ui")}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)

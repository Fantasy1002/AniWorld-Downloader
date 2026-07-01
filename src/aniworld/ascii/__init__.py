from .._lazy import lazy_exports

_EXPORTS = {
    "display_ascii_art": ("aniworld.ascii.ascii", "display_ascii_art"),
    "display_banner_art": ("aniworld.ascii.ascii", "display_banner_art"),
    "display_traceback_art": ("aniworld.ascii.ascii", "display_traceback_art"),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)

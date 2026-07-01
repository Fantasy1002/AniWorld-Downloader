from .._lazy import lazy_exports

_EXPORTS = {
    "get_skip_times": ("aniworld.aniskip.aniskip", "get_skip_times"),
    "build_mpv_flags": ("aniworld.aniskip.aniskip", "build_mpv_flags"),
    "get_all_seasons_by_query": ("aniworld.aniskip.jikan", "get_all_seasons_by_query"),
    "setup_aniskip": ("aniworld.aniskip.aniskip", "setup_aniskip"),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)

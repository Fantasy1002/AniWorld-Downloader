from ..._lazy import lazy_exports

_EXPORTS = {
    "ProviderData": ("aniworld.models.common.common", "ProviderData"),
    "check_downloaded": ("aniworld.models.common.common", "check_downloaded"),
    "clean_title": ("aniworld.models.common.common", "clean_title"),
    "download": ("aniworld.models.common.common", "download"),
    "download_hanime": ("aniworld.models.common.common", "download_hanime"),
    "syncplay": ("aniworld.models.common.common", "syncplay"),
    "watch": ("aniworld.models.common.common", "watch"),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)

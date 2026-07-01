from .._lazy import lazy_exports

_EXPORTS = {
    "playwright_get_page_url": (
        "aniworld.playwright.captcha",
        "playwright_get_page_url",
    ),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)

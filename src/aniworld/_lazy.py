from importlib import import_module
from typing import Any


def lazy_exports(namespace: dict[str, Any], exports: dict[str, tuple[str, str]]):
    module_name = namespace.get("__name__", "<module>")

    def __getattr__(name: str):
        try:
            module_path, attribute_name = exports[name]
        except KeyError as exc:
            raise AttributeError(
                f"module {module_name!r} has no attribute {name!r}"
            ) from exc

        value = getattr(import_module(module_path), attribute_name)
        namespace[name] = value
        return value

    def __dir__():
        return sorted(set(namespace) | set(exports))

    return list(exports), __getattr__, __dir__

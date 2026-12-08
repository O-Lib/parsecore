"""
MIT License

Copyright (c) 2026-Present O!Lib

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from __future__ import annotations

import copy

from parsecore.Rulesets.Mods.ModType import ModType

_MISSING = object()
# Instance attributes populated at runtime during ApplyToBeatmap, not user settings.
_RUNTIME_ATTRS = frozenset({"FirstObject"})


class Mod:
    """Something the player switches on to change how a beatmap plays."""

    Name: str = ""
    Acronym: str = ""
    Description: str = ""
    Type: ModType = ModType.Fun
    ScoreMultiplier: float = 1.0
    incompatibleMods: list[type] = []
    Ranked: bool = False

    @property
    def IncompatibleMods(self) -> list[type]:
        """Return the list of mod types incompatible with this mod.

        Returns:
            A list of incompatible mod classes.
        """
        return self.incompatibleMods

    def DeepClone(self) -> Mod:
        """Return a deep copy of this mod.

        Returns:
            A new Mod instance with identical attributes.
        """
        result = copy.deepcopy(self)
        return result

    def _non_default_settings(self) -> tuple[tuple[str, object], ...]:
        """Return sorted ``(name, value)`` pairs for settings differing from class defaults."""
        cls = type(self)
        items: list[tuple[str, object]] = []
        for key, value in self.__dict__.items():
            if key.startswith("_") or key in _RUNTIME_ATTRS:
                continue
            default = getattr(cls, key, _MISSING)
            if value != default:
                items.append((key, value))
        items.sort(key=lambda item: item[0])
        return tuple(items)

    def __eq__(self, other: object) -> bool:
        """Return whether two mods are the same type and have identical settings."""
        if not isinstance(other, Mod):
            return NotImplemented
        if type(self) is not type(other):
            return False
        keys = (self.__dict__.keys() | other.__dict__.keys()) - _RUNTIME_ATTRS
        for key in keys:
            if key.startswith("_"):
                continue
            if getattr(self, key, _MISSING) != getattr(other, key, _MISSING):
                return False
        return True

    def __hash__(self) -> int:
        """Return a hash consistent with equality."""
        return hash((type(self), self._non_default_settings()))

    def __repr__(self) -> str:
        """Return the mod's acronym."""
        return self.Acronym or type(self).__name__

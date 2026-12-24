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

from parsecore.Rulesets.Mods.Mod import Mod
from parsecore.Rulesets.Mods.ModAutoplay import ModAutoplay
from parsecore.Rulesets.Mods.ModType import ModType
from parsecore.Rulesets.Osu.Mods.OsuModRelax import OsuModRelax
from parsecore.Utils.Precision import Clamp
from parsecore.Utils.Vector2 import f32


class OsuModMagnetised(Mod):
    """No need to chase the circles - your cursor is a magnet!"""

    Name = "Magnetised"
    Acronym = "MG"
    Description = "No need to chase the circles - your cursor is a magnet!"
    Type = ModType.Fun
    ScoreMultiplier = 0.5
    attractionStrength: float = f32(0.5)

    @property
    def AttractionStrength(self) -> float:
        return self.attractionStrength

    @AttractionStrength.setter
    def AttractionStrength(self, value: float) -> None:
        clamped = Clamp(f32(value), f32(0.05), f32(1.0))
        rounded = round(clamped / f32(0.05)) * f32(0.05)

        self.attractionStrength = f32(rounded)

    @property
    def IncompatibleMods(self) -> list[type]:
        """Return the list of mod types incompatible with Magnetised."""
        from parsecore.Rulesets.Osu.Mods.OsuModAutopilot import OsuModAutopilot
        return [OsuModAutopilot, ModAutoplay, OsuModRelax]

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

from parsecore.Rulesets.Mods.ModWithVisibilityAdjustment import (
    ModWithVisibilityAdjustment,
)
from parsecore.Utils.Precision import Clamp
from parsecore.Utils.Vector2 import f32


class OsuModDeflate(ModWithVisibilityAdjustment):
    """Objects shrink as they approach."""

    Name = "Deflate"
    Acronym = "DF"
    Description = "Hit them at the right size!"
    startScale: float = f32(2.0)

    @property
    def StartScale(self) -> float:
        return self.startScale

    @StartScale.setter
    def StartScale(self, value: float) -> None:
        clamped = Clamp(f32(value), f32(1.0), f32(25.0))
        rounded = round(clamped / f32(0.1)) * f32(0.1)

        self.startScale = f32(rounded)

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

from dataclasses import dataclass

from parsecore.Beatmaps.ControlPoints.ControlPoint import ControlPoint
from parsecore.Utils.Precision import Clamp


@dataclass(slots=True)
class DifficultyControlPoint(ControlPoint):
    """Overrides slider velocity and tick generation from a point onward."""

    SliderVelocity: float = 1.0
    GenerateTicks: bool = True

    def __setattr__(self, name: str, value: object) -> None:
        if name == "SliderVelocity":
            value = Clamp(value, 0.1, 10.0)
        object.__setattr__(self, name, value)

    def IsRedundant(self, existing: ControlPoint | None) -> bool:
        """Return whether this point matches ``existing``.

        Args:
            existing: The point already in effect at this time.
        """
        return (
            isinstance(existing, DifficultyControlPoint)
            and self.GenerateTicks == existing.GenerateTicks
            and self.SliderVelocity == existing.SliderVelocity
        )

    def __eq__(self, value: object) -> bool:
        """Check equality with another difficulty control point.

        Args:
            value: The object to compare with.

        Returns:
            ``True`` if all difficulty properties and time match.
        """
        if not isinstance(value, DifficultyControlPoint):
            return NotImplemented
        return (
            ControlPoint.__eq__(self, value)
            and self.GenerateTicks == value.GenerateTicks
            and self.SliderVelocity == value.SliderVelocity
        )


DEFAULT = DifficultyControlPoint()

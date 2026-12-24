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

from enum import Enum
from typing import cast

from parsecore.Rulesets.Mods.IApplicableToHitObject import IApplicableToHitObject
from parsecore.Rulesets.Mods.ModHardRock import ModHardRock
from parsecore.Rulesets.Mods.ModMirror import ModMirror
from parsecore.Rulesets.Objects.HitObject import HitObject
from parsecore.Rulesets.Osu.Objects.OsuHitObject import OsuHitObject
from parsecore.Rulesets.Osu.Utils import OsuHitObjectGenerationUtils


class MirrorType(Enum):
    Horizontal = 0
    Vertical = 1
    Both = 2


class OsuModMirror(ModMirror, IApplicableToHitObject):
    Description = "Flip objects on the chosen axes."
    Reflection: MirrorType = MirrorType.Horizontal

    @property
    def IncompatibleMods(self) -> list[type]:
        return [ModHardRock]

    def ApplyToHitObject(self, hit_object: HitObject) -> None:
        osu_object = cast(OsuHitObject, hit_object)

        match self.Reflection:
            case MirrorType.Horizontal:
                OsuHitObjectGenerationUtils.ReflectHorizontallyAlongPlayfield(osu_object)
                return

            case MirrorType.Vertical:
                OsuHitObjectGenerationUtils.ReflectVerticallyAlongPlayfield(osu_object)
                return

            case MirrorType.Both:
                OsuHitObjectGenerationUtils.ReflectHorizontallyAlongPlayfield(osu_object)
                OsuHitObjectGenerationUtils.ReflectVerticallyAlongPlayfield(osu_object)
                return

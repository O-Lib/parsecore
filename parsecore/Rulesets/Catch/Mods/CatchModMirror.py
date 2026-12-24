"""
MIT License

Copyright (c) 2026 O!Lib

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
from typing import cast

from parsecore.Beatmaps.Beatmap import Beatmap
from parsecore.Rulesets.Catch.Objects.Banana import BananaShower, Banana
from parsecore.Rulesets.Catch.Objects.CatchHitObject import CatchHitObject
from parsecore.Rulesets.Catch.Objects.Fruit import Fruit
from parsecore.Rulesets.Catch.Objects.JuiceStream import JuiceStream
from parsecore.Rulesets.Catch.UI import CatchPlayfield
from parsecore.Rulesets.Mods.IApplicableToBeatmap import IApplicableToBeatmap
from parsecore.Rulesets.Mods.ModMirror import ModMirror
from parsecore.Rulesets.Objects.HitObject import HitObject
from parsecore.Rulesets.Objects.PathControlPoint import PathControlPoint
from parsecore.Rulesets.Objects.SliderPath import SliderPath
from parsecore.Utils.Vector2 import Vector2


class CatchModMirror(ModMirror, IApplicableToBeatmap):
    Description = "Fruits are flipped horizontally"

    def ApplyToBeatmap(self, beatmap: Beatmap) -> None:
        for hit_object in beatmap.HitObjects:
            _apply_to_hit_object(hit_object)


def _apply_to_hit_object(hit_object: HitObject) -> None:
    catch_obj = cast(CatchHitObject, hit_object)

    if isinstance(catch_obj, Fruit):
        fruit = catch_obj
        _mirror_effective_x(fruit)
        return

    elif isinstance(catch_obj, JuiceStream):
        juice_stream = catch_obj
        _mirror_effective_x(juice_stream)
        _mirror_juice_stream_path(juice_stream)
        return

    elif isinstance(catch_obj, BananaShower):
        banana_shower = catch_obj
        _mirror_banana_shower(banana_shower)
        return


def _mirror_effective_x(catch_hit_object: CatchHitObject) -> None:
    catch_hit_object.OriginalX = CatchPlayfield.WIDTH - catch_hit_object.OriginalX
    catch_hit_object.XOffset = -catch_hit_object.XOffset

    for nested in cast(list[CatchHitObject], catch_hit_object.NestedHitObjects):
        nested.OriginalX = CatchPlayfield.WIDTH - nested.OriginalX
        nested.XOffset = -nested.XOffset


def _mirror_juice_stream_path(juice_stream: JuiceStream) -> None:
    control_points = [PathControlPoint(p.Position, p.Type) for p in juice_stream.Path.ControlPoints]

    for point in control_points:
        point.Position = Vector2(-point.Position.X, point.Position.Y)

    juice_stream.Path = SliderPath(control_points, juice_stream.Path.ExpectedDistance)


def _mirror_banana_shower(banana_shower: BananaShower) -> None:
    for banana in banana_shower.NestedHitObjects:
        if isinstance(banana, Banana):
            banana.XOffset = CatchPlayfield.WIDTH - banana.XOffset

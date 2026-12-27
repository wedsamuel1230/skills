"""Independent Gerber/Excellon fixture parser and package checker (V5-12).

Parses a documented simple RS-274X/Excellon subset for offline fixtures.
It is not a substitute for a full CAM viewer/DFM run on a real export.
"""
from __future__ import annotations

import re

GERBER_FILE_FUNC = re.compile(r"%TF\.FileFunction,([^*]+)\*%")
GERBER_COORD = re.compile(r"X(-?\d+(?:\.\d+)?)Y(-?\d+(?:\.\d+)?)D0?([123])\*")
DRILL_TOOL = re.compile(r"^(T\d+)C([0-9.]+)", re.M)
DRILL_HOLE = re.compile(r"^X(-?\d+(?:\.\d+)?)Y(-?\d+(?:\.\d+)?)", re.M)


def parse_gerber(text: str) -> dict:
    layers = [m.strip() for m in GERBER_FILE_FUNC.findall(text)]
    coords: list[tuple[float, float]] = []
    current = None
    segments: list[tuple[tuple[float, float], tuple[float, float]]] = []
    flashes: list[tuple[float, float]] = []
    for m in GERBER_COORD.finditer(text):
        x, y, d = float(m.group(1)), float(m.group(2)), m.group(3)
        if d == "2" or current is None:
            current = (x, y)
            coords.append((x, y))
        elif d == "3":
            flashes.append((x, y))
            coords.append((x, y))
        else:
            nxt = (x, y)
            segments.append((current, nxt))
            coords.append(nxt)
            current = nxt
    return {"layers": layers, "coords": coords, "segments": segments, "flashes": flashes}


def parse_drill(text: str) -> dict:
    tools = [{"tool": t, "diameter_mm": float(d)} for t, d in DRILL_TOOL.findall(text)]
    holes = [(float(x), float(y)) for x, y in DRILL_HOLE.findall(text)]
    return {"tools": tools, "holes": holes, "count": len(holes)}


def outline_is_closed(segments: list[tuple[tuple[float, float], tuple[float, float]]]) -> bool:
    if len(segments) < 3:
        return False
    graph: dict[tuple[float, float], list[tuple[float, float]]] = {}
    for a, b in segments:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    return all(len(v) == 2 for v in graph.values()) and len(graph) == len(segments)


def point_in_rect(pt, rect) -> bool:
    x, y = pt
    return rect["x0"] <= x <= rect["x1"] and rect["y0"] <= y <= rect["y1"]


def segment_intersects_rect(a, b, rect) -> bool:
    # Liang-Barsky: catches a segment crossing the keepout with both endpoints outside.
    x1, y1 = a
    x2, y2 = b
    dx, dy = x2 - x1, y2 - y1
    p = [-dx, dx, -dy, dy]
    q = [x1 - rect["x0"], rect["x1"] - x1, y1 - rect["y0"], rect["y1"] - y1]
    u1, u2 = 0.0, 1.0
    for pi, qi in zip(p, q):
        if pi == 0:
            if qi < 0:
                return False
        else:
            t = qi / pi
            if pi < 0:
                u1 = max(u1, t)
            else:
                u2 = min(u2, t)
    return u1 <= u2

"""Native workspace and dialog colors. Brightness and color scheme are independent."""
from typing import NamedTuple

from PySide6.QtCore import QSettings


class Colors(NamedTuple):
    canvas: str
    panel: str
    text: str
    muted: str
    border: str
    hover: str
    selected: str
    icon: str
    accent: str
    on_accent: str


def color_scheme():
    return "warm" if QSettings().value("appearance/colorScheme") == "warm" else "cool"


def colors(scheme, theme):
    if scheme == "cool":
        if theme == "dark":
            return Colors("#171d27", "#111722", "#e4ebf6", "#9faec5", "#2e394b",
                          "#263347", "#243e65", "#b2c2d9", "#93bcff", "#10213b")
        return Colors("#ffffff", "#f6f9fe", "#1d293d", "#62748e", "#e0e8f3",
                      "#edf3fc", "#e0ecff", "#516785", "#265ecb", "#ffffff")
    if theme == "dark":
        return Colors("#20201e", "#181816", "#efefeb", "#9b9b93", "#333330",
                      "#30302c", "#393933", "#c5c5c0", "#e8e8e1", "#20201e")
    return Colors("#ffffff", "#f5f5f2", "#272724", "#83837b", "#e7e7e2",
                  "#ebebe6", "#e6e6df", "#66665f", "#292925", "#ffffff")


def dialog_colors(theme):
    scheme = color_scheme()
    c = colors(scheme, theme)
    if scheme == "cool":
        return c.canvas, c.panel, c.text, c.muted, c.border, c.hover, c.accent, c.on_accent
    if theme == "dark":
        return ("#252522", "#20201e", "#e8e8e1", "#a1a197", "#41413a", "#33332e", c.accent, c.on_accent)
    return ("#ffffff", "#f8f8f5", "#2d2d29", "#85857b", "#e5e5de", "#eeeee9", c.accent, c.on_accent)

"""Little Island. A square garden on concrete tulips over the Hudson.

Local x runs along the gangways toward Manhattan, y upriver. Heights are above
the river. Lidar supplies the hills, paths and gangways, and the city shoreline
supplies the scalloped edge.
"""
from math import atan2, cos, hypot, pi, sin, tau
import mapbox_earcut as earcut
import numpy as np
import shapely as sh
from art import glass, lit, metal, pavers, pavement, water, window

CONCRETE = "d9d6ce"
PALE = "e6e3db"
SOFFIT = "a9a7a1"
PATH = pavement("dcc79e")
STAIR = "a88f6b"
PLAZA = pavers("dccdb0")
LAWNS = "8dbb62"
BEDS = ("8ba257", "a3a35c", "779a52", "b19a60")
RUST = "9b573a"
DARKRUST = "7d452f"
TIMBER = ("b5ada0", "a79f92")
SEAT = "bdb6a8"
RISER = "d8c795"
STAGE = "cbc8c0"
DECK = ("a39a93", "978e87")
STEEL = metal("9aa3a6")
RIVER = water("2f83b0")

FLOOR = 5.28            # plaza
LOW = 4.0               # stage and river deck
RIM = 7.8               # top of the amphitheatre
PITCH = 17.1            # repeat of the edge tulips, two pairs of pentagons

# Edge tulips, each from one notch in the surveyed shoreline to the next.
POTS = [
    [(48.1, -9.2), (48.9, -9.5), (49.7, -6.6), (49, -4.3), (48, -4.4)],
    [(48, -4.4), (48.1, -3.6), (48.9, -3.5), (49.3, 0.7), (47.2, 4.9)],
    [(47.2, 4.9), (48.7, 7), (48, 7.4), (48.2, 8.1), (49, 8), (49.3, 11), (48.5, 12.9), (47.9, 12.9)],
    [(47.9, 12.9), (48.7, 13.5), (49.5, 17.5), (48, 21.8), (47.3, 21.3), (47.1, 21.8)],
    [(47.1, 21.8), (48.1, 22.4), (48.8, 24.3), (48, 24.8), (48.3, 25.3)],
    [(48.3, 25.3), (49.3, 25), (49.7, 28.2), (48.8, 30.4), (48.1, 30.2)],
    [(48.1, 30.2), (49.6, 35), (48.4, 39), (47.2, 38.6)],
    [(47.2, 38.6), (49.1, 41.5), (47.9, 41.9), (48.2, 42.7)],
    [(48.2, 42.7), (49, 42.2), (49.9, 45.5), (49.1, 48.7), (47.9, 48.7), (47.4, 47.7)],
    [(47.4, 47.7), (46.6, 47.9), (46.9, 48.9), (43.1, 49.4), (39, 47.9), (39.5, 47.1)],
    [(39.5, 47.1), (38.9, 46.7), (38.3, 47.7), (36.2, 48.5), (35.7, 47.4), (35.1, 47.6)],
    [(35.1, 47.6), (35.7, 49.2), (32.6, 49.7), (30.3, 48.7), (30.7, 47.8)],
    [(30.7, 47.8), (30.2, 47.6), (29.9, 48.6), (25.8, 49.2), (21.9, 47.9), (22.6, 46.6), (21.9, 46.3)],
    [(21.9, 46.3), (21.1, 47.9), (19, 48.6), (18.7, 47.6), (18.3, 47.9)],
    [(18.3, 47.9), (18.4, 48.8), (15.8, 49.6), (13.3, 48.7), (14.5, 47.7)],
    [(4.6, 46.4), (3.7, 47.9), (2, 48.6), (1.5, 47.8)],
    [(1.5, 47.8), (0.9, 48), (1.1, 48.9), (-2, 49.5), (-3.9, 48.7), (-4.1, 47.9)],
    [(-4.1, 47.9), (-4.7, 48.6), (-8.7, 49.5), (-12.7, 48), (-12.3, 47.2), (-12.9, 46.7)],
    [(-12.9, 46.7), (-13.8, 48), (-15.5, 48.7), (-16, 47.8)],
    [(-16, 47.8), (-16.3, 49), (-19.2, 49.5), (-21.4, 48.7), (-21, 47.8)],
    [(-21, 47.8), (-22, 48.9), (-25.9, 49.6), (-30.1, 48.3), (-29.5, 47.3)],
    [(-29.5, 47.3), (-30, 46.5), (-30.8, 47.7), (-32.6, 48.4), (-33.2, 47.4)],
    [(-33.2, 47.4), (-33.8, 47.9), (-33.5, 49.1), (-36.4, 49.7), (-38.6, 49.2), (-38.2, 48.1)],
    [(-38.2, 48.1), (-38.9, 47.8), (-39.3, 48.9), (-43.5, 49.7), (-48.4, 49.1), (-48.4, 45.1), (-47.3, 44.8)],
    [(-47.3, 44.8), (-47.5, 44.1), (-48.5, 44.4), (-49.1, 41.6), (-48.3, 39.1), (-47.4, 39.5)],
    [(-47.4, 39.5), (-47.1, 38.6), (-48, 38.3), (-49.8, 35.4), (-48.8, 32.9)],
    [(-49.4, 3.6), (-50.1, 0.3), (-47.8, -3.9), (-47, -3.5)],
    [(-47, -3.5), (-46.6, -4.2), (-47.5, -4.6), (-49.3, -9.9), (-48, -13.4)],
    [(-48, -13.4), (-48.9, -16.9), (-47.7, -21.4), (-46.8, -21)],
    [(-46.8, -21), (-48.5, -23.9), (-47.6, -24.2)],
    [(-47.6, -24.2), (-47.8, -24.7), (-48.7, -24.6), (-49.4, -27.5), (-48.5, -29.9), (-47.7, -29.5)],
    [(-47.7, -29.5), (-49, -34.1), (-47.9, -38.5), (-46.8, -38.1)],
    [(-46.8, -38.1), (-48.5, -41), (-47.4, -41.6)],
    [(-47.4, -41.6), (-47.6, -42.3), (-48.6, -42), (-49.1, -44.9), (-48.4, -48.5), (-46.9, -48.6), (-46.7, -47.4)],
    [(-46.7, -47.4), (-46.2, -48.2), (-42.7, -48.8), (-38.6, -47.6), (-39.1, -46.5), (-38.6, -46.3)],
    [(-38.6, -46.3), (-38, -47.7), (-36, -48.4), (-35.6, -47.4), (-35, -47.9)],
    [(-35, -47.9), (-35.4, -48.9), (-32, -49.4), (-29.9, -48.4), (-30.4, -47.2)],
    [(-30.4, -47.2), (-29.6, -48.1), (-25.4, -48.6), (-21.8, -47.4), (-22.3, -46.4)],
    [(-22.3, -46.4), (-21.7, -46.2), (-21.1, -47.4), (-19.2, -48.2), (-18.7, -47.1), (-17.8, -47.4)],
    [(-17.8, -47.4), (-17.9, -48.6), (-15.1, -49.2), (-12.7, -48.2), (-13.2, -47.3), (-12.6, -47.1)],
    [(-12.6, -47.1), (-12.1, -48.6), (-8.1, -49.2), (-4.1, -47.7), (-4.6, -46.7)],
    [(-4.6, -46.7), (-4.1, -46.4), (-1.9, -48.4), (-1, -47.5)],
    [(-1, -47.5), (-1.2, -49), (1.7, -49.6), (4.2, -48.7), (3.1, -46.9)],
    [(3.1, -46.9), (4.7, -47.9), (5, -48.5), (8.8, -49.2), (13, -47.7), (12.5, -46.7)],
    [(13, -46.5), (13.7, -47.8), (15.6, -48.6), (16, -47.4)],
    [(16, -47.4), (16.6, -47.7), (16.4, -48.8), (19, -49.4), (21.7, -48.6), (21.2, -47.6), (21.9, -47.4)],
    [(21.9, -47.4), (22.4, -48.4), (26.2, -49.2), (30.3, -47.9), (29.7, -46.7), (30.4, -46.5)],
    [(30.4, -46.5), (31, -47.7), (33, -48.5), (33.3, -47.4)],
    [(33.3, -47.4), (34, -47.6), (33.6, -48.8), (36.8, -49.4), (38.9, -48.5), (38.5, -47.3), (39.3, -47.3)],
    [(39.3, -47.3), (39.6, -48.9), (43.4, -49.4), (48.8, -48.8), (48.7, -44.8), (47.6, -44.6)],
    [(47.6, -44.6), (47.7, -43.6), (48.8, -43.8), (49.4, -40.8), (48.5, -38.6), (47.4, -38.9), (47.4, -38.2)],
    [(47.4, -38.2), (48.6, -37.9), (49.3, -34.3), (47.9, -30.1), (47, -30.3)],
    [(47, -30.3), (48.2, -29.4), (48.9, -27.4), (47.9, -27.2)],
    [(47.9, -27.2), (48, -26.3), (49.1, -26.5), (50.7, -16.5), (49.5, -16.4), (49.6, -15.6)],
    [(49.6, -15.6), (50.7, -15.6), (48.1, -9.2)],
]

# Lidar ground in decimetres on a 4 m grid, west and north hills first, then the southeast hill.
HILLS = [
    [172, 178, 180, 184, 188, 183, 173, 166, 161, 152, 139, 127, 116, 104, 87, 71, 61, 57, 55, 56, 57, 58, 59, 60, 61, 61, 62],
    [182, 187, 189, 189, 187, 188, 179, 172, 165, 155, 136, 128, 118, 112, 82, 65, 59, 56, 53, 57, 59, 60, 61, 62, 62, 63, 63],
    [184, 190, 189, 194, 192, 189, 186, 181, 169, 154, 143, 132, 128, 124, 101, 62, 53, 54, 56, 61, 62, 63, 63, 64, 64, 64, 64],
    [184, 189, 194, 195, 190, 190, 187, 182, 175, 158, 138, 132, 130, 126, 116, 86, 60, 52, 59, 64, 65, 65, 65, 65, 65, 66, 63],
    [178, 183, 192, 192, 190, 189, 187, 181, 179, 152, 136, 136, 132, 125, 122, 107, 78, 49, 60, 66, 66, 67, 67, 61, 61, 58, 58],
    [169, 173, 175, 170, 174, 179, 181, 180, 141, 139, 138, 132, 128, 121, 118, 112, 102, 50, 56, 64, 62, 62, 60, 60, 55, 58, 57],
    [161, 163, 166, 170, 173, 174, 177, 163, 143, 141, 135, 125, 121, 118, 114, 104, 97, 80, 58, 57, 56, 57, 57, 52, 52, 52, 57],
    [155, 155, 163, 171, 173, 176, 153, 146, 145, 139, 128, 118, 114, 115, 103, 96, 88, 67, 54, 53, 52, 52, 52, 51, 52, 54, 53],
    [137, 149, 162, 161, 162, 156, 152, 146, 136, 123, 114, 112, 113, 108, 95, 81, 73, 56, 50, 49, 49, 49, 51, 51, 51, 54, 54],
    [116, 118, 120, 136, 153, 145, 131, 128, 115, 108, 109, 107, 103, 96, 85, 75, 66, 54, 49, 48, 48, 49, 50, 50, 53, 53, 53],
    [112, 101, 91, 93, 104, 111, 112, 107, 105, 101, 96, 94, 91, 85, 79, 70, 59, 50, 48, 48, 48, 48, 48, 49, 50, 50, 50],
    [95, 94, 90, 91, 93, 97, 101, 101, 96, 89, 84, 81, 81, 78, 71, 63, 54, 51, 49, 48, 48, 48, 48, 49, 48, 49, 49],
    [88, 87, 88, 86, 86, 90, 96, 90, 79, 74, 71, 70, 71, 69, 64, 59, 54, 52, 51, 51, 50, 50, 49, 49, 49, 49, 49],
    [86, 84, 81, 81, 81, 80, 78, 77, 77, 77, 75, 70, 68, 65, 62, 58, 54, 53, 52, 52, 52, 52, 51, 50, 50, 49, 49],
    [84, 80, 78, 77, 77, 77, 78, 78, 82, 84, 79, 70, 66, 63, 59, 56, 54, 54, 53, 53, 53, 53, 52, 52, 52, 51, 51],
    [80, 78, 78, 63, 77, 77, 78, 78, 78, 83, 79, 67, 64, 61, 57, 55, 54, 54, 54, 53, 53, 53, 53, 53, 53, 53, 52],
    [58, 53, 54, 56, 77, 78, 78, 78, 78, 81, 79, 65, 63, 60, 58, 55, 54, 53, 54, 54, 54, 54, 53, 53, 53, 53, 53],
    [57, 55, 54, 63, 77, 78, 78, 78, 78, 79, 79, 67, 61, 60, 57, 54, 53, 53, 53, 53, 53, 53, 54, 54, 54, 53, 53],
    [59, 51, 44, 52, 75, 78, 79, 78, 78, 79, 80, 72, 64, 59, 54, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 54, 54],
    [56, 53, 52, 55, 70, 76, 78, 78, 77, 81, 80, 70, 65, 56, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 39],
    [80, 80, 80, 79, 72, 75, 77, 79, 81, 87, 78, 69, 61, 54, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 53, 38],
    [84, 84, 86, 86, 82, 80, 79, 84, 94, 96, 86, 66, 58, 53, 53, 54, 55, 55, 55, 54, 52, 52, 52, 52, 52, 52, 24],
    [85, 88, 90, 96, 92, 87, 88, 90, 97, 99, 99, 87, 67, 53, 54, 54, 53, 52, 52, 51, 51, 52, 52, 52, 52, 39, 24],
    [105, 104, 111, 109, 107, 97, 92, 94, 103, 102, 103, 89, 49, 53, 56, 53, 52, 51, 51, 51, 51, 50, 50, 50, 51, 38, 24],
    [113, 117, 117, 116, 113, 111, 108, 106, 110, 108, 100, 87, 65, 62, 54, 51, 51, 50, 50, 50, 50, 50, 50, 50, 38, 37, 24],
    [118, 119, 118, 115, 114, 112, 114, 111, 114, 109, 96, 77, 58, 54, 52, 51, 51, 51, 51, 51, 50, 50, 50, 50, 38, 24, 24],
    [119, 118, 115, 110, 109, 108, 107, 106, 108, 102, 90, 72, 59, 54, 52, 51, 50, 50, 50, 50, 50, 50, 50, 50, 38, 24, 24],
]
EAST = [
    [56, 56, 57, 60, 66, 73, 82, 87, 91, 92, 93],
    [57, 57, 56, 61, 68, 75, 83, 87, 92, 93, 94],
    [58, 58, 60, 64, 71, 78, 86, 92, 95, 94, 95],
    [62, 61, 63, 65, 71, 78, 89, 96, 98, 98, 98],
    [66, 65, 65, 66, 72, 76, 92, 98, 101, 99, 100],
    [70, 71, 71, 77, 78, 90, 97, 106, 107, 103, 103],
    [75, 77, 80, 90, 97, 106, 110, 116, 116, 108, 108],
    [79, 87, 91, 100, 98, 116, 120, 118, 115, 115, 114],
    [61, 60, 63, 110, 122, 126, 130, 125, 115, 115, 116],
    [53, 55, 49, 110, 122, 119, 134, 128, 115, 116, 116],
    [70, 76, 70, 98, 108, 120, 126, 124, 113, 114, 116],
    [54, 54, 65, 63, 92, 114, 107, 109, 108, 109, 112],
    [54, 55, 56, 57, 76, 95, 102, 105, 103, 103, 106],
    [54, 54, 55, 58, 60, 79, 96, 98, 95, 97, 99],
    [53, 53, 54, 62, 66, 85, 89, 91, 93, 89, 91],
    [51, 51, 51, 56, 65, 78, 85, 83, 82, 83, 86],
    [51, 51, 50, 52, 61, 69, 75, 82, 79, 83, 82],
    [48, 48, 50, 52, 57, 65, 71, 75, 77, 74, 74],
    [53, 50, 52, 55, 59, 64, 67, 67, 67, 64, 66],
    [52, 52, 54, 55, 59, 62, 60, 58, 57, 55, 62],
    [53, 52, 52, 52, 60, 60, 52, 55, 58, 62, 62],
    [53, 52, 52, 52, 55, 51, 55, 55, 66, 63, 63],
    [54, 53, 52, 52, 52, 56, 57, 62, 75, 68, 65],
    [55, 57, 53, 53, 52, 54, 65, 73, 79, 73, 72],
    [53, 56, 55, 54, 55, 59, 70, 76, 81, 80, 80],
    [50, 50, 49, 53, 60, 67, 70, 79, 81, 82, 83],
    [48, 47, 45, 48, 57, 65, 71, 76, 80, 81, 82],
]

# Width and centreline of the paved paths, read from lidar return intensity.
PATHS = [
    (2.5, [(10.3, 6.8), (6.3, 7.7), (3.6, 10.7), (1.3, 14.3), (-1.8, 16.2), (-5.2, 15.3), (-6.8, 12.0), (-5.8, 7.8), (-4.9, 3.2), (-6.4, -1.3), (-10.2, -3.2), (-15.3, -2.3), (-20.3, -0.9), (-25.8, 0.5), (-29.5, 0.3), (-33.7, -0.9), (-38.7, -3.0), (-42.3, -6.2), (-41.3, -8.7), (-37.7, -7.8), (-33.7, -5.5), (-30.3, -5.2), (-26.2, -7.3), (-21.2, -11.5), (-16.8, -14.8), (-12.0, -18.0), (-7.0, -20.5), (-2.8, -23.0), (-0.3, -27.2), (1.0, -32.2), (0.6, -37.2), (-1.3, -41.5), (-5.3, -42.8), (-9.0, -40.7), (-11.5, -35.7), (-12.5, -31.3), (-15.3, -27.2), (-19.5, -23.0), (-24.5, -19.7), (-29.5, -17.0), (-34.5, -16.0), (-39.5, -17.2), (-43.2, -20.1), (-43.8, -25.1), (-41.2, -28.4), (-36.2, -29.3), (-29.5, -28.5), (-25.8, -30.2), (-23.7, -34.0), (-24.0, -38.8), (-27.3, -42.5), (-32.0, -41.7), (-37.0, -38.8)]),
    (2.9, [(-25.8, 1.0), (-22.4, 5.3), (-19.3, 9.9), (-17.7, 15.3), (-17.8, 22.0), (-19.5, 27.0), (-22.0, 30.3), (-25.3, 33.7), (-29.5, 35.8)]),
    (2.4, [(-29.5, 35.8), (-30.2, 37.7), (-27.0, 38.5), (-22.8, 37.2), (-19.5, 33.2), (-17.0, 31.6), (-14.7, 33.2), (-14.1, 35.2), (-15.5, 37.7), (-19.5, 39.9), (-23.7, 43.2), (-28.7, 43.7), (-33.7, 43.3), (-38.7, 44.5), (-42.8, 46.2), (-46.6, 46.8)]),
    (2.2, [(20.1, 1.0), (25.1, 1.8), (24.3, 6.2), (27.2, 10.1), (33.0, 13.7), (38.8, 16.2), (43.4, 16.0), (45.2, 12.8), (43.0, 9.3), (38.0, 7.7), (34.0, 7.7), (32.0, 5.5), (34.2, 3.7), (38.8, 4.7), (43.8, 4.9), (46.3, 2.4), (44.8, -0.5), (38.8, -0.5), (35.3, -1.5), (34.5, -4.0), (37.6, -5.7), (42.2, -5.1), (45.0, -7.2), (45.9, -12.2), (45.7, -18.0), (46.2, -23.0)]),
]
STAIRS = [
    (1.9, [(-17.8, 26.0), (-14.1, 27.8), (-9.9, 29.7), (-5.3, 32.0), (0.7, 34.2)]),
    (1.8, [(0.7, -32.3), (4.8, -31.0), (8.2, -27.3), (9.7, -23.0), (13.4, -19.2), (19.2, -20.9)]),
    (1.7, [(18.0, -36.2), (23.0, -30.1), (27.2, -26.8), (33.8, -25.5), (38.8, -26.3), (42.6, -23.0)]),
    (1.6, [(-34.0, -16.3), (-30.2, -21.3), (-26.8, -25.1), (-23.5, -27.3), (-20.3, -31.3), (-12.0, -33.4)]),
]
LAWN = [(0.5, 31.3), (1.3, 25.3), (4.2, 20.3), (9.7, 14.5), (10.2, 8.7), (10.9, 2.0), (11.8, -4.7), (16.8, -17.2), (8.0, -18.0), (4.2, -29.7), (1.8, -28.8), (-1.2, -22.2), (-7.0, -18.4), (-12.8, -16.3), (-13.7, -7.2), (-15.3, -1.3), (-13.7, 7.0), (-11.6, 17.0), (-10.3, 23.7), (-8.7, 27.8)]
GLADE = [(21.8, -36.3), (29.7, -35.5), (33.8, -35.7), (39.7, -33.8), (41.8, -36.3), (40.5, -41.3), (33.8, -44.7), (29.7, -47.2), (25.5, -44.7), (21.8, -40.5)]

# Trees found in the lidar: x, y, height.
TREES = [
    (-46.2, -46.8, 14.9), (15.8, 38.8, 11.9), (-36.8, -24.8, 11.7), (45.8, -39.8, 11.3), (44.8, -42.2, 10.6), (-7.2, -34.8, 10.6), (-46.2, 34.2, 10.2),
    (-8.2, -21.2, 9.8), (-34.8, -20.2, 9.8), (31.8, -32.8, 9.6), (-36.8, -42.8, 9.3), (-9.8, -23.8, 9.3), (41.2, -18.8, 9.3), (9.2, -37.2, 9),
    (45.2, -28.2, 9), (38.2, -15.2, 9), (9.8, -45.2, 8.9), (40.8, -15.8, 8.9), (-14.8, 9.2, 8.9), (-13.2, 16.2, 8.8), (35.8, -31.8, 8.7),
    (33.8, -30.8, 8.7), (-3.8, -31.2, 8.5), (-17.8, 35.2, 8.4), (-40.2, -40.8, 8.3), (36.8, -3.8, 8.3), (-47.8, -27.8, 8.1), (45.8, 18.8, 8.1),
    (6.2, -45.8, 8), (-38.2, -34.8, 7.8), (-46.8, -24.8, 7.7), (40.8, -44.2, 7.6), (-43.8, -7.2, 7.6), (-43.2, -0.2, 7.6), (35.2, -17.2, 7.5),
    (36.2, 6.8, 7.5), (27.2, -6.2, 7.4), (39.8, 11.2, 7.4), (-43.2, -47.8, 7.3), (7.8, -39.8, 7.3), (12.2, -46.8, 7.2), (41.8, 12.2, 7.2),
    (0.8, -45.2, 7.1), (-27.8, -12.2, 7.1), (45.2, 29.8, 7.1), (24.8, -6.2, 6.8), (23.8, -47.2, 6.7), (-13.2, -41.2, 6.7), (-11.2, -40.2, 6.6),
    (-27.2, -38.8, 6.6), (-18.2, 3.2, 6.4), (-12.8, 22.8, 6.4), (23.8, -0.8, 6.3), (-12.2, 24.8, 6.3), (-18.8, -7.2, 6.2), (2.8, 42.2, 6.1),
    (23.4, -33.2, 6), (-42.2, -32.2, 5.9), (-18.2, -18.8, 5.8), (44.8, 6.8, 5.7), (14.2, -36.2, 5.6), (-9.8, 45.8, 5.6), (-44.2, 41.8, 5.5),
    (28.8, -31.8, 5.4), (33.2, -10.2, 5.3), (31.8, -8.2, 5.3), (43.8, 37.8, 5.3), (-9.8, -44.8, 5.2), (-41.8, -14.8, 5.2), (-1.2, 45.2, 5.2),
    (-12.8, 44.2, 5.1), (-35.8, 47.2, 5.1), (-34.8, -31.8, 5), (45.2, 33.2, 5), (-7.2, 46.2, 5), (16.2, -21.2, 4.9), (-17.2, -36.2, 4.8),
    (-24.2, -46.8, 4.7), (34.8, -45.2, 4.7), (1.2, 45.8, 4.7), (27.8, 46.8, 4.7), (3.8, -34.2, 4.6), (-35.8, 40.2, 4.6), (38.8, 42.2, 4.6),
    (44.8, 46.2, 4.6), (7.8, -20.8, 4.4), (24.8, 46.2, 4.4), (-22.8, -29.2, 4.3), (20.8, 45.2, 4.3), (-34.8, -13.2, 4.2), (-32.2, -7.8, 4.1),
    (-16.8, 42.8, 4.1), (-24.2, -26.8, 4), (-26.8, 47.2, 4), (12.2, -28.8, 3.8), (34.2, -21.2, 3.8), (45.8, 23.2, 3.8), (-32.2, 46.2, 3.8),
    (-27.2, -44.2, 3.7), (-32.2, -13.8, 3.6), (-2.8, -39.8, 3.5), (-23.8, 46.2, 3.5), (45.8, -2.8, 3.2), (34.8, 41.2, 2.4),
]

PLAZA_RING = [(5, 46.4), (4.8, 45), (.5, 31), (1.8, 25), (4.3, 20), (8.8, 15.3), (10, 10), (10.7, 3.6), (12, -4.8),
              (16.5, -14.8), (20, -21.4), (20.4, -26.5), (16.3, -31.4), (15.5, -37.3), (13.6, -41), (13.8, -45.6),
              (20, -46), (21.4, -41), (21, -36), (22.3, -31), (28.8, -25), (29.2, -12.3), (28, -10.6), (21.3, -3),
              (20, -.6), (23, 6.9), (26.3, 11), (33, 15.3), (42, 20.2), (43.4, 29.4), (39.6, 37.7), (33, 41.6),
              (23, 42.3), (20, 35.3), (16.3, 34), (12.5, 37), (12.2, 46.8)]
EAST_SIDE = [(17, -52)]+PLAZA_RING[16:]+[(12.6, 52), (53, 52), (53, -52)]
# Terrace wall of rust-coloured sheet piling below the southwest overlook.
TERRACE = [(-46.6, -18.6), (-38.4, -18), (-31.4, -21.8), (-24.6, -28), (-18.1, -34.5), (-15, -41)]
MOUTH = (-22.6, -12.3)  # where the south gangway passes under the hill

# Gangways: centreline stations with deck height. The real shore ends are 2.4 m
# up. They ease down here because the map draws a lower esplanade.
SOUTH = [(29, -17.45, 5.1), (50, -17.45, 4.3), (70, -17.45, 3.3), (90, -17.45, 1.9), (109, -17.45, .25)]

PLACE = dict(name="Little Island", at=[-74.010612, 40.741996], angle=-28.6, group="park",
             order=24, anchor=[-6, -2, 14], view=[10, 2, 5, 17.95, 60, 72], detail=110,
             area=[(-49, -48), (48, -48), (49, -21.6), (109, -21.6), (109, -13.3), (49, -13.3), (48.5, 48),
                   (11.9, 48), (11.9, 68.9), (79, 68.9), (79, 76.4), (5, 76.4), (5, 48), (-49, 48)])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def height(x, y, east):
    """Ground level on the same triangles that draw the hills."""
    grid, left = (EAST, 12) if east else (HILLS, -52)
    u = max(0, min(len(grid[0])-1.001, (x-left)/4))
    v = max(0, min(len(grid)-1.001, (y+52)/4))
    i, j = int(u), int(v)
    u, v = u-i, v-j
    a, b, c, d = grid[j][i], grid[j][i+1], grid[j+1][i+1], grid[j+1][i]
    return (a+(b-a)*u+(c-b)*v if u >= v else a+(c-d)*u+(d-a)*v)/10


def pieces(shape):
    if shape.is_empty:
        return
    for p in getattr(shape, "geoms", [shape]):
        if p.geom_type == "Polygon" and p.area > .02:
            yield sh.geometry.polygon.orient(p)


def lay(m, shape, z, paint):
    """Triangulate a flat or sloping polygon, including its holes."""
    for p in pieces(shape):
        rings = [list(r.coords)[:-1] for r in (p.exterior, *p.interiors)]
        pts = [q for r in rings for q in r]
        ids = earcut.triangulate_float64(np.array(pts), np.cumsum([len(r) for r in rings], dtype=np.uint32))
        for tri in ids.reshape(-1, 3):
            a, b, c = [(*pts[k][:2], z(*pts[k][:2]) if callable(z) else z) for k in tri]
            if (b[0]-a[0])*(c[1]-a[1]) < (b[1]-a[1])*(c[0]-a[0]):
                b, c = c, b
            m.tri(a, b, c, paint)


def strip(items):
    return sh.union_all([sh.LineString(p).buffer(w/2, quad_segs=2, cap_style="flat") for w, p in items])


EDGE = sh.Polygon([q for p in POTS for q in p]).buffer(0)
ISLAND = EDGE.buffer(-.55, join_style="mitre")
CORE = sh.box(-70, 13, -33, 22.4)
BOWL = CORE.buffer(10.3, quad_segs=3).intersection(sh.box(-49.6, -5, 0, 40))
PLAZA_AREA = sh.Polygon(PLAZA_RING)
EASTERN = sh.Polygon(EAST_SIDE).intersection(ISLAND)
WESTERN = ISLAND.difference(sh.union_all([sh.Polygon(EAST_SIDE), PLAZA_AREA, BOWL]))


def hills(m):
    """Lay paths, lawns and planting on the surveyed ground without overlap."""
    paths, stairs = strip(PATHS), strip(STAIRS)
    if not m.detail:
        paths = paths.simplify(1.3)
    stairs = stairs.difference(paths)
    walks = paths.union(stairs)
    lawns = sh.union_all([sh.Polygon(LAWN), sh.Polygon(GLADE)]).difference(walks)
    for east, ground in ((False, WESTERN), (True, EASTERN)):
        if not m.detail:
            ground = ground.simplify(1.2)
        kinds = [(PATH, paths.intersection(ground)), (LAWNS, lawns.intersection(ground)),
                 (None, ground.difference(walks).difference(lawns))]
        if m.detail:
            kinds.append((STAIR, stairs.intersection(ground)))
        else:
            kinds[2] = (None, ground.difference(paths).difference(lawns))
        step = 4 if m.detail else 8
        def z(x, y):
            if m.detail:
                return height(x, y, east)
            u, v = (x+52)/8, (y+52)/8
            i, j = int(u), int(v)
            u, v = u-i, v-j
            a, b, c, d = [height(-52+8*(i+p), -52+8*(j+q), east) for p, q in ((0, 0), (1, 0), (1, 1), (0, 1))]
            return a+(b-a)*u+(c-b)*v if u >= v else a+(c-d)*u+(d-a)*v
        for tint, area in kinds:
            sh.prepare(area)
            for x in range(-52, 52, step):
                for y in range(-52, 52, step):
                    a, b, c, d = (x, y), (x+step, y), (x+step, y+step), (x, y+step)
                    if not area.intersects(sh.Polygon((a, b, c, d))):
                        continue
                    for tri in ((a, b, c), (a, c, d)):
                        bed = BEDS[int(2+1.9*sin(x*.21+1.3*sin(y*.13))*cos(y*.17+x*.05))]
                        lay(m, area.intersection(sh.Polygon(tri)), z, tint or bed)


def skirt(m, path, east, base, tint, least=.35, step=2.4):
    """Retaining wall from the hill down to a lower floor, visible from both sides."""
    line = sh.LineString(path)
    n = max(1, round(line.length/(step if m.detail else step*3)))
    pts = [line.interpolate(i/n, True).coords[0] for i in range(n+1)]
    for a, b in zip(pts, pts[1:]):
        za, zb = height(*a, east)+.25, height(*b, east)+.25
        mid = mix(a, b, .5)
        low = base(*mid) if callable(base) else base
        if max(za, zb)-low < least+.25:
            continue
        face = (*a, low), (*b, low), (*b, max(zb, low+.05)), (*a, max(za, low+.05))
        m.quad(*face, tint)
        m.quad(*face[::-1], tint)


def walls(m):
    # Sheet piling around the plaza. It leaves a wide mouth for the gangway.
    side = PLAZA_RING[16:]
    skirt(m, side, True, lambda x, y: 9.3 if MOUTH[0] < y < MOUTH[1] and x > 28.5 else FLOOR-.1, RUST)
    skirt(m, PLAZA_RING[1:16], False, FLOOR-.1, RUST, .8)
    skirt(m, [(-49.4, 32.75), (-44.4, 32.75)], False, LOW, RUST)
    skirt(m, [(-49.4, 2.65), (-44.4, 2.65)], False, LOW, RUST)
    # Terrace below the summit: a crenellated wall standing out of the slope.
    line = sh.LineString(TERRACE)
    n = 26 if m.detail else 7
    for i in range(n):
        a, b = [line.interpolate(k/n, True).coords[0] for k in (i, i+1)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        k = 1/hypot(dx, dy)
        out = (dy*k, -dx*k)     # toward the summit
        top = [max(height(p[0]+2*out[0], p[1]+2*out[1], False), height(*p, False))+.3 for p in (a, b)]
        s = (.22 if i % 2 else -.22) if m.detail else 0
        a, b = [(p[0]+s*out[0], p[1]+s*out[1]) for p in (a, b)]
        face = (*a, height(*a, False)-2), (*b, height(*b, False)-2), (*b, top[1]), (*a, top[0])
        tint = RUST if i % 2 else DARKRUST
        m.quad(*face, tint)
        m.quad(*face[::-1], tint)


def tulip(m, ring, rims, lip, stem=None, squat=False):
    """A petalled concrete pot that narrows to its pile."""
    c = sh.Polygon(ring).centroid.coords[0]
    if stem:
        c = stem
    mean = sum(rims)/len(rims)
    deep = min(8.2, max(2.6, mean-1.3))*(.6 if squat else 1)
    if m.detail:
        profile = ((0, 1), (.13, 1.015), (.36, .86), (.6, .5), (.8, .2), (1, 0))
    else:
        profile = ((0, 1), (.3, .92), (.66, .4), (1, 0))
    levels = []
    for drop, wide in profile:
        level = []
        for (x, y), z in zip(ring, rims):
            d = hypot(x-c[0], y-c[1])
            r = .5+(d-.5)*wide
            # The tilt of the rim fades toward the pile.
            level.append((c[0]+(x-c[0])/d*r, c[1]+(y-c[1])/d*r, z+(mean-z)*drop-deep*drop))
        levels.append(level)
    levels.append([(x, y, -1.2) for x, y, _ in levels[-1]])
    if not m.detail:
        levels.pop(1)
    n = len(ring)
    for i, (hi, lo) in enumerate(zip(levels, levels[1:])):
        for k in range(n):
            if not m.detail and lip and k == lip+1:
                continue    # the side buried under the hill
            j = (k+1) % n
            m.quad(lo[k], lo[j], hi[j], hi[k], PALE if i == 0 else CONCRETE)
    # The pale lip that outlines the island from above.
    inner = [(c[0]+(x-c[0])*.9, c[1]+(y-c[1])*.9, z) for x, y, z in levels[0]]
    for k in range(lip):
        m.quad(levels[0][k], levels[0][k+1], inner[k+1], inner[k], PALE)


def tulips(m):
    for pot in POTS:
        a, b = pot[0], pot[-1]
        chord = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/chord, (b[0]-a[0])/chord
        outer = list(sh.LineString(pot).simplify(.3 if m.detail else 1.5).coords)
        corner = abs(a[0]) > 38 and abs(a[1]) > 38 and abs(b[0]) > 38 and abs(b[1]) > 38 and chord > 6
        deep = chord*.45 if corner else min(7.6, max(4.4, chord*.95))
        ring = outer+[(b[0]+nx*deep-(b[0]-a[0])*.2, b[1]+ny*deep-(b[1]-a[1])*.2),
                      (a[0]+nx*deep+(b[0]-a[0])*.2, a[1]+ny*deep+(b[1]-a[1])*.2)]
        mid = mix(a, b, .5)
        east = mid[0] > 12
        level = [height(x*.97, y*.97, east) for x, y in ring]
        mean = sum(level[:len(outer)])/len(outer)
        rims = [mean+.12+(z-mean)*.75 for z in level[:len(outer)]]+[min(mean, z)-1.1 for z in level[len(outer):]]
        # The two tulips astride the south gangway stand clear of its deck.
        stem = None
        if mid[0] > 45 and -26 < mid[1] < -11:
            stem = (45.5, -24) if mid[1] < -18 else (45.5, -10.6)
        tulip(m, ring, rims, len(outer)-1, stem, stem is not None)
    if not m.detail:
        return
    # Tulips further in are only glimpsed between the outer ones. Their
    # centres follow the published pentagon pattern at the measured pitch.
    clear = sh.union_all([BOWL.buffer(1), PLAZA_AREA.buffer(1.5), sh.box(26, -23, 60, -12)])
    inside = ISLAND.buffer(-9.5)
    for i in range(-4, 5):
        for j in range(-4, 5):
            for k in range(4):
                x = PITCH*i+4+5.4*cos(pi/4+k*pi/2)
                y = PITCH*j+4+5.4*sin(pi/4+k*pi/2)
                if not inside.contains(sh.Point(x, y)) or clear.contains(sh.Point(x, y)):
                    continue
                east = EASTERN.contains(sh.Point(x, y))
                z = min(height(x+u, y+v, east) for u, v in ((0, 0), (4.3, 0), (-4.3, 0), (0, 4.3), (0, -4.3)))-1
                if z < 5.5:
                    continue
                ring = [(x+4.3*cos(tau*q/5+k), y+4.3*sin(tau*q/5+k)) for q in range(5)]
                deep = min(7, z-1.3)
                waist = [(x+(u-x)*.45, y+(v-y)*.45) for u, v in ring]
                foot = [(x+(u-x)*.115, y+(v-y)*.115) for u, v in ring]
                m.sides(waist, z-deep*.6, ring, z, SOFFIT)
                m.sides(foot, z-deep, waist, z-deep*.6, SOFFIT)
                m.sides(foot, -1.2, foot, z-deep, SOFFIT)


def amphitheatre(m):
    # A flat timber stage facing the river, with benches on the other sides.
    front = sh.box(-49.6, 2.65, -44.5, 32.75)
    lay(m, sh.box(-50.3, 13, -33, 22.4), LOW+.05, STAGE)
    lay(m, front.difference(sh.box(-60, 13, -33, 22.4)), LOW, TIMBER[0])
    lay(m, CORE.buffer(.9, quad_segs=3).intersection(sh.box(-44.5, 0, 0, 40)).difference(CORE), LOW, TIMBER[1])
    river = [(-49.6, 32.75), (-49.6, 22.4), (-50.3, 22.4), (-50.3, 13), (-49.6, 13), (-49.6, 2.65)]
    for a, b in zip(river, river[1:]):
        m.quad((*a, LOW-.9), (*b, LOW-.9), (*b, LOW+.05), (*a, LOW+.05), CONCRETE)
    m.quad((-49.6, 2.65, LOW-.9), (-49.6, 32.75, LOW-.9), (-20, 32.75, LOW-.9), (-20, 2.65, LOW-.9), SOFFIT)
    for i in range(5 if m.detail else 3):
        m.column(-47.6, 5.3+(6.2 if m.detail else 12.4)*i, -1.2, .46, LOW+.4, CONCRETE, 7 if m.detail else 4, cap=False)
    tiers = 8 if m.detail else 4
    run = 8.4/tiers
    rise = (RIM-LOW)/tiers
    seats = sh.box(-44.5, -5, 0, 40)
    rings = [CORE.buffer(.9+run*i, quad_segs=3 if m.detail else 1).intersection(seats) for i in range(tiers+1)]
    rings[-1] = BOWL.intersection(seats)
    for i in range(tiers):
        z = LOW+rise*(i+1)
        lay(m, rings[i+1].difference(rings[i]), z, SEAT if i < tiers-1 else PATH)
        pts = [p for p in list(rings[i].exterior.coords)]
        for a, b in zip(pts, pts[1:]):
            if a[0] > -44.4 or b[0] > -44.4:
                m.quad((*b, z-rise), (*a, z-rise), (*a, z), (*b, z), RISER)
                m.quad((*a, z-rise), (*b, z-rise), (*b, z), (*a, z), RISER)
        # Rust-coloured ends face the river.
        for s, y in ((-1, 13), (1, 22.4)):
            p, q = y+s*(.9+run*i), y+s*(10.3 if i == tiers-1 else .9+run*(i+1))
            face = (-44.5, max(p, q), LOW), (-44.5, min(p, q), LOW), (-44.5, min(p, q), z), (-44.5, max(p, q), z)
            m.quad(*face, RUST)
    if m.detail:
        # Pale stair flights divide the benches.
        for x, y, a in ((-38.5, 22.4, pi/2), (-38.5, 13, -pi/2), (-33, 17.7, 0), (-33, 22.4, pi/4), (-33, 13, -pi/4)):
            for i in range(tiers-1):
                d = 1.45+run*i
                m.box(x+d*cos(a), y+d*sin(a), LOW+rise*(i+1), run, 1.15, .1, RISER, a, bottom=False)
        for i in range(6):
            m.box(-41.7, 13.8+1.55*i, LOW+.05, 17, .06, .03, TIMBER[1], bottom=False)
    # Control booth with a dark window toward the stage.
    m.box(-21.3, 17.35, RIM-.2, 3.3, 7.6, 3.55, RUST, top=PALE, bottom=False)
    m.box(-23, 17.35, RIM+1.15, .12, 6.2, 1.25, glass("39484f"), bottom=False)
    for x, y in ((-36.5, 32), (-25, 26.6), (-25, 8.8), (-36.5, 3.4)):
        z = RIM
        m.box(x, y, z, .62, .62, 8.6, RUST, bottom=False)
        if m.detail:
            for i in range(9):
                m.box(x, y, z+.7+.85*i, .66, .36, .42, "3d2b26", top=False, bottom=False)
            for k in range(4):
                a = atan2(17.7-y, -40-x)+(k-1.5)*.7
                m.beam((x, y, z+7.9+.35*(k % 2)), (x+.75*cos(a), y+.75*sin(a), z+7.6+.35*(k % 2)), .2, "33383a", 5)
        m.box(x, y, z+8.6, .42, .42, .22, lit("ffe0a8"))
        m.light(x, y, z+8.2, 13, "ffc987", True)
    m.light(-41, 17.7, LOW+1, 11, "ffcf98")


def square(m):
    """The open plaza with its shade poles, food stands and loose tables."""
    m.cap(PLAZA_RING, FLOOR, PLAZA)
    m.quad((5, 46.4, FLOOR-.9), (12.2, 46.8, FLOOR-.9), (12.2, 46.8, FLOOR), (5, 46.4, FLOOR), CONCRETE)
    m.quad((12.2, 46.8, FLOOR-.9), (5, 46.4, FLOOR-.9), (5, 20, FLOOR-.9), (42, 20, FLOOR-.9), SOFFIT)
    for x, y, w, d, h in ((27.6, 41.8, 5, 2.8, 3.1), (40.5, 18.7, 3.6, 2.6, 2.6)):
        m.box(x, y, FLOOR, w, d, h, "d8d2c4", top=PALE, bottom=False)
        s = -1 if y > 30 else 1
        m.box(x, y+s*(d/2+.03), FLOOR+1.05, w*.7, .1, 1.1, lit("ffd9a0"), bottom=False)
        m.box(x, y+s*(d/2+.45), FLOOR+2.3, w*.85, .9, .1, RUST)
        m.light(x, y+s*2, FLOOR+1.8, 8, "ffc987")
    # Stage of the Glade, turned toward its sloping lawn.
    m.box(17.2, -43.2, FLOOR, 5, 4.6, .4, TIMBER[0], .25, bottom=False)
    poles = [(15.2, 13.8), (15.8, 23.2), (9.8, 22.8), (28.8, 18.8), (22.2, 31.8), (5.8, 31.2), (33.8, 27.2), (31, 28.4)]
    for i, (x, y) in enumerate(poles):
        m.column(x, y, FLOOR, .1, 4.3, PALE, 5 if m.detail else 3, .07, cap=False)
        if m.detail:
            m.column(x, y, FLOOR+4.2, .16, .2, lit("ffe5b8"), 5)
        m.light(x, y, FLOOR+4.2, 9, "ffcf98", True)
    top = FLOOR+4.2
    for a, b in ((0, 3), (1, 3), (1, 2), (2, 5), (1, 4), (4, 6), (3, 6), (4, 5), (0, 2), (1, 6)):
        m.wire((*poles[a], top), (*poles[b], top), .045, PALE)
    if not m.detail:
        return
    for i in range(18):
        a, r = i*2.4, 2.4+2.05*(i**.5)
        x, y = 22+r*cos(a)*1.15, 25+r*sin(a)*.85
        m.column(x, y, FLOOR+.68, .48, .07, ("d86f45", "7fa9a3", "e6e3db")[i % 3], 7)
        m.column(x, y, FLOOR, .06, .7, STEEL, 3, cap=False)
        for s in (-1, 1):
            m.box(x+s*.9*cos(a), y+s*.9*sin(a), FLOOR+.4, .42, .42, .08, ("d86f45", "7fa9a3")[i % 2], a, bottom=False)
    # Curved timber benches along the lawn.
    for ring in ([(14.6, -5), (17.6, -12), (20.8, -18.6)], [(11.6, 9), (10.6, 14.6), (6.6, 20.6)]):
        for a, b in zip(ring, ring[1:]):
            x, y = mix(a, b, .5)
            m.box(x, y, FLOOR, hypot(b[0]-a[0], b[1]-a[1])*.72, .6, .45, STAIR, atan2(b[1]-a[1], b[0]-a[0]), bottom=False)


def deck(m, path, wide, rail=True):
    """A level or sloping gangway with plank bands, rails and pile bents."""
    for (x, y, z), (u, v, w) in zip(path, path[1:]):
        length = hypot(u-x, v-y)
        nx, ny = -(v-y)/length*wide/2, (u-x)/length*wide/2
        def at(t, s, dz=0):
            return x+(u-x)*t+s*nx, y+(v-y)*t+s*ny, z+(w-z)*t+dz
        n = max(1, round(length/2.4)) if m.detail else 1
        for i in range(n):
            p, q = i/n, (i+1)/n
            m.quad(at(p, -1), at(q, -1), at(q, 1), at(p, 1), pavement(DECK[i % 2]))
        for s in (-1, 1):
            face = at(0, s, -.85), at(1, s, -.85), at(1, s), at(0, s)
            m.quad(*(face if s < 0 else face[::-1]), CONCRETE)
        m.quad(at(0, 1, -.85), at(1, 1, -.85), at(1, -1, -.85), at(0, -1, -.85), SOFFIT)
        if not rail:
            continue
        for s in (-.97, .97):
            if not m.detail:
                m.wire(at(0, s, 1.1), at(1, s, 1.1), .08, STEEL)
            else:
                m.beam(at(0, s, 1.1), at(1, s, 1.1), .06, STEEL, 4)
                for h in (.3, .56, .82):
                    m.wire(at(0, s, h), at(1, s, h), .016, STEEL)
                k = round(length/2.6)
                for i in range(k+1):
                    a, b = at(i/k, s), at(i/k, s, 1.1)
                    m.beam(a, b, .045, STEEL, 3)
        k = max(1, round(length/9))
        for i in range(k):
            t = (i+.5)/k
            low = at(t, 0)[2]
            if m.detail:
                m.beam(at(t, -.95, -1.05), at(t, .95, -1.05), .38, SOFFIT, 4)
            for s in (-.62, .62):
                a = at(t, s, -.9)
                if low > .9:
                    m.column(a[0], a[1], -1.2, .4, a[2]+1.2, SOFFIT, 6 if m.detail else 3, cap=False)
            if m.detail or i % 2:
                a = at(t, .97 if i % 2 else -.97, 1.05)
                m.light(*a, 6.5, "ffc987", True)


def gangways(m):
    # South: straight under the hill and into the plaza.
    deck(m, SOUTH[:2], 8.3, False)
    deck(m, SOUTH[1:], 8.3)
    m.quad((28.9, MOUTH[1], 9.3), (28.9, MOUTH[0], 9.3), (49, MOUTH[0], 9.3), (49, MOUTH[1], 9.3), SOFFIT)
    for y in (MOUTH[0]-1.2, MOUTH[1]+1.2):
        ring = [(32.6+2.9*cos(tau*k/8), y+2.9*sin(tau*k/8)) for k in range(8)]
        tulip(m, ring, [9.2]*8, 0, None, True)
    # North: along the river, then a right-angled turn to shore.
    deck(m, [(8.4, 46.6, FLOOR-.02), (8.4, 68.9, 4.35)], 7)
    m.box(8.4, 72.65, 3.45, 7, 7.5, .9, CONCRETE, top=pavement(DECK[0]))
    deck(m, [(11.9, 72.65, 4.35), (35, 72.65, 3.6), (58, 72.65, 2.1), (83, 72.65, -.35)], 7.5)
    corner = [(11.8, 76.3, 5.45), (5, 76.3, 5.45), (5, 68.9, 5.45)]
    m.rail(corner, .07, STEEL, 4)
    for x, y in ((5, 76.3), (8.4, 76.3), (5, 72.6)):
        m.beam((x, y, 4.35), (x, y, 5.45), .05, STEEL, 3)
    for x, y in ((6, 75.2), (6, 70), (10.8, 75.2), (10.8, 70)):
        m.column(x, y, -1.2, .4, 4.7, SOFFIT, 6 if m.detail else 3, cap=False)


def fence(m):
    """Rust pickets just inside the rim, open at the stage and the gangways."""
    line = ISLAND.buffer(-.35).exterior
    n = int(line.length/(1.15 if m.detail else 7))
    pts = [line.interpolate(i/n, True).coords[0] for i in range(n+1)]
    last = None
    for x, y in pts:
        if x < -45 and 2.6 < y < 32.8:
            z = LOW
        elif 4 < x < 13 and y > 40:
            last = None
            continue
        else:
            z = height(x, y, x > 17 if y < 0 else x > 12.5)
        here = (x, y, z)
        if m.detail:
            m.wire(here, (x, y, z+1.2), .05, RUST)
        if last and abs(last[2]-z) < 2.5:
            m.wire((*last[:2], last[2]+(.95 if m.detail else .7)), (x, y, z+(.95 if m.detail else .7)), .035 if m.detail else .2, RUST)
        last = here


def garden(m):
    for i, (x, y, h) in enumerate(TREES):
        east = EASTERN.contains(sh.Point(x, y))
        # Evergreens shelter the upriver edge and the northeast corner.
        pine = y > 40 or x > 43 and y > 5 or i % 9 == 4
        kind = "pine" if pine else ("maple", "oak", "cherry", "honeylocust", "birch", "redbud")[i % 6]
        m.tree(x, y, height(x, y, east)-.05, h, kind)
    for k, (w, path) in enumerate(PATHS):
        line = sh.LineString(path)
        n = round(line.length/15)
        for i in range(n):
            s = line.interpolate((i+.5)/n, True).coords[0]
            t = line.interpolate((i+.5)/n+.004, True).coords[0]
            d = hypot(t[0]-s[0], t[1]-s[1])
            x, y = s[0]-(t[1]-s[1])/d*(w/2+.35), s[1]+(t[0]-s[0])/d*(w/2+.35)
            z = height(x, y, k == 3)
            if m.detail:
                m.column(x, y, z, .07, 2.9, DARKRUST, 4, cap=False)
                m.column(x, y, z+2.9, .13, .2, lit("ffe0a8"), 4)
            m.light(x, y, z+2.9, 7.5, "ffc987", True)
    if not m.detail:
        return
    # Low mounds of grasses and shrubs, and the boulder scrambles.
    walks = strip(PATHS+STAIRS).buffer(1)
    open_ground = sh.union_all([walks, sh.Polygon(LAWN), sh.Polygon(GLADE), PLAZA_AREA.buffer(1), BOWL.buffer(1)])
    inside = ISLAND.buffer(-1.4).difference(open_ground)
    sh.prepare(inside)
    tints = ("6f9150", "a9a358", "8aa556", "c0a468", "5f8a4b", "b0785a")
    for i in range(620):
        x, y = -49+98*(i*.754877666 % 1), -48+96*(i*.569840291 % 1)
        if not inside.contains(sh.Point(x, y)):
            continue
        r = .7+.5*(i*.37 % 1)
        z = height(x, y, EASTERN.contains(sh.Point(x, y)))-.25
        m.column(x, y, z, r, r*1.1, tints[i % 6], 5, r*.45, phase=i)
    for x, y, n in ((-19, -9.5, 7), (-14.5, -14.5, 6), (-20.6, -19.2, 6), (6, -18.5, 3)):
        for i in range(n):
            u, v = x+1.5*cos(i*2.4)*(i**.5), y+1.5*sin(i*2.4)*(i**.5)
            m.box(u, v, height(u, v, False)-.4, 1.3-.1*(i % 4), 1, .95+.1*(i % 3), ("a9a69d", "97948b")[i % 2], i*.8, bottom=False)


def river(m):
    # The map fills the city shoreline with land. The park stands over open
    # water, so lay the river back under the tulips.
    with m.drape():
        lay(m, EDGE.buffer(2.6).simplify(1.6), .3, RIVER)


def build(m):
    river(m)
    hills(m)
    walls(m)
    tulips(m)
    amphitheatre(m)
    square(m)
    gangways(m)
    fence(m)
    garden(m)
    # Shared 4 cm steps keep the irregular ground compact without opening seams.
    m.faces = [(*(tuple(round(round(q/.04)*.04, 2) for q in p) for p in f[:3]), f[3]) for f in m.faces]

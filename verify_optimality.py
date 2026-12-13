"""Check the cover, dyadic lower bound and continuous pressure extrema independently."""

import json
from fractions import Fraction
from pathlib import Path

from mpmath import iv

if not __debug__:
    raise SystemExit('Run without -O or -OO.')

iv.dps = 60
ROOT = ((Fraction('1.4'), Fraction(5)), (Fraction(1), Fraction(5)), (Fraction(1), Fraction(5)))
ANCHOR = iv.mpf('0.176')
PRESSURE = iv.mpf('2.163')
ENERGY = 966 - PRESSURE / ANCHOR
CONVERSION = iv.mpf('0.1602176634')
FIRST = iv.mpf(10)**iv.mpf('14.7') / iv.mpf('1.66e15')
SECOND = iv.mpf(50) / 83
STAR = iv.mpf(28) / 83
END = iv.mpf(84) / 83
RATIO_LOW = iv.mpf('0.24') / ANCHOR
RATIO1 = FIRST / ANCHOR
RATIO_STAR = STAR / FIRST


def require(condition, message):
    if not condition:
        raise ValueError(message)


def point(value):
    return iv.mpf(value.numerator) / value.denominator


def interior(value, lower, upper):
    return value > iv.mpf(lower) and value < iv.mpf(upper)


def target(alpha, beta):
    return CONVERSION * PRESSURE * RATIO1**alpha * RATIO_STAR**beta


def advance(pressure, energy, left, right, exponent):
    rate = exponent - 1
    require(rate > 0, 'this point evaluation needs index > 1')
    ratio = right / left
    increment = (ratio**rate - 1) / rate
    return pressure * ratio**exponent, energy + pressure / left * increment


def measurements(indices):
    alpha, beta, _ = indices
    pressure, energy = PRESSURE, ENERGY
    sounds = []
    for left, right, exponent in zip((ANCHOR, FIRST, SECOND), (FIRST, SECOND, END), indices):
        sounds.append(exponent * pressure / (left * energy + pressure))
        pressure, energy = advance(pressure, energy, left, right, exponent)
        sounds.append(exponent * pressure / (right * energy + pressure))
    return (PRESSURE * RATIO_LOW**alpha, target(alpha, beta), CONVERSION * pressure, *sounds)


def feasible(indices, active=()):
    for exponent, (left, right) in zip(indices, ROOT):
        require(exponent > point(left) and exponent < point(right), 'outside index box')
    tests = measurements(indices)
    cuts = [('3.99', '8.15'), ('1.8', '6.2'), (64, 169)] + [(0, 1)] * 6
    for index, (value, bounds) in enumerate(zip(tests, cuts)):
        if index not in active:
            require(interior(value, *bounds), f'unproved constraint {index}: {value}')
    return tests[1]


def leaf_certified(box):
    (alpha_lo, alpha_hi), (beta_lo, beta_hi) = [tuple(map(point, side)) for side in box[:2]]
    if target(alpha_hi, beta_hi) < iv.mpf('5.187275'):
        return True
    if PRESSURE * RATIO_LOW**alpha_lo > iv.mpf('8.15'):
        return True
    pressure1, energy1 = advance(PRESSURE, ENERGY, ANCHOR, FIRST, alpha_hi)
    pressure2, energy2 = advance(pressure1, energy1, FIRST, SECOND, beta_hi)
    pressure_min = PRESSURE * RATIO1**alpha_lo * (SECOND / FIRST)**beta_lo
    return beta_lo * pressure_min > SECOND * energy2 + pressure2


def replay():
    path = Path(__file__).resolve().parent / 'submission' / 'certificate.json'
    data = json.loads(path.read_text(encoding='ascii'), parse_float=Fraction)
    feasible(tuple(map(point, data['witness'])))
    require(1 <= len(data['tree']) <= 16383, 'node budget')
    pending = [(ROOT, 0)]
    leaves = maximum = 0
    for axis in data['tree']:
        require(pending and type(axis) is int and axis in (-1, 0, 1, 2), 'invalid preorder')
        box, depth = pending.pop()
        maximum = max(maximum, depth)
        if axis == -1:
            require(leaf_certified(box), f'uncertified leaf: {box}')
            leaves += 1
            continue
        require(depth < 48, 'depth budget')
        left, right = box[axis]
        middle = (left + right) / 2
        for side in ((middle, right), (left, middle)):
            child = box[:axis] + (side,) + box[axis + 1:]
            pending.append((child, depth + 1))
    require(not pending and leaves, 'incomplete cover')
    print(f'Cover: {leaves} leaves, maximum depth {maximum}.')


def dyadic_upper(axis, value, count):
    lower, upper = ROOT[axis]
    step = (upper - lower) / 2**count
    position = (value - lower) / step
    require(position.denominator != 1, 'unexpected point on a dyadic face')
    return point(lower + (position.numerator // position.denominator + 1) * step)


def depth_bound():
    lower = tuple(map(Fraction, ('2.23037448', '4', '2.5')))
    upper = tuple(map(Fraction, ('4.27696502', '3.584716798', '2')))
    low = feasible(tuple(map(point, lower)))
    high = feasible(tuple(map(point, upper)))
    require(interior(low, '1.8', '1.800001') and interior(high, '5.187273', '5.187274'),
            'witness pressure mismatch')
    print('Feasible pressures:', low, high)
    corners = [target(dyadic_upper(0, upper[0], count), dyadic_upper(1, upper[1], 48 - count))
               for count in range(49)]
    require(all(value > corners[24] for index, value in enumerate(corners) if index != 24),
            'minimum not isolated')
    require(interior(corners[24], '5.18727407228315', '5.18727407228316'), 'grid obstruction')
    print('Minimum over 49 upper corners at (24, 24):', corners[24])


def continuous_extrema():
    beta_min = iv.mpf(4)
    alpha_min = iv.log(iv.mpf('1.8') / target(iv.mpf(0), beta_min)) / iv.log(RATIO1)
    feasible((alpha_min, beta_min, iv.mpf('2.5')), active=(1,))
    alpha = iv.log(iv.mpf('8.15') / PRESSURE) / iv.log(RATIO_LOW)
    left = iv.mpf('3.58471679916641858552')
    right = iv.mpf('3.58471679916641858553')
    require(measurements((alpha, left, iv.mpf(2)))[6] < 1 and
            measurements((alpha, right, iv.mpf(2)))[6] > 1, 'causality root not bracketed')
    beta = iv.mpf([left.a, right.b])
    maximum = feasible((alpha, beta, iv.mpf(2)), active=(0, 6))
    require(interior(maximum, '5.18727380738668', '5.18727380738669'), 'continuous maximum')
    print('Continuous minimum: 1.8; maximum:', maximum)


def main():
    require(ANCHOR < iv.mpf('0.24') < FIRST < STAR < SECOND < END, 'density ordering')
    replay()
    depth_bound()
    continuous_extrema()
    print('Sharp depth-48 grid hull: [1.800000, 5.187275]; width 3.387275.')


if __name__ == '__main__':
    main()

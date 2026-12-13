"""Search only the two exponents entering the target pressure."""

import json
from decimal import Decimal, localcontext
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O or -OO.")


def integral(rate, span):
    return span if rate == 0 else ((rate * span).exp() - 1) / rate


def build_tree():
    anchor = Decimal('0.176')
    pressure = Decimal('2.163')
    energy = 966 - pressure / anchor
    first = Decimal(10) ** Decimal('14.7') / Decimal('1.66e15')
    second = Decimal(50) / 83
    span1 = (first / anchor).ln()
    span2 = (second / first).ln()
    span_low = (Decimal('0.24') / anchor).ln()
    span_star = (Decimal(28) / 83 / first).ln()
    tree = []

    def stop(gamma1, gamma2):
        if pressure * (gamma1[0] * span_low).exp() > Decimal('8.15'):
            return True
        high1 = pressure * (gamma1[1] * span1).exp()
        target = Decimal('0.1602176634') * high1 * (gamma2[1] * span_star).exp()
        if target <= Decimal('5.187275'):
            return True
        low2 = pressure * (gamma1[0] * span1 + gamma2[0] * span2).exp()
        high2 = high1 * (gamma2[1] * span2).exp()
        energy1 = energy + pressure / anchor * integral(gamma1[1] - 1, span1)
        energy2 = energy1 + high1 / first * integral(gamma2[1] - 1, span2)
        return gamma2[0] * low2 > second * energy2 + high2

    def visit(gamma1, gamma2, depth):
        if stop(gamma1, gamma2):
            tree.append(-1)
            return
        if depth >= 48:
            raise ArithmeticError('cover exceeds depth budget')
        axis = int(gamma1[1] - gamma1[0] < gamma2[1] - gamma2[0])
        tree.append(axis)
        box = [gamma1, gamma2]
        left, right = box[axis]
        middle = (left + right) / 2
        for child in ((left, middle), (middle, right)):
            box[axis] = child
            visit(*box, depth + 1)

    visit((Decimal('1.4'), Decimal(5)), (Decimal(1), Decimal(5)), 0)
    return tree


def main():
    with localcontext() as context:
        context.prec = 64
        tree = build_tree()
    if len(tree) > 16383:
        raise ArithmeticError('cover exceeds node budget')
    folder = Path(__file__).resolve().parent / 'submission'
    folder.mkdir(exist_ok=True)
    data = {'witness': [3, 3, 3], 'tree': tree}
    (folder / 'certificate.json').write_text(json.dumps(data, separators=(',', ':')) + '\n', encoding='ascii')
    print(f'Wrote {len(tree)} nodes.')


if __name__ == '__main__':
    main()

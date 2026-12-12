# Day 67 - 2026-12-12 - LPG Gas Cylinder Tracker
# Repo: 2026-12-12-lpg-gas-cylinder-tracker
# What it does: bashay LPG gas cylinder kobe lagano hoyeche ar ager cylinder
# sadharonoto koto din jay, sei hishebe cylinder kobe sesh hote pare, koto din
# baki ache, ar refill order korar valo somoy kobe - seta bole dey. Cylinder
# er dam dile proti din ar proti mashe gas er khoroch koto pore tao hisab kore.
# Useful for: ranna korte giye hothat gas sesh hoye jawar age refill ready
# rakhte, ar mashe gas e koto taka jacche seta jante.
#
# Usage:
#   python3 lpg-gas-cylinder-tracker.py 2026-12-01 35
#       -> cylinder lagano 1 Dec, sadharonoto 35 din jay
#   python3 lpg-gas-cylinder-tracker.py 2026-12-01 35 1450
#       -> sathe cylinder er dam 1450 taka dile khoroch er hisab o dekhabe
#   python3 lpg-gas-cylinder-tracker.py --test
#   python3 lpg-gas-cylinder-tracker.py   (interactive)

import sys
from datetime import date, timedelta


def finish_date(start, lasts_days):
    """Cylinder sesh howar sombhabbo tarikh."""
    if lasts_days <= 0:
        raise ValueError("cylinder koto din jay seta 0 er beshi hote hobe")
    return start + timedelta(days=lasts_days)


def days_left(start, lasts_days, today=None):
    """Aj theke koto din baki (sesh hoye gele negative)."""
    today = today or date.today()
    return (finish_date(start, lasts_days) - today).days


def refill_reminder_date(start, lasts_days, buffer_days=3):
    """Sesh howar buffer_days age refill order korar tarikh."""
    if buffer_days < 0:
        raise ValueError("buffer din negative hote parbe na")
    return finish_date(start, lasts_days) - timedelta(days=buffer_days)


def cost_per_day(price, lasts_days):
    """Proti din gas er khoroch koto taka pore."""
    if price < 0:
        raise ValueError("dam negative hote parbe na")
    if lasts_days <= 0:
        raise ValueError("cylinder koto din jay seta 0 er beshi hote hobe")
    return round(price / lasts_days, 2)


def show(start, lasts_days, price=None, today=None):
    today = today or date.today()
    finish = finish_date(start, lasts_days)
    left = days_left(start, lasts_days, today)
    reminder = refill_reminder_date(start, lasts_days)
    print(f"Cylinder lagano   : {start.isoformat()}")
    print(f"Sadharonoto jay   : {lasts_days} din")
    print(f"Sesh hote pare    : {finish.isoformat()}")
    if left > 0:
        print(f"Baki ache         : {left} din")
    elif left == 0:
        print("Baki ache         : ajkei sesh hote pare!")
    else:
        print(f"Baki ache         : {-left} din agei sesh howar kotha chilo")
    print(f"Refill order koro : {reminder.isoformat()} er moddhe")
    if price is not None:
        per_day = cost_per_day(price, lasts_days)
        print(f"Cylinder er dam   : {price:.2f} taka")
        print(f"Proti din khoroch : {per_day:.2f} taka")
        print(f"Proti mashe pray  : {round(per_day * 30, 2):.2f} taka")


def run_tests():
    start = date(2026, 12, 1)
    assert finish_date(start, 35) == date(2027, 1, 5)
    assert days_left(start, 35, date(2026, 12, 12)) == 24
    assert days_left(start, 35, date(2027, 1, 5)) == 0
    assert days_left(start, 35, date(2027, 1, 8)) == -3
    assert refill_reminder_date(start, 35) == date(2027, 1, 2)
    assert cost_per_day(1400, 35) == 40.00
    assert cost_per_day(1450, 35) == 41.43
    try:
        finish_date(start, 0)
        raise AssertionError("0 din e error asha uchit chilo")
    except ValueError:
        pass
    print("Sob test pass")


def interactive():
    print("LPG Gas Cylinder Tracker")
    start = date.fromisoformat(input("Cylinder kobe lagaiso (YYYY-MM-DD)? ").strip())
    lasts = int(input("Ager cylinder sadharonoto koto din jay? "))
    price_text = input("Cylinder er dam koto taka (na janle faka rakho)? ").strip()
    show(start, lasts, float(price_text) if price_text else None)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--test"]:
        run_tests()
    elif len(args) in (2, 3):
        show(date.fromisoformat(args[0]), int(args[1]),
             float(args[2]) if len(args) == 3 else None)
    elif not args:
        interactive()
    else:
        print("Usage: lpg-gas-cylinder-tracker.py YYYY-MM-DD lasts_days [price]")
        sys.exit(1)

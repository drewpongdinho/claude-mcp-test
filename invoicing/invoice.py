from dataclasses import dataclass

from .discounts import discount_rate
from .money import round_money, to_decimal
from .vat import vat_for


@dataclass
class Line:
    description: str
    qty: int
    unit_price: float

    @property
    def amount(self):
        return self.qty * self.unit_price


class Invoice:
    def __init__(self, customer, lines=[]):
        self.customer = customer
        self.lines = lines

    def add_line(self, description, qty, unit_price):
        self.lines.append(Line(description, qty, unit_price))

    def subtotal(self):
        return round_money(
            sum(to_decimal(line.qty) * to_decimal(line.unit_price) for line in self.lines)
        )

    def discount(self):
        sub = self.subtotal()
        return round_money(to_decimal(sub) * to_decimal(discount_rate(sub)))

    def net(self):
        return round_money(to_decimal(self.subtotal()) - to_decimal(self.discount()))

    def total(self):
        net = self.net()
        return round_money(to_decimal(net) + to_decimal(vat_for(net)))

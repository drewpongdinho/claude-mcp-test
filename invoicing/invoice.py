from dataclasses import dataclass

from .discounts import discount_rate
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
        return round(sum(line.amount for line in self.lines), 2)

    def discount(self):
        sub = self.subtotal()
        return round(sub * discount_rate(sub), 2)

    def net(self):
        return round(self.subtotal() - self.discount(), 2)

    def total(self):
        net = self.net()
        return round(net + vat_for(net), 2)

# TODO: refund timeout retry
# TODO: split callback logic

class PaymentService:
    def pay(self, order):
        if order is None:
            raise Exception("order is none")
        if order.get("amount") <= 0:
            raise Exception("invalid amount")
        return "paid"

    def refund(self, payment):
        if payment is None:
            raise Exception("payment is none")
        return "refunded"

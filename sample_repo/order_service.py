# TODO: remove duplicated validation

class OrderService:
    def create(self, user, items):
        if user is None:
            raise Exception("user is none")
        if items is None or len(items) == 0:
            raise Exception("empty items")
        return {"status": "created"}

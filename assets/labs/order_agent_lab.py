"""Run a mock customer-service order flow with Python 3.10+."""
from dataclasses import dataclass
from uuid import uuid4


@dataclass
class Order:
    owner: str
    state: str = "created"


class OrderService:
    """Single-process business-service fixture with no external effects."""

    def __init__(self):
        self.orders = {"1234": Order("alice"), "5678": Order("alice"), "9012": Order("bob")}
        self.confirmations = {}
        self.results = {}

    def list_orders(self, user):
        return [key for key, order in self.orders.items() if order.owner == user]

    def lookup(self, user, key):
        order = self.orders.get(key)
        if order is None or order.owner != user:
            raise PermissionError("订单不可访问")
        return order

    def prepare_cancel(self, user, key):
        if self.lookup(user, key).state != "created":
            raise ValueError("订单当前不可取消")
        operation = uuid4().hex
        self.confirmations[operation] = (user, key)
        return operation

    def result(self, user, operation):
        confirmation = self.confirmations.get(operation)
        if confirmation is None or confirmation[0] != user:
            raise PermissionError("操作不可访问")
        return self.results.get(operation)

    def confirm_cancel(self, user, operation):
        previous = self.result(user, operation)
        if previous is not None:
            return previous
        _, key = self.confirmations[operation]
        order = self.lookup(user, key)
        outcome = "rejected_state_changed"
        if order.state == "created":
            order.state = "cancelled"
            outcome = "cancelled"
        self.results[operation] = outcome
        return outcome


def demo():
    service = OrderService()
    assert service.list_orders("alice") == ["1234", "5678"]
    assert not service.results
    print("多笔订单：返回候选，等待用户选择")
    try:
        service.lookup("alice", "9012")
    except PermissionError:
        print("越权查单：拒绝访问")
    else:
        raise AssertionError("Cross-account order access")

    pending = service.prepare_cancel("alice", "1234")
    service.orders["1234"].state = "shipped"
    assert service.confirm_cancel("alice", pending) == "rejected_state_changed"
    assert service.orders["1234"].state == "shipped"
    print("确认前已出库：拒绝取消")

    pending = service.prepare_cancel("alice", "5678")
    assert service.confirm_cancel("alice", pending) == "cancelled"
    assert service.result("alice", pending) == "cancelled"
    assert service.confirm_cancel("alice", pending) == "cancelled"
    assert len(service.results) == 2
    print("确认超时后可查结果，重复提交返回同一结果")


if __name__ == "__main__":
    demo()

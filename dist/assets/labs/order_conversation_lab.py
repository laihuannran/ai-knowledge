"""Run a local order assistant against mock orders, optionally with Ollama."""
import argparse
import json
from urllib.request import Request, urlopen

from order_agent_lab import OrderService

INTENTS = {"lookup", "cancel", "clarify"}
SCHEMA = {
    "type": "object",
    "properties": {"intent": {"type": "string", "enum": sorted(INTENTS)}},
    "required": ["intent"],
    "additionalProperties": False,
}


def ollama_intent(model, message):
    payload = {
        "model": model, "stream": False, "format": SCHEMA,
        "system": "只分类。查状态或物流为 lookup，明确取消为 cancel，其他或不确定为 clarify。",
        "prompt": message,
    }
    request = Request("http://127.0.0.1:11434/api/generate", json.dumps(payload).encode(),
                      {"Content-Type": "application/json"})
    with urlopen(request, timeout=30) as response:
        raw = json.load(response)["response"]
    value = json.loads(raw)
    if not isinstance(value, dict) or set(value) != {"intent"}:
        raise ValueError("Invalid model output")
    return value["intent"]


def offline_intent(message):
    if "取消" in message:
        return "cancel"
    if "物流" in message:
        return "lookup"
    return "clarify"


class Conversation:
    def __init__(self, service, user, classify):
        self.service = service
        self.user = user
        self.classify = classify
        self.selection = None
        self.operation = None

    def ask(self, message):
        self.selection = None
        self.operation = None
        try:
            intent = self.classify(message)
        except (OSError, ValueError, KeyError, TypeError):
            return "模型暂不可用，请稍后重试或联系人工。"
        if intent not in ("lookup", "cancel"):
            return "你想查物流、取消订单，还是了解退款？"
        self.selection = intent
        candidates = self.service.list_orders(self.user)
        return "请用 /select 选择订单：" + "、".join(candidates)

    def select(self, key):
        intent = self.selection
        self.selection = None
        if intent is None:
            return "请先说明要查单还是取消。"
        try:
            if intent == "lookup":
                state = self.service.lookup(self.user, key).state
                return f"订单 {key} 当前状态：{state}。实验未接真实物流。"
            self.operation = self.service.prepare_cancel(self.user, key)
        except (PermissionError, ValueError) as error:
            return str(error)
        return f"确认取消订单 {key}？如同意，请输入 /confirm。"

    def confirm(self):
        if self.operation is None:
            return "没有等待确认的操作。"
        try:
            result = self.service.confirm_cancel(self.user, self.operation)
        except TimeoutError:
            return "提交结果暂不明确，请用 /status 查询。"
        return self.describe(result)

    def status(self):
        if self.operation is None:
            return "没有可查询的操作。"
        return self.describe(self.service.result(self.user, self.operation))

    @staticmethod
    def describe(result):
        return {
            "cancelled": "订单已取消，退款状态需要另查。",
            "rejected_state_changed": "订单状态已变更，取消未成功。",
            None: "暂未查到完成结果。",
        }[result]

    def turn(self, message):
        if message == "/confirm":
            return self.confirm()
        if message == "/status":
            return self.status()
        if message.startswith("/select "):
            return self.select(message.removeprefix("/select ").strip())
        return self.ask(message)


def verify():
    service = OrderService()
    assistant = Conversation(service, "alice", offline_intent)
    assert "1234、5678" in assistant.turn("取消刚下的那单")
    assert not service.results
    assert "不可访问" in assistant.turn("/select 9012")
    assert "没有" in assistant.turn("/confirm")
    assistant.turn("东西还没到，我不要了")
    assert assistant.selection is None
    assistant.turn("取消刚下的那单")
    assert "/confirm" in assistant.turn("/select 1234")
    assert service.orders["1234"].state == "created"
    service.orders["1234"].state = "shipped"
    assert "未成功" in assistant.turn("/confirm")
    assistant.turn("取消刚下的那单")
    assistant.turn("/select 5678")
    submit = service.confirm_cancel

    def timeout_after_commit(user, operation):
        submit(user, operation)
        raise TimeoutError

    service.confirm_cancel = timeout_after_commit
    assert "暂不明确" in assistant.turn("/confirm")
    assert "已取消" in assistant.turn("/status")
    service.confirm_cancel = submit
    assert "已取消" in assistant.turn("/confirm")
    assert len(service.results) == 2
    print("通过：歧义澄清、选单、越权、确认前无写入、出库拒绝、超时回查、重复确认。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", help="installed local Ollama model")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.verify:
        verify()
    else:
        model = args.model
        classifier = (lambda message: ollama_intent(model, message)) if model else offline_intent
        conversation = Conversation(OrderService(), "alice", classifier)
        while True:
            try:
                message = input("你 > ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if message == "/exit":
                break
            print(conversation.turn(message))

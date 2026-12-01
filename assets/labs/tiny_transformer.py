"""Train and time a tiny character Transformer on CPU with PyTorch."""
import json
import platform
from statistics import median
from time import perf_counter

import torch
from torch import nn

TEXT = "agent reads sources. editor checks drafts. agent cites evidence.\n"
WIDTH = 32


class TinyModel(nn.Module):
    def __init__(self, size):
        super().__init__()
        self.tokens = nn.Embedding(size, WIDTH)
        self.positions = nn.Embedding(128, WIDTH)
        self.attention = nn.MultiheadAttention(WIDTH, 4, batch_first=True)
        self.norm = nn.LayerNorm(WIDTH)
        self.head = nn.Linear(WIDTH, size)

    def forward(self, token_ids):
        length = token_ids.size(1)
        x = self.tokens(token_ids) + self.positions(torch.arange(length))
        mask = torch.ones(length, length, dtype=torch.bool).triu(1)
        attended, _ = self.attention(x, x, x, attn_mask=mask, need_weights=False)
        return self.head(self.norm(x + attended))


def main():
    torch.manual_seed(7)
    torch.set_num_threads(1)
    alphabet = sorted(set(TEXT))
    vocab = {char: i for i, char in enumerate(alphabet)}
    data = torch.tensor([vocab[c] for c in TEXT * 16])
    model = TinyModel(len(alphabet))
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.005)
    offsets = torch.arange(32)
    batches = torch.randint(0, len(data) - 32, (100, 8, 1))
    probe = torch.arange(8).unsqueeze(1) + offsets

    def loss(indices):
        logits = model(data[indices])
        return nn.functional.cross_entropy(logits.flatten(0, 1), data[indices + 1].flatten())

    @torch.inference_mode()
    def generate(prefix, count):
        seq = torch.tensor([[vocab[c] for c in prefix]])
        start = perf_counter()
        for i in range(count):
            new_token = model(seq)[:, -1, :].argmax(-1, keepdim=True)
            seq = torch.cat([seq, new_token], dim=1)
            if i == 0:
                first_ms = (perf_counter() - start) * 1000
        return "".join(alphabet[i] for i in seq[0].tolist()), first_ms, (perf_counter() - start) * 1000

    print(json.dumps({"torch": torch.__version__, "machine": platform.machine(), "device": "cpu", "seed": 7}))
    print(json.dumps({"before_loss": round(loss(probe).item(), 4), "before_output": generate("agent ", 12)[0]}))
    for step, batch in enumerate(batches, 1):
        optimizer.zero_grad()
        loss(batch + offsets).backward()
        optimizer.step()
        if step in {25, 50, 100}:
            print(json.dumps({"step": step, "probe_loss": round(loss(probe).item(), 4)}))
    model.eval()
    print(json.dumps({"after_output": generate("agent ", 12)[0]}))
    for prefix in ("agent ", TEXT + "agent "):
        generate(prefix, 12)
        samples = [generate(prefix, 12) for _ in range(7)]
        print(json.dumps({"input_tokens": len(prefix), "output_tokens": 12,
                          "first_ms_median": round(median(row[1] for row in samples), 3),
                          "total_ms_median": round(median(row[2] for row in samples), 3)}))


if __name__ == "__main__":
    main()

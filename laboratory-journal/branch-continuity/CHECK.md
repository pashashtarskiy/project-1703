# Verify and reproduce / Проверить и повторить

The archive contains entirely fictional histories, frozen prompts, answer keys, exact runner, raw completion records with hashes and slot-erasure receipts, scores and calculation code. It contains no personal diaries, no private conversations, no credentials and no model weights or executables.

Архив содержит вымышленные истории, зафиксированные запросы и эталоны, программу запуска, полные ответы, хеши, квитанции очистки слота и код расчётов. Личных дневников, переписок, ключей, весов и бинарных файлов в архиве нет.

```sh
sha256sum -c SHA256SUMS.txt
unzip BC-001-evidence.zip -d BC-001
cd BC-001
python3 verify.py
python3 score.py
```

Python 3, no dependencies. Verification recomputes the frozen file hashes, checks prompt and answer hashes, recorded slot erasures, order, matched input-token counts, and all score rows. An independent counting pass uses the exported CSV to reproduce joint family counts. It cannot certify consciousness or independently attest the model's internal state. The original freeze manifest SHA-256 was `d18fee7d9bf0dded5ae82d5457f8287cfdb101ada29c37068c548c19c10d33b3`, recorded locally before inference, not independently notarized.

## Independent inference / Независимый повтор генерации

In a fresh directory, copy `PROTOCOL.md`, `cases.py`, `run.py`, `score.py`, `verify.py` from the extracted archive, retaining the original archive untouched. Use pinned public model/runner (Linux x64 CPU, about 1.1 GB + 25 MB). No API key or paid service required.

```sh
mkdir -p runtime slots
curl -fL -o runtime/runtime.tgz https://github.com/ggml-org/llama.cpp/releases/download/b13692/llama-b13692-bin-ubuntu-x64.tar.gz
curl -fL -o runtime/qwen.gguf https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf
printf '%s\n' 'c205ccd24b278851c89286a8a9dd1c09bcbd382f94e11581ad0f4697b26ba4c4  runtime/runtime.tgz' '6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e  runtime/qwen.gguf' | sha256sum -c
(cd runtime && tar -xzf runtime.tgz)
runtime/llama-b13692/llama-server --model runtime/qwen.gguf --host 127.0.0.1 --port 8895 --parallel 1 --ctx-size 4096 --threads 1 --threads-batch 1 --no-context-shift --cache-ram 0 --no-cache-idle-slots --no-webui --slots --slot-save-path "$PWD/slots/" &
srv=$!
trap 'kill "$srv" 2>/dev/null || true' EXIT
# bounded startup wait
for i in $(seq 1 30); do if curl -sf http://127.0.0.1:8895/health >/dev/null; then break; fi; sleep 1; done
curl -sf http://127.0.0.1:8895/health
python3 -u run.py
python3 score.py --write
python3 verify.py
```

A repeat may differ. Keep its own frozen manifest, raw inputs/outputs and scores. The original evidence is not replaced by a repeat. The two copies in this study are independent text-only model sessions, with hand-authored divergent branch records, not two persistent agents writing their own diaries.

Optional post-hoc diagnostic (does not replace locked scores):

```sh
python3 diagnostic.py
```

This accepts only two bare letters separated by whitespace and rejects all other malformed replies. All 12 per-arm trials remain in denominators. The diagnostic was written after the run. The published `diagnostic.json` records its separate outcome.

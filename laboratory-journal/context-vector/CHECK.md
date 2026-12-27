# Reproduce / Воспроизвести

The ZIP contains synthetic cases, the frozen protocol, runner, complete prompt and raw completion journal with erase receipts and hashes, fixed keys, scores, and verification code. No model weights, executable binaries, private user material or account credentials are included.

Архив включает только вымышленные задачи, замороженный протокол, программу, полные запросы и ответы с квитанциями очистки и хешами, фиксированные эталоны, баллы и скрипты. Весов модели, исполняемых файлов, личных материалов и учётных данных нет.

## Verify published evidence / Проверка опубликованной записи

```sh
sha256sum -c SHA256SUMS.txt
unzip CV-001-evidence.zip -d CV-001
cd CV-001
python3 verify.py
python3 score.py public
```

Python 3 standard library only. `verify.py` checks the six pre-run hashes, the frozen ordering, all 49 prompt and completion hashes, the recorded erasures and deterministic scores. It independently counts paired transitions from the exported CSV. It does not rerun inference or certify hidden model state. The original freeze manifest SHA-256 is `bf0a7d4137f609b09d34675433f867f2d3b5edd6bbede249c08762f1877b5264`. This was recorded locally before inference, not a timestamp notarized by a third party.

## Independent inference repeat / Повтор генерации

Start from a fresh extracted copy. Preserve the published `public/` directory; copy only `PROTOCOL.md`, `cases.py`, `run.py`, `score.py`, and `verify.py` into a separate empty directory. Download pinned public model/runner (approximately 1.1 GB and 25 MB), verify SHA-256, then run a loopback-only server in the same execution environment. Linux x64; no API key or paid account needed.

```sh
mkdir -p runtime slots
curl -fL -o runtime/runtime.tgz https://github.com/ggml-org/llama.cpp/releases/download/b13692/llama-b13692-bin-ubuntu-x64.tar.gz
curl -fL -o runtime/qwen.gguf https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf
printf '%s\n' 'c205ccd24b278851c89286a8a9dd1c09bcbd382f94e11581ad0f4697b26ba4c4  runtime/runtime.tgz' '6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e  runtime/qwen.gguf' | sha256sum -c
(cd runtime && tar -xzf runtime.tgz)
runtime/llama-b13692/llama-server --model runtime/qwen.gguf --host 127.0.0.1 --port 8894 --parallel 1 --ctx-size 4096 --threads 1 --threads-batch 1 --no-context-shift --cache-ram 0 --no-cache-idle-slots --no-webui --slots --slot-save-path "$PWD/slots/" &
srv=$!
trap 'kill "$srv" 2>/dev/null || true' EXIT
# Wait for the server to be ready (HTTP /health status ok).
until curl -sf http://127.0.0.1:8894/health >/dev/null; do sleep 1; done
python3 -u run.py
python3 score.py public --write
python3 verify.py
```

The published journal remains the original run; a new run may differ by hardware or runtime details. Compare prompt hashes and all scores, retain all deviations. Do not expect identical output as a condition of successful replication. In particular, the record-ID field was anchored on R4 in the original pilot; do not silently change the example or target after seeing results. A corrected test requires its own separate pre-frozen protocol.

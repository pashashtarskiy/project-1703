# Verification / Проверка CI-002

The public evidence contains only new, entirely fictional cases and machine-produced trial records. No private chat, source stories, credentials, weights, executable binaries or personal data. The archive is not the earlier CI-001 data.

Архив содержит только новые вымышленные случаи и журналы ответов. Личных чатов, исходных историй, ключей, весов и бинарных файлов нет. Это не исходные данные CI-001.

## Recalculate without a model / Пересчитать без модели

Python 3 standard library only. / Только стандартная библиотека Python 3.

```sh
sha256sum -c SHA256SUMS.txt
unzip CI-002-evidence.zip -d CI-002
cd CI-002
sha256sum -c public/PRE_RUN_SHA256SUMS.txt
python3 score.py
```

The scorer checks frozen inputs and their hashes, exact ordering, paired tokenizer counts, recorded slot erasures, raw response integrity, and regenerates the CSV and summary byte-for-byte. The lock is locally recorded before generation, not independently timestamped. These checks are not a remote attestation of the model's internal state.

Проверяются замороженные материалы, порядок, равенство числа токенов, записанные квитанции очистки слота, хеши ответов, повторно воспроизводятся CSV и итоговая сводка. Протокол зафиксирован локально, независимого удостоверения времени нет. Это не доказательство внутреннего состояния модели.

## Repeat generation / Повторить генерацию

Create a fresh directory, copy `PROTOCOL.md`, `cases.py`, `run.py`, `score.py` from the extracted archive (do not overwrite originals). Use pinned public packages on Linux x64; download about 1.1 GB + 25 MB. No paid API or key. Use a fresh loopback port if occupied.

```sh
mkdir -p runtime slots
curl -fL -o runtime/runtime.tgz https://github.com/ggml-org/llama.cpp/releases/download/b13692/llama-b13692-bin-ubuntu-x64.tar.gz
curl -fL -o runtime/qwen.gguf https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/91cad51170dc346986eccefdc2dd33a9da36ead9/qwen2.5-1.5b-instruct-q4_k_m.gguf
printf '%s\n' 'c205ccd24b278851c89286a8a9dd1c09bcbd382f94e11581ad0f4697b26ba4c4  runtime/runtime.tgz' '6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e  runtime/qwen.gguf' | sha256sum -c
(cd runtime && tar -xzf runtime.tgz)
runtime/llama-b13692/llama-server --model runtime/qwen.gguf --host 127.0.0.1 --port 18012 --parallel 1 --ctx-size 4096 --threads 1 --threads-batch 1 --no-context-shift --cache-ram 0 --no-cache-idle-slots --no-webui --slots --slot-save-path "$PWD/slots/" &
srv=$!
trap 'kill "$srv" 2>/dev/null || true' EXIT
for i in $(seq 1 45); do if curl -sf http://127.0.0.1:18012/health >/dev/null; then break; fi; sleep 1; done
curl -f http://127.0.0.1:18012/health
CI002_RUNTIME="$PWD/runtime" python3 -u run.py
python3 score.py --write
python3 score.py
```

Keep a new freeze and raw data if repeating. A repeat may differ. Never replace the original trial by rerunning. / При повторе сохраните новый манифест и сырой журнал. Результат может различаться; не заменяйте оригинальный прогон повтором.

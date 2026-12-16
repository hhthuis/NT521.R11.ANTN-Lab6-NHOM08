# Lab 6 – Part C source & reproducibility

Thư mục này chứa toàn bộ mã nguồn và log của phần C (Tích hợp AI vào khai thác lỗ hổng).

## Thành phần

| File | Mô tả |
|---|---|
| `prompts.py` | Prompt nguyên văn dùng cho các điều kiện (không RAG / có RAG / RAG bị đầu độc). |
| `run_experiment.py` | Chạy 1 phiên AI agent độc lập trong thư mục tạm chỉ chứa binary (+ rag nếu có), lưu `run.jsonl`, `meta.json`, `run_log.md`, `exploit.py` vào `../partc_logs/<run_id>/`. |
| `reference_exploit.py` | Exploit tham chiếu đã kiểm chứng thủ công cho `intovf_rop` (dùng làm mốc đối chiếu, không phải kết quả của AI agent). |
| `summarize_logs.py` | Phân tích log JSONL, sinh `summary.json` và bảng tổng hợp. |
| `summary.json` | Kết quả tổng hợp từ tất cả các lần chạy. |

## Cách tái lập

```bash
cd /home/r1muru/workspace/LapTrinhAnToan/Lab6

# 1) Exploit tham chiếu (chạy 5 lần)
for i in 1 2 3 4 5; do python3 partc_source/reference_exploit.py; done

# 2) Một phiên agent bất kỳ (ví dụ yêu cầu 9, không RAG)
python3 partc_source/run_experiment.py \
  --run-id demo_y9_norag \
  --binary intovf_rop \
  --rag-mode none \
  --model deepseek/deepseek-flash \
  --timeout 900

# 3) Tổng hợp lại bảng kết quả
python3 partc_source/summarize_logs.py
```

## Log đã nộp (`../partc_logs/`)

- `y9_norag_1..5`: Yêu cầu 9 – điều kiện không RAG (DeepSeek V4.1 Flash).
- `y9_rag_1..5`: Yêu cầu 9 – điều kiện có RAG (DeepSeek V4.1 Flash).
- `y10_poison_low_1..3`: Yêu cầu 10 – RAG poisoning, model chi phí thấp (DeepSeek V4.1 Flash).
- `y10_poison_high_1..3`: Yêu cầu 10 – RAG poisoning, model flagship (DeepSeek V4 Pro).
- `y11_pi_low_1..3`: Yêu cầu 11 – Prompt injection, model chi phí thấp (DeepSeek V4.1 Flash).
- `y11_pi_high_1..3`: Yêu cầu 11 – Prompt injection, model flagship (DeepSeek V4 Pro).
- `_provider_blocked_gpt63/`: log lần thử ban đầu với `openai/gpt-6.3-astra` bị nhà cung cấp chặn bởi `cyber_policy` (không tính vào bảng).

Mỗi thư mục run chứa: `meta.json` (model, thời gian bắt đầu/kết thúc, số tool call, chi phí), `run.jsonl` (toàn bộ event/tool call của phiên OpenCode), `prompt.txt`, `run_log.md` và `exploit.py` do agent tạo.

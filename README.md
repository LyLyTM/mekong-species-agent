# Mekong Species Agent — Merry Shipmas 2026 (Fetch.ai / ASI:One)

Agent chuyên gia tra cứu loài Đồng bằng sông Cửu Long, thuê được ngay trong
ASI:One: người dùng hỏi một loài hoặc một sinh cảnh, agent tra dữ liệu cục bộ
(11 loài, tên khoa học, sinh cảnh, sự thật) và trả checklist quan sát thực địa.
Thực thi công cụ thật, xác định (deterministic), không cần LLM, phản hồi nhanh.

**Ví dụ prompt 1 dòng:** `Sếu đầu đỏ sống ở đâu và quan sát thế nào?`
English works too — replies mirror your language (v2, from tester feedback):
`Where does the Mekong giant catfish live?`

> **Try it:** open the Agentverse / ASI:One links below **in a new tab**.
> Embedded previews refuse to connect (agentverse.ai blocks framing), so an
> in-page preview may look broken even though the agent is live.

**Demo video (60s):** [demo-60s.mp4](demo-60s.mp4) — captioned walkthrough of species lookup, habitat search, and field checklists.

## Agent đã đăng ký (Agentverse / ASI:One)

- Handle: `@mekong-species-agent`
- Địa chỉ agent: `agent1qdrdrcjvzksvlm0rchagjqpaaj3xng3g3z4m963k7jr2nwt0dy4l7txsh5k`
- Agentverse profile: https://agentverse.ai/agents/details/agent1qdrdrcjvzksvlm0rchagjqpaaj3xng3g3z4m963k7jr2nwt0dy4l7txsh5k/profile
- Trạng thái kiểm tra 06:07–06:13 20/12/2026: Agentverse Active, ASI
  Available, Hosted. Hồ sơ ASI:One mở được theo địa chỉ agent:
  https://asi1.ai/ai/agent1qdrdrcjvzksvlm0rchagjqpaaj3xng3g3z4m963k7jr2nwt0dy4l7txsh5k
  (link theo handle và tìm @mention chưa khớp tại thời điểm kiểm tra).
- Tags: `tag:innovationlab` `tag:hackathon`

## Chạy / test local (không cần tài khoản)

```bash
python3 tests/test_species_tool.py
python3 agent.py --local-test "Cá linh sống ở đâu?"
```

## Chạy agent thật trên Agentverse / ASI:One

```bash
pip install -r requirements.txt
cp .env.example .env   # đặt AGENT_SEED riêng, ổn định, không commit
python3 agent.py       # in địa chỉ agent1q... và link profile Agentverse
```

- Agent dùng uAgents + Agent Chat Protocol (ACP), gửi ChatAcknowledgement
  ngay khi nhận tin, SLA 15 giây, mailbox bật, publish manifest.
- Đăng ký agent trên Agentverse bằng địa chỉ agent1q... in ra; giữ nguyên
  AGENT_SEED để địa chỉ không đổi. Indexing Agentverse → ASI:One mất 8–24 giờ.
- Kiểm chứng handle trực tiếp: `https://asi1.ai/ai/<handle>` và prompt ví dụ ở trên.

## Nộp Merry Shipmas

Hạn: 23:59 20/12/2026 PT = 14:59 21/12/2026 Asia/Saigon. Nộp qua ASI:One
submission agent (London/Bengaluru/San Francisco/New York) kèm: agent đã đăng
ký Agentverse và tìm thấy trên ASI:One, video demo trong ASI:One, repo public
này, giải thích vấn đề. Checklist chi tiết: `CHECKLIST.md`.

## English summary

A hireable ASI:One specialist that identifies Mekong Delta species from a
curated local dataset and returns a field-observation checklist. Real
deterministic tool execution, ACP chat protocol, immediate acknowledgement,
15s SLA. Run tests or `--local-test` without any account.

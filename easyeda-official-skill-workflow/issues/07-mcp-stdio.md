# 07: MCP stdio 接線

**What to build:** 將官方 CLI `--mcp stdio` 接入 omp（mcp mount），做一個實際工具 call 並存 JSON 證據。http 模式唔開；如要開只綁 127.0.0.1 ＋ token，並另問 Wed。

**Blocked by:** 05；MCP 啟動要 Wed 另行批准。

**Status:** deferred（2026-12-26 Wed：07 not now，用 CLI 已夠）

- [ ] — Wed 決定現階段唔開 MCP stdio／http；用 `eep` CLI（headless）已足夠
- [x] 未批准唔開 http 模式（`eep --mcp --help` 已讀：stdio；http 需 --host 127.0.0.1 --port 3030 --token）
- [x] 風險記錄：CLI 全權限（可讀寫本地檔），只寫 project 目錄；http 只綁 localhost + token
- 重開條件：Wed 日後批 `/easyeda` 改用 MCP stdio

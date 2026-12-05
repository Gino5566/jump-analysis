# PROGRESS

## 做到哪裡

- 2026-12-05:建立專案骨架(PLAN.md、CLAUDE.md、notes/、prototype/、.gitignore),git init 完成。
- 2026-12-05:`prototype/flight_time.py` 完成,13 個單元測試全過(含 PLAN.md 驗證案例 0.756 s → 0.70 m、誤差表趨勢)。venv 目前只裝 pytest。

## 下一步

- 檢查點 C:`prototype/metrics.py` + 單元測試(夾角、濾波、速度、比例尺,用合成測資)。
- 檢查點 D、E:`inspect_video.py`、`pose_extract.py`(需要測試影片才能實際驗證)。
- 使用者待辦:確認 PLAN.md「開工前要確認」清單(手機型號與慢動作 fps、跳躍類型、場地、腳架)。
- 使用者待辦:拍 3–5 跳 + 一次落球測試,影片放進 `prototype/videos/`。

## 還沒解決的問題

- 這台電腦只有 Python 3.13.5,MediaPipe 是否支援 3.13 待查(檢查點 E 查官方文件時確認;不支援就兩台都裝 3.12 重建 venv)。

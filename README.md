# 跳躍分析 Android App

從側面拍攝的慢動作影片量出跳躍高度與起跳技術指標,存成歷史紀錄看趨勢。個人用、全離線。

完整計畫見 [PLAN.md](PLAN.md),目前進度見 [PROGRESS.md](PROGRESS.md),技術筆記在 [notes/](notes/)。

## 專案結構

| 路徑 | 內容 |
| --- | --- |
| `prototype/` | 階段 0:Python 演算法驗證(桌機) |
| `notes/` | 以問題為單位的技術筆記 |
| (之後)`app/` | Android 專案(Kotlin + Jetpack Compose),階段 1 起建立 |

## 開發環境

兩台電腦輪流開發,版本需一致:

| 項目 | 版本 |
| --- | --- |
| Python | 3.13.5(暫定;若 MediaPipe 不支援 3.13 則改 3.12,見 PROGRESS.md) |
| Android Studio | 待階段 1 補上 |
| Android SDK | 待階段 1 補上 |

Python 環境建立步驟見 `prototype/README.md`。

## 每次開工

1. `git pull`
2. 讓 Claude Code 先讀 `PLAN.md`、`CLAUDE.md`、`PROGRESS.md`
3. 結束前更新 `PROGRESS.md`,commit 並 push

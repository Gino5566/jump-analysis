# prototype — 階段 0:演算法驗證(桌機 Python)

目的:在投入 Android 開發前,驗證(1)影片時間基準可信、(2)姿態估計在高速畫面上夠準。驗收條件見 `../PLAN.md` 階段 0。

## 環境建立(每台電腦各做一次)

```powershell
cd prototype
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Python 版本:3.12(MediaPipe 支援範圍內,兩台需一致)。

## 腳本

| 腳本 | 用途 |
| --- | --- |
| `inspect_video.py` | 印出幀數、每幀時間戳、檔頭幀率,判斷慢動作檔時間戳是否被拉長 |
| `flight_time.py` | 離地幀、落地幀、拍攝幀率 → 滯空時間與高度 |
| `pose_extract.py` | MediaPipe Pose Landmarker 逐幀跑,輸出關節點 JSON + 疊骨架影片 |
| `metrics.py` | 從關節點 JSON 算出各姿態指標 |

測試:`pytest`(在 prototype/ 下執行)。

## 測試影片

放在 `videos/`(不進 repo,兩台電腦各放一份或用雲端硬碟同步):

- 3–5 次跳躍,依 PLAN.md 拍攝規範(正側面、240 fps 優先、腳架固定)
- 一次落球測試:從 1.00 m 放下一顆球,理論落地時間 0.452 秒

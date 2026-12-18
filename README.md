# Maison Levain ｜ 3D 麵包店導覽

點選房間走進巴黎麵包店，試著開門、切換燈光、查看烤箱，再到櫃檯挑選麵包。

![Maison Levain 麵包店模型與房間標記](docs/cover.jpg)

## 在電腦上執行

下載並解壓縮專案，在含有 `index.html` 的資料夾內執行以下指令。

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

用支援 WebGL 的瀏覽器開啟 [本機網站](http://127.0.0.1:8000/)。此版本從 `assets/` 載入照片與影片，並從 unpkg 載入 MP4Box.js 0.5.2 解碼影片。若需要離線使用，請產生下方的單檔版。

| 操作 | 功能 |
| --- | --- |
| 3D view、Walk、Plan | 切換立體模型、室內導覽、樓層平面圖 |
| W、S 或滑鼠滾輪 | 沿導覽路線前進或後退 |
| A、D 或拖曳 | 調整視角 |
| 點選商品圓點 | 查看商品並加入購物盒 |

購物盒僅供互動展示，沒有串接實際訂單或付款服務。

## 產生單檔版

在相同資料夾執行以下指令，只需要 Python 3 的標準函式庫。

```sh
python3 build.py
```

腳本會將網站、81 張不同解析度的 WebP 圖片、6 段 MP4 影片及播放器程式打包，寫入上一層資料夾的 `Maison-Levain.html`，若有同名檔案會覆寫。檔案約 115 MiB，超過 GitHub 一般 Git 檔案的 100 MiB 限制，因此儲存庫保留分檔素材和建置腳本。

## 來源及授權

本專案以 [MotionSites 的 Bakery Tour](https://github.com/Motionsites-AI/bakery-tour) 為基礎，保留原版英文介面、照片、影片與 [製作提示](PROMPT.md)，並加入單檔版建置腳本。

- 原作與素材採用 [MIT 授權](LICENSE)，© 2026 MotionSites。
- 隨附的 [MP4Box.js](https://github.com/gpac/mp4box.js) 0.5.2 依[原授權條款](LICENSE-mp4box)散布。

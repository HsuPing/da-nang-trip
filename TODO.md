# 峴港行程頁 TODO

給 Claude Code：每次開工先讀這份，照順序實作，做完把項目打勾並 commit。不要改行程事實內容，不要放訂位代號、簽證碼、卡號等敏感資訊。所有地點連結必須是 Google Maps 店家頁（/maps/place/），禁止搜尋連結。

## 待辦

- [ ] 修正 Nguyen Spa 連錯店：頁面寫「竹子建築有名、2 小時約 110 萬」，但連結過去的店只有 6 則評論，內容是洗頭、價格優惠，看起來是社區小店。IG 原文那家是 Nguon Spa（81 Hoàng Kế Viêm，竹子造型大門），不是 Nguyen Spa。請把頁面和地圖 marker 的 Nguyen Spa 換成 Nguon Spa，補正確地址、營業時間、熱門方案和價格（查證，查不到寫「價格未查證」），正確連結（宏明哥已查證，2026-12-29）：https://www.google.com/maps/place/Nguon+Spa+Da+Nang+-+Ngu%E1%BB%93n+Ho%C3%A0ng+K%E1%BA%BF+Vi%C3%AAm/@16.0489739,108.2415206,1099m/data=!3m2!1e3!4b1!4m6!3m5!1s0x314219f0f5d947c9:0x4a4e64ac0562cb20!8m2!3d16.0489688!4d108.2440955!16s%2Fg%2F11nxt7hql2 （81 Hoàng Kế Viêm，五行山區，09:00–00:00，5.0 分 9,974 則評論，離住宿近）。

- [ ] 鞋店上地圖：LOBO Sneaker、Sneaker Center、Foot Locker 已加進頁面「鞋店」區（宏明哥，2026-12-29），請加地圖 marker，歸購物類或新分類，座標從頁面連結取，popup 格式一致。

- [x] 新地點上地圖：Pizza 4P's 兩間分店歸美食類，Herbal Spa、Nguyen Spa、Nhựa Pro Barber Shop 歸按摩/洗頭類。座標從頁面現有 Google Maps 連結取，不要猜。popup 格式跟現有一致（名稱、分類、店家連結）。圖例加分類或併入現有分類，要看得懂。做完附手機版截圖確認 marker 沒擠在一起。

- [x] 每家吃飯和按摩地點補上熱門品項和價格：
  - 範圍：頁面上所有餐廳（廣南麵、鹽咖啡、越南煎餅、米紙豬肉捲、魚板米線、海鮮三家、會安法國麵包兩家、Pizza 4P's 兩間）和按摩/洗頭（빨간그네 다낭、Herbal Spa、Nguyen Spa、Nhựa Pro）。
  - 每家列 2–4 個熱門品項＋價格（VND，附約 NT$ 換算，匯率用頁面現有匯率）。
  - 價格來源要查證（Google Maps 菜單照片、官網、近期評論），查不到就寫「價格未查證」不要編。標註查證日期。
  - 呈現方式跟現有卡片風格一致，手機好讀；價格不要喧賓奪主，店名和連結仍是主角。
  - 按摩類列主要方案（60/90/120 分鐘）和價格；洗頭/做臉列套餐內容和價格。

## 已完成

- [x] UI 重做：sticky 導覽、今日高亮、店家直達連結、關鍵資訊卡、時間軸、費用分攤、天氣、深色模式（Claude，2026-12-28）
- [x] 地圖總覽：Leaflet 地圖、依天數分色 marker、popup 店家連結、圖例篩選（Claude，2026-12-29）
- [x] 新增 Mộc Quán 海鮮、SKY36、New Golden Pine 夜生活、抵達日換錢 Hiệu Vàng Tâm Thịnh Lợi Mai（宏明哥，2026-12-28）
- [x] 新增 Pizza 4P's、Herbal Spa、Nguyen Spa、Nhựa Pro 清單（宏明哥，2026-12-29）

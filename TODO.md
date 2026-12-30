# 峴港行程頁 TODO

給 Claude Code：每次開工先讀這份，照順序實作，做完把項目打勾並 commit。不要改行程事實內容，不要放訂位代號、簽證碼、卡號等敏感資訊。所有地點連結必須是 Google Maps 店家頁（/maps/place/），禁止搜尋連結。

## 待辦

- [x] 鞋店改順路版：頁面現有三家（LOBO、Sneaker Center、Foot Locker）都在機場西邊，行程不順路。原則：所有地點以順路為主（住宿或當天吃飯地點附近）。請把住宿步行範圍這三家加進鞋店區（原有三家保留，寧可多寫不要少寫，順路的排前面並標步行時間），地圖 marker 一起加，座標從連結取：
  - Eric Shoes：132 Đỗ Bá，步行約 7 分鐘，4.8 分（473 則），08:00–22:00。https://www.google.com/maps/place/Eric+Shoes+-+Gi%C3%A0y+th%E1%BB%83+thao+%C4%90%C3%A0+n%E1%BA%B5ng/data=!4m7!3m6!1s0x31421972dfc7b8ff:0xe73897fc428af3d6!8m2!3d16.0510384!4d108.2433683!16s%2Fg%2F11rv0b4cfr
  - VN Store Sneaker：106 Nguyễn Văn Thoại，步行約 12 分鐘，4.7 分（180 則），09:00–23:00。https://www.google.com/maps/place/VN+Store+Sneaker/data=!4m7!3m6!1s0x314217ce0391dec9:0x30a6e1430cbce822!8m2!3d16.0546202!4d108.2412513!16s%2Fg%2F11fn1w8m7y
  - WORLD SHOES：03 Lã Xuân Oai，步行約 5 分鐘，5.0 分（28 則），10:00–22:00。https://www.google.com/maps/place/WORLD+SHOES/data=!4m7!3m6!1s0x314217e3ac888fdf:0xea41126b78528c55!8m2!3d16.0505383!4d108.2478759!16s%2Fg%2F11z_v8n4f3
  - 註記：12/30 午餐 Mì Quảng 在 An Thượng 區，吃完順路買鞋。

- [x] 新增「等按摩的海灘酒吧」：12/30 晚上睿睿和宏明去 빨간그네 다낭 按摩，阿平跟小曹在附近等。請把這三家加進頁面（12/30 行程或夜生活區皆可）並標地圖 marker，歸夜生活類，座標從連結取，popup 格式一致：
  - East West Brewing（精釀啤酒，離按摩店最近）：1A Võ Nguyên Giáp，08:00–00:00，4.6 分。https://www.google.com/maps/place/East+West+Brewing+-+Da+Nang/@16.0675642,108.2434245,17z/data=!3m1!4b1!4m6!3m5!1s0x31421770b44cd3ad:0xcb9b73ddd3d8161!8m2!3d16.0675591!4d108.2459994!16s%2Fg%2F11sdc6n6t_
  - Esco Beach（沙灘酒吧）：Lô 12 Võ Nguyên Giáp，08:00–00:00，4.6 分。https://www.google.com/maps/place/Esco+Beach,+Bar+Lounge+%26+Restaurant/@16.0659315,108.2434348,17z/data=!3m1!4b1!4m6!3m5!1s0x314217a3b04f5fbb:0x2b366b654ca8ffc4!8m2!3d16.0659264!4d108.2460097!16s%2Fg%2F11ll5sqxhh
  - Maia Beach Bar（住宿那側）：284 Võ Nguyên Giáp，07:00–01:00，4.7 分。https://www.google.com/maps/place/Maia+Beach+Bar/@16.0517024,108.246048,17z/data=!3m1!4b1!4m6!3m5!1s0x314217d2932b0a43:0x92ab56a56b7cc155!8m2!3d16.0516973!4d108.2486229!16s%2Fg%2F11swv0gwtl

- [x] 修正 Nguyen Spa 連錯店：頁面寫「竹子建築有名、2 小時約 110 萬」，但連結過去的店只有 6 則評論，內容是洗頭、價格優惠，看起來是社區小店。IG 原文那家是 Nguon Spa（81 Hoàng Kế Viêm，竹子造型大門），不是 Nguyen Spa。請把頁面和地圖 marker 的 Nguyen Spa 換成 Nguon Spa，補正確地址、營業時間、熱門方案和價格（查證，查不到寫「價格未查證」），正確連結（宏明哥已查證，2026-12-29）：https://www.google.com/maps/place/Nguon+Spa+Da+Nang+-+Ngu%E1%BB%93n+Ho%C3%A0ng+K%E1%BA%BF+Vi%C3%AAm/@16.0489739,108.2415206,1099m/data=!3m2!1e3!4b1!4m6!3m5!1s0x314219f0f5d947c9:0x4a4e64ac0562cb20!8m2!3d16.0489688!4d108.2440955!16s%2Fg%2F11nxt7hql2 （81 Hoàng Kế Viêm，五行山區，09:00–00:00，5.0 分 9,974 則評論，離住宿近）。

- [x] 鞋店上地圖：LOBO Sneaker、Sneaker Center、Foot Locker 已加進頁面「鞋店」區（宏明哥，2026-12-29），請加地圖 marker，歸購物類或新分類，座標從頁面連結取，popup 格式一致。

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

- [x] 新增越式洗頭（女生服務）與 BUBBLE WASH，修正 Nhựa Pro 分類：Nhựa Pro 是理髮店（barber），不是越式洗頭，頁面分類/描述請更正（保留，寧可多寫）。新增以下越式洗頭養生店到按摩/洗頭區並標地圖 marker，座標從連結取，價格查證不到寫「價格未查證」：
  - LaLien Spa：Lô 21 An Thượng 34，09:00–01:30，4.9 分（863 則），洗頭養生＋全身按摩，女性業主。https://www.google.com/maps/place/LaLien+Spa+-G%E1%BB%99i+D%C6%B0%E1%BB%A1ng+Sinh-Massage+body/data=!4m7!3m6!1s0x314217e4ad681411:0x73db6fc723a6356d!8m2!3d16.0501298!4d108.2465922!16s%2Fg%2F11y4lt7y65
  - Yến Nhi Beauty：31 An Thượng 21，12:00–23:00，4.9 分（105 則），老闆娘親自洗頭＋肩頸按摩。https://www.google.com/maps/place/Ti%E1%BB%87m+G%E1%BB%99i+%C4%90%E1%BA%A7u+%C4%90%C3%AAm+%C4%90%C3%A0+N%E1%BA%B5ng+-+Y%E1%BA%BFn+Nhi+Beauty/data=!4m7!3m6!1s0x3142175983db0a81:0xc0ae7ebe7d44a17c!8m2!3d16.0524985!4d108.2394283!16s%2Fg%2F11z5_p7854
  - Maha Spa：26 Nguyễn Văn Thoại，09:00–22:30，4.9 分（2,394 則），14 步驟洗頭，約 ₫100–200K。https://www.google.com/maps/place/Maha+Spa+-+Massage,+Facial,+Shampoo/data=!4m7!3m6!1s0x3142174c67ecb6f9:0xabb6f3b4dc1bd351!8m2!3d16.0538296!4d108.2386671!16s%2Fg%2F11ltnt040w
  - Nị Spa：35/31 Đình Nghệ，5.0 分（93 則），洗頭＋頸肩按摩。https://www.google.com/maps/place/N%E1%BB%8B+Spa+-+Seventh+Heaven+%C4%90%C3%A0+n%E1%BA%B5ng+-+G%E1%BB%99i+%C4%91%E1%BA%A7u+d%C6%B0%E1%BB%A1ng+sinh+%28+c%C6%A1+s%E1%BB%9F+2%29/data=!4m7!3m6!1s0x3142171121ff966b:0xc38cb3a66d3493d7!8m2!3d16.0664019!4d108.2435368!16s%2Fg%2F11zctz728l
  - BUBBLE WASH（韓式搓澡理容，女生服務，阿平指定）：26-28 Phạm Văn Đồng，09:00–22:30，4.8 分（1,022 則），搓澡去角質＋掏耳＋修甲，120 分鐘套餐舊評論約 810k VND（現價未查證）。官網 https://bubbledanang.com/page-3 ，地圖 https://www.google.com/maps/place/%EB%95%8C%EB%B0%80%EC%9D%B4+%EC%84%B8%EC%8B%A0+%EC%9D%B4%EB%B0%9C%EC%86%8C+BUBBLE+WASH+%28%EB%8B%A4%EB%82%AD+%EB%B2%84%EB%B8%94+%EC%9B%8C%EC%8B%9C%29/data=!4m7!3m6!1s0x31421946d31fbda7:0x7bdeca317bd2fbc8!8m2!3d16.0704796!4d108.237674!16s%2Fg%2F11kqjkkl5v

- [x] 新增 Vincom Plaza / WinMart 採買點：FB 峴港社團建議不用去韓市場，Vincom 大賣場便宜很多。請加進頁面購物區並標地圖 marker，座標從連結取；12/30 下午換錢在 Trần Phú，韓市場順路逛逛即可，伴手禮採買改 Vincom（1/1 雨天備案）：
  - Vincom Plaza Da Nang：910A Ngô Quyền，10:00–22:00（週末 09:30 開），4.2 分。https://www.google.com/maps/place/Vincom+Plaza+Da+Nang/@16.0714014,108.2299673,17z/data=!3m1!4b1!4m6!3m5!1s0x3142182e92da4189:0x6c81c812834b1bdb!8m2!3d16.0714014!4d108.2299673!16s%2Fg%2F11bv2p83yt
  - WinMart 超市（Vincom 2 樓，明碼標價）：08:00–22:00，4.1 分。https://www.google.com/maps/place/Winmart/@16.0714872,108.230528,17z/data=!3m1!4b1!4m6!3m5!1s0x314219e75e1f9a2d:0x2233ffa5b67e8561!8m2!3d16.0714872!4d108.230528!16s%2Fg%2F11svq_dddq

- [ ] 新增 IG 推薦三家（阿平 2026-12-30 指定，順路優先、寧可多寫）：加進頁面美食區並標地圖 marker，座標從 Google Maps 查證取，不要猜；補熱門品項和價格，查不到寫「價格未查證」：
  - Bếp Cuốn Đà Nẵng（米其林入選，住宿同一條街步行可達）：31-33 Trần Bạch Đằng，10:30–21:00，招牌綜合拼盤（炸雲吞＋炸春捲）、蒜香奶油蝦、越式煎餅。
  - Cộng Cà Phê（椰子咖啡）：An Thượng 6 分店（1 An Thượng 6, Hoàng Kế Viêm，07:00–23:00，離住宿近）＋ Bạch Đằng 河邊分店（96-98 Bạch Đằng，07:00–23:30，下午市區順路），椰子咖啡約 59k–69k VND。
  - Bún Bò Bà Rơi（必比登順化牛肉粉）：5 Phan Thành Tài，價格便宜，中文菜單；營業時間請查證。

- [ ] 新增 Mì Quảng 1A（米米推薦，阿平 2026-12-30 指定）：加進頁面美食區並標地圖 marker，座標從 Google Maps 查證取，店家連結用 place 直達連結不要 search 連結；補熱門品項和價格：
  - Mì Quảng 1A：1A Hải Phòng, Hải Châu（有些地圖標 5 Hải Phòng，同一家），米其林指南 Selected，06:00–21:00。綜合廣南麵（蝦、豬、雞、蛋）約 60,000 VND；蝦豬／雞肉廣南麵約 40,000 VND，加蛋約 45,000 VND；高樓麵約 40,000 VND。

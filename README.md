# Kho hướng dẫn Trophy Hunter VN

Dữ liệu hướng dẫn trophy tiếng Việt cho app **Trophy Hunter VN**. App tải `index.json` để hiện
danh sách game, người dùng chọn game nào thì app tải file của game đó trong `guides/`.

Thêm hoặc sửa hướng dẫn **không cần build lại app**.

## Cấu trúc

```
index.json            danh sách game (tự sinh, đừng sửa tay)
guides/<id>.json      hướng dẫn từng game (schema v1)
tools/build_index.py  tạo lại index.json
```

## Thêm / sửa một game

1. Đặt file vào `guides/`, tên file trùng `game.id` (ví dụ `guides/saros.json`).
2. Khi sửa nội dung, **tăng `game.guide_version` và đổi `game.updated_at`** – app dựa vào đây để báo "Có cập nhật".
3. Đẩy lên nhánh `main`. GitHub Action tự chạy `tools/build_index.py` và commit `index.json`.
   (Chạy tay cũng được: `python tools/build_index.py`.)

Sau khoảng 5 phút (bộ nhớ đệm của GitHub), app sẽ thấy bản mới khi bấm ↻ trong Kho hướng dẫn.

## Mẹo

- `game.np_communication_id` (mã NPWR…) giúp app khớp chắc chắn với game trong thư viện PSN.
- `game.aliases`: các tên khác của game để khớp và tìm kiếm (ví dụ `["GTA 6", "GTA VI"]`).
- Tên trophy (`name`) giữ đúng tiếng Anh như trên PSN để app khớp trạng thái đã đạt.
- Hướng dẫn chưa ai kiểm chứng để `verified: false`.

## Thông báo cập nhật app
`app/latest.json` cho app biết bản mới nhất. Khi ra bản mới: đưa APK lên chỗ tải công khai (vd Google Drive, chia sẻ "Bất kỳ ai có đường liên kết"), rồi sửa `version_code`, `version_name`, `apk_url` (dán link chia sẻ Drive, app tự đổi sang link tải thẳng) và `notes_vi`. App chỉ báo khi `version_code` lớn hơn bản đang cài và có `apk_url` hoặc `page_url`.

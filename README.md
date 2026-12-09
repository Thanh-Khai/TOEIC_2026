# Ôn từ vựng tiếng Anh

Web tĩnh trên GitHub Pages. Bạn chỉ cần thả file của thầy vào thư mục `inbox/`, GitHub tự đọc và cập nhật web.

## Cập nhật hằng ngày (không cần cài gì)
1. Vào repo trên github.com → thư mục `inbox/` → **Add file → Upload files**.
2. Kéo file Word (.docx), PDF (có chữ, không phải ảnh scan) hoặc .txt vào, bấm **Commit changes**.
3. Chờ 1–2 phút (tab **Actions** hiện dấu ✓ xanh), tải lại web là có bộ từ mới.

Tên file chính là tên bộ từ, nên đặt theo dạng `2026-12-01.docx` để dễ sắp xếp. Mỗi dòng trong file có dạng `từ: nghĩa`; dòng không có dấu `:` (ví dụ câu) được gắn vào từ phía trên.

## Cài đặt lần đầu
1. Tạo repo mới trên GitHub, tải toàn bộ nội dung thư mục này lên (nhánh `main`).
2. Vào **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Vào tab **Actions**, chạy workflow **Build & Deploy** (hoặc push thêm một commit). Link web có dạng `https://<tên-github>.github.io/<tên-repo>/`.

## Chạy thử trên máy
```
pip install python-docx
python scripts/build.py
python -m http.server 8000   # mở http://localhost:8000
```
PDF cần cài thêm `poppler-utils` (lệnh `pdftotext`).

## Ghi chú
- Tiến độ "đã thuộc" lưu trong trình duyệt của từng thiết bị (không đồng bộ giữa máy tính và điện thoại).
- `data/vocab.json` được tạo tự động khi deploy, không cần commit.

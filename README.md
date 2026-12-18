# Trang chia sẻ link tải file — hạ an

**Link đang chạy:** https://macpham0012.github.io/haan-files/  
**Repo:** https://github.com/Macpham0012/haan-files (GitHub Pages, nhánh `main` / thư mục gốc)

Website tĩnh hoàn chỉnh, kéo thả là chạy. Giao diện sáng màu kem–đào, danh sách file dạng thẻ (kiểu trang link-in-bio), tối ưu điện thoại.

```
share-page/
├── index.html                  # trang chính (bản sáng)
├── index-dark.html             # bản tối cũ (dự phòng)
├── files/
│   └── StreakTok-VietHoa.apk   # file tải trực tiếp
└── assets/
    ├── avatar-haan.jpg         # avatar chính (logo Ha An neon xanh)
    ├── avatar-cat.png          # avatar mèo trắng (dự phòng)
    ├── avatar-ha.png           # avatar chữ ha (dự phòng)
    ├── thumb-streaktok.png     # thumbnail thẻ StreakTok
    ├── banner-haan-tech.png    # banner công nghệ navy + neon cyan
    ├── qr-zalopay.jpg          # QR ZaloPay (ủng hộ)
    └── bg-winter.jpg           # ảnh nền (đường tuyết mùa đông)
```

## Tính năng trang
- Header: avatar, tên **hạ an**, `@trankhahann09`, 3 icon TikTok / YouTube / Facebook.
- Thẻ file: thumbnail + tên + mô tả + nút **⋮** (Tải APK / Sao chép link tải / Hướng dẫn cài đặt). Bấm vào thân thẻ cũng tải luôn.
- Khung ghi chú hỗ trợ + 2 nút **Copy link trang**, **Chia sẻ trang**.
- Banner cuối trang + sheet hướng dẫn cài đặt 4 bước.

## Đưa lên mạng (miễn phí, không cần code)

### Cách 1 — Netlify Drop (nhanh nhất)
1. Mở https://app.netlify.com/drop
2. Upload file **`share-page.zip`** (trong Download) hoặc kéo cả thư mục `share-page`.
3. Nhận link dạng `https://random-name.netlify.app`.
4. Vào Site settings → Change site name → đổi thành `haan-files` → link: `https://haan-files.netlify.app`
5. Bấm **Claim project / Sign up** để giữ site lâu dài (không đăng nhập có thể bị xoá sau ~24h).

### Cách 2 — GitHub Pages
1. Tạo repo public, upload toàn bộ nội dung thư mục này.
2. Settings → Pages → Deploy from a branch → `main` / `/root`.
3. Link: `https://<username>.github.io/<repo>/`

### Cách 3 — Cloudflare Pages
1. https://pages.cloudflare.com → Create → Upload assets.
2. Kéo thư mục vào, nhận link `*.pages.dev`.

## Thêm file mới
1. Copy file cần chia sẻ vào `files/` (ví dụ `ModGame-v2.apk`).
2. Mở `index.html`, copy một khối `<article class="item">...</article>` trong `#fileList`.
3. Sửa `data-file`, `data-name`, đường dẫn ảnh trong `.thumb`, tiêu đề và mô tả.
4. (Tuỳ chọn) làm thumbnail 256×256 đặt vào `assets/`.
5. Zip lại cả thư mục → upload lại lên host.

## Gắn vào TikTok
- TikTok cá nhân không nhập được link website trong bio → chuyển **tài khoản Doanh nghiệp**.
- Edit profile → Website → dán link trang này.
- Bio: `🎮 Mod game & app | Cập nhật mỗi tuần`

## Lưu ý
- APK nằm cùng thư mục nên tải trực tiếp, không qua trang trung gian.
- File nặng hơn ~25MB nên để trên Google Drive / GitHub Releases rồi sửa `data-file` trỏ ra ngoài.
- Đổi màu chủ đạo: sửa `--card`, `--card-hi`, `--bg1`, `--bg2` trong `:root` của `index.html`.

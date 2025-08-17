# 🎤 Simple Karaoke Player

Ứng dụng karaoke đơn giản với tính năng tự động tạo phụ đề bằng AI Whisper, hỗ trợ phát nhạc và hiển thị lời bài hát theo thời gian thực.

## ✨ Tính Năng Chính

### 🎵 Phát Karaoke
- Phát file nhạc với hiển thị lời bài hát đồng bộ
- Hỗ trợ nhiều định dạng âm thanh: MP3, WAV, OGG, M4A
- Hiệu ứng karaoke với highlight từng từ theo thời gian
- Thanh tiến trình và thời gian hiển thị trực quan

### 🤖 Tạo Phụ Đề Tự Động
- Sử dụng OpenAI Whisper AI để tạo file SRT từ file âm thanh
- Hỗ trợ 5 model AI khác nhau (từ nhanh đến chính xác cao)
- Nhận dạng tiếng Việt tự động
- Preview kết quả trước khi sử dụng

### 🎨 Giao Diện Đẹp Mắt
- Màu sắc rực rỡ trong terminal
- Hiệu ứng highlight từng từ khi hát
- Thanh tiến trình hiện đại
- Thông tin trạng thái trực quan

## 📋 Yêu Cầu Hệ Thống

- **Python 3.6+**
- **Terminal hỗ trợ màu sắc**
- **Pygame** (cho phát âm thanh)
- **OpenAI Whisper** (cho tạo phụ đề tự động)
- **NumPy < 2.0** (tương thích với Whisper)

## 🚀 Cài Đặt

### 1. Cài đặt Python Dependencies

```bash
# Cài đặt pygame cho phát âm thanh
pip install pygame

# Cài đặt OpenAI Whisper cho tạo phụ đề
pip install openai-whisper

# Đảm bảo NumPy tương thích
pip install "numpy<2.0"
```

### 2. Chạy Ứng Dụng

```bash
python3 karaoke_simple.py
```

## 🎮 Hướng Dẫn Sử Dụng

### Menu Chính

Khi chạy ứng dụng, bạn sẽ thấy menu với các tùy chọn:

```
📋 KARAOKE PLAYER:
1. 🎵 Chọn nhạc và lời để chạy karaoke
2. 🎤 Tạo file SRT từ nhạc (Whisper AI)
3. 🚪 Thoát
```

### 🎵 Chạy Karaoke (Tùy chọn 1)

1. **Chọn file nhạc**: Ứng dụng sẽ tự động tìm tất cả file âm thanh trong thư mục
2. **Chọn file SRT**: Chọn file phụ đề tương ứng
3. **Xem preview**: Kiểm tra lời bài hát trước khi bắt đầu
4. **Bắt đầu karaoke**: Nhấn 'y' để bắt đầu

**Trong khi karaoke:**
- Từ hiện tại được highlight với màu xanh và ký hiệu ♪
- Thanh tiến trình hiển thị % hoàn thành
- Nhấn **Ctrl+C** để dừng

### 🎤 Tạo File SRT (Tùy chọn 2)

1. **Chọn file nhạc** cần tạo phụ đề
2. **Chọn model AI**:
   - `tiny`: Nhanh nhất, độ chính xác thấp
   - `base`: Cân bằng (khuyến nghị)
   - `small`: Chính xác hơn
   - `medium`: Chính xác cao
   - `large`: Chính xác nhất, chậm nhất

3. **Đợi xử lý**: AI sẽ phân tích file âm thanh (có thể mất vài phút)
4. **Xem preview**: Kiểm tra kết quả
5. **Chạy karaoke ngay**: Tùy chọn chạy karaoke luôn với file SRT vừa tạo

## 📁 Cấu Trúc Thư Mục

```
AppTesst/
├── karaoke_simple.py          # Ứng dụng chính
├── README.md                  # File hướng dẫn này
└── music/                     # Thư mục chứa file nhạc và SRT
    ├── song1.mp3
    ├── song1.srt
    ├── song2.wav
    └── song2.srt
```

## 🎼 Định Dạng File SRT

Ứng dụng hỗ trợ định dạng SRT chuẩn:

```
1
00:00:00,000 --> 00:00:03,200
Dòng lời đầu tiên

2
00:00:03,500 --> 00:00:07,500
Dòng lời thứ hai

3
00:00:08,000 --> 00:00:12,000
Dòng lời thứ ba
```

## 🔧 Khắc Phục Sự Cố

### Lỗi "Numpy is not available"
```bash
# Cài đặt lại NumPy phiên bản tương thích
pip uninstall numpy
pip install "numpy<2.0"
```

### Lỗi "Audio not available"
```bash
# Cài đặt pygame
pip install pygame

# Trên Linux có thể cần:
sudo apt-get install python3-pygame
```

### Whisper không được nhận dạng
```bash
# Cài đặt lại Whisper
pip uninstall openai-whisper
pip install openai-whisper
```

### Màu sắc không hiển thị
- **Windows**: Chạy `color` trong cmd trước khi chạy ứng dụng
- **Linux/Mac**: Đảm bảo terminal hỗ trợ ANSI colors

## 📝 Ví Dụ Sử Dụng

### 1. Tạo Karaoke Cho Bài Hát Mới

1. Copy file nhạc vào thư mục `music/`
2. Chạy ứng dụng: `python3 karaoke_simple.py`
3. Chọn "2" để tạo SRT bằng AI
4. Chọn file nhạc và model AI
5. Đợi AI xử lý và tạo file SRT
6. Chọn "y" để chạy karaoke ngay

### 2. Sử Dụng File SRT Có Sẵn

1. Đặt file nhạc và file SRT cùng tên trong thư mục `music/`
2. Chạy ứng dụng và chọn "1"
3. Chọn file nhạc và file SRT tương ứng
4. Bắt đầu karaoke

## 🎯 Mẹo Sử Dụng

- **Model AI**: Dùng `base` cho tốc độ và chất lượng cân bằng
- **File SRT**: Kiểm tra và chỉnh sửa file SRT sau khi AI tạo để có độ chính xác cao hơn
- **Âm lượng**: Điều chỉnh âm lượng hệ thống trước khi chạy karaoke
- **Terminal**: Sử dụng terminal toàn màn hình để có trải nghiệm tốt nhất

## 🤝 Đóng Góp

Bạn có thể đóng góp bằng cách:
- Báo cáo lỗi qua Issues
- Đề xuất tính năng mới
- Cải thiện code
- Thêm hỗ trợ ngôn ngữ khác

## 📄 Giấy Phép

Dự án này được tạo ra cho mục đích giáo dục và giải trí.

---

**🎵 Chúc bạn có những phút giây thú vị với Simple Karaoke Player! 🎤**

*Được tạo với ❤️ bằng Python và AI Whisper*
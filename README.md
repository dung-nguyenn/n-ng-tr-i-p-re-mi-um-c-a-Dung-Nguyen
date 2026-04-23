# Sky Defender: Agri War

Game bảo vệ nông trại chống côn trùng đột biến viết bằng `pygame`, có hỗ trợ điều khiển bằng tay qua webcam.

## File chính

- `main.py`: khởi tạo ứng dụng và điều phối các màn hình
- `game.py`: gameplay chính cho từng level
- `hand_detection.py`: nhận diện tay bằng OpenCV
- `intro.py`, `story.py`, `level_complete.py`: các màn hình chuyển tiếp
- `TaiNguyen/`: ảnh và tài nguyên hình ảnh
- `AmThanh/`: âm thanh

## Luồng chương trình

1. Khởi tạo `pygame`.
2. Nạp ảnh nền, côn trùng, súng, khói và xu.
3. Hiển thị màn intro.
4. Hiển thị cốt truyện và transition.
5. Chạy lần lượt 3 màn.
6. Sau mỗi màn, hiển thị màn hoàn thành.
7. Xong 3 màn thì quay lại từ đầu.

## Điều khiển

- Di chuột để ngắm.
- Chuột trái để bắn.
- `P` để tạm dừng / tiếp tục.
- `Up` để tăng power.
- `Down` để giảm power.

Nếu webcam khởi động được:

- Vị trí tay sẽ điều khiển hướng ngắm.
- Nắm tay để bắn liên tục.
- Xòe tay để dừng bắn.

## Phụ thuộc

Project hiện dùng:

- `pygame`
- `opencv-python`
- `numpy`

## Chạy game

```powershell
python main.py
```

## Ghi chú kỹ thuật

- Tài nguyên được nạp một lần trong `main.py` rồi truyền sang các module khác.
- `play_game(...)` giữ toàn bộ state của một màn chơi.
- `HandControl` dùng lịch sử ngắn để làm mượt tín hiệu webcam.
- Mã nguồn đang tổ chức theo kiểu script đơn giản, chưa tách thành package.

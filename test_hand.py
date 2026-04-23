#!/usr/bin/env python3
"""Test script để kiểm tra hand detection với MediaPipe"""

import cv2
from hand_detection import HandControl

def test_hand_detection():
    print("Testing MediaPipe hand detection...")

    # Khởi tạo hand controller
    hand_controller = HandControl()

    # Khởi động camera
    if not hand_controller.start_camera():
        print("Không thể khởi động camera!")
        return

    print("Camera started. Press 'q' to quit.")

    while True:
        # Cập nhật frame
        frame = hand_controller.update()

        if frame is not None:
            # Hiển thị frame
            cv2.imshow("Hand Detection Test", frame)

        # Nhấn 'q' để thoát
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Dừng camera
    hand_controller.stop()
    print("Test completed.")

if __name__ == "__main__":
    test_hand_detection()
"""Hand detection via webcam for the fishing game."""

import math

import cv2
import numpy as np


TEXT_FIST = "\u004e\u1eae\u004d - \u0042\u1eae\u004e"
TEXT_OPEN = "\u0058\u00d2\u0045 - \u004b\u0048\u00d4\u004e\u0047 \u0042\u1eae\u004e"


class HandControl:
    def __init__(self):
        self.cap = None
        self.is_fist = False
        self.hand_x = 0.5
        self.hand_y = 0.5
        self.hand_visible = False
        self.prev_fist_state = False
        self.visible_history = []
        self.fist_history = []
        self.smooth_x = 0.5
        self.smooth_y = 0.5
        self.min_area_ratio = 0.03
        self.detected_mask = None

    def start_camera(self):
        try:
            self.cap = cv2.VideoCapture(0)
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            self.cap.set(cv2.CAP_PROP_FPS, 30)
            if not self.cap.isOpened():
                return False
            return True
        except Exception:
            return False

    def find_best_contour(self, mask, min_area):
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            return None
        max_contour = max(contours, key=cv2.contourArea)
        if cv2.contourArea(max_contour) < min_area:
            return None
        return max_contour

    def count_fingers(self, contour):
        hull = cv2.convexHull(contour, returnPoints=False)
        defects = cv2.convexityDefects(contour, hull)
        finger_count = 0

        if defects is not None:
            for i in range(defects.shape[0]):
                s, e, f, d = defects[i, 0]
                start = tuple(contour[s][0])
                end = tuple(contour[e][0])
                far = tuple(contour[f][0])
                a = math.dist(start, end)
                b = math.dist(start, far)
                c = math.dist(end, far)
                if b * c == 0:
                    continue
                angle = math.acos(max(-1.0, min(1.0, (b * b + c * c - a * a) / (2 * b * c))))
                if d > 10000 and angle < math.pi / 2:
                    finger_count += 1

        return finger_count

    def detect_hand_basic(self, frame):
        blur = cv2.GaussianBlur(frame, (7, 7), 0)
        ycrcb = cv2.cvtColor(blur, cv2.COLOR_BGR2YCrCb)
        hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)

        lower_ycrcb = np.array([0, 130, 70], dtype=np.uint8)
        upper_ycrcb = np.array([255, 180, 140], dtype=np.uint8)
        mask_ycrcb = cv2.inRange(ycrcb, lower_ycrcb, upper_ycrcb)

        lower_hsv1 = np.array([0, 10, 40], dtype=np.uint8)
        upper_hsv1 = np.array([25, 255, 255], dtype=np.uint8)
        lower_hsv2 = np.array([160, 10, 40], dtype=np.uint8)
        upper_hsv2 = np.array([180, 255, 255], dtype=np.uint8)
        mask_hsv = cv2.inRange(hsv, lower_hsv1, upper_hsv1)
        mask_hsv2 = cv2.inRange(hsv, lower_hsv2, upper_hsv2)

        mask = cv2.bitwise_or(mask_ycrcb, mask_hsv)
        mask = cv2.bitwise_or(mask, mask_hsv2)

        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=3)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
        mask = cv2.dilate(mask, kernel, iterations=2)

        h, w = frame.shape[:2]
        min_area = max(1500, int(self.min_area_ratio * w * h))
        contour = self.find_best_contour(mask, min_area)

        if contour is None:
            gray = cv2.cvtColor(blur, cv2.COLOR_BGR2GRAY)
            clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
            gray = clahe.apply(gray)
            _, mask2 = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            mask2 = cv2.morphologyEx(mask2, cv2.MORPH_OPEN, kernel, iterations=1)
            mask2 = cv2.morphologyEx(mask2, cv2.MORPH_CLOSE, kernel, iterations=2)
            mask2 = cv2.dilate(mask2, kernel, iterations=1)
            contour = self.find_best_contour(mask2, min_area)
            mask = mask2

        if contour is None:
            return False, 0, 0, 0, False, mask

        area = cv2.contourArea(contour)
        if area > 0.8 * w * h:
            return False, 0, 0, 0, False, mask

        rect_x, rect_y, rect_w, rect_h = cv2.boundingRect(contour)
        center_x = rect_x + rect_w // 2
        center_y = rect_y + rect_h // 2
        moments = cv2.moments(contour)
        if moments["m00"] == 0:
            return False, 0, 0, 0, False, mask

        fingers_count = self.count_fingers(contour)
        hull = cv2.convexHull(contour)
        hull_area = cv2.contourArea(hull) if hull is not None and len(hull) > 2 else area
        solidity = float(area) / hull_area if hull_area > 0 else 1.0

        is_fist = fingers_count < 2 and solidity > 0.85
        return True, center_x, center_y, fingers_count, is_fist, mask

    def update(self):
        if self.cap is None:
            return None

        ret, frame = self.cap.read()
        if not ret:
            return None

        frame = cv2.flip(frame, 1)
        h, w = frame.shape[:2]

        hand_detected, center_x, center_y, fingers, is_fist, mask = self.detect_hand_basic(frame)
        self.detected_mask = mask

        self.visible_history.append(hand_detected)
        if len(self.visible_history) > 5:
            self.visible_history.pop(0)
        self.hand_visible = sum(self.visible_history) >= 3

        if hand_detected:
            normalized_x = min(1.0, max(0.0, center_x / w))
            normalized_y = min(1.0, max(0.0, center_y / h))
            self.smooth_x = self.smooth_x * 0.75 + normalized_x * 0.25
            self.smooth_y = self.smooth_y * 0.75 + normalized_y * 0.25
            self.hand_x = min(1.0, max(0.0, self.smooth_x))
            self.hand_y = min(1.0, max(0.0, self.smooth_y))

            self.fist_history.append(is_fist)
            if len(self.fist_history) > 5:
                self.fist_history.pop(0)
            self.is_fist = self.hand_visible and sum(self.fist_history) >= 3
        else:
            self.is_fist = False
            self.fist_history.append(False)
            if len(self.fist_history) > 5:
                self.fist_history.pop(0)

        if self.hand_visible:
            draw_x = int(self.hand_x * w)
            draw_y = int(self.hand_y * h)
            color = (0, 0, 255) if self.is_fist else (0, 255, 0)
            cv2.circle(frame, (draw_x, draw_y), 18, color, -1)
            cv2.circle(frame, (draw_x, draw_y), 18, (255, 255, 255), 2)
            status_text = TEXT_FIST if self.is_fist else TEXT_OPEN
            text_color = (0, 0, 255) if self.is_fist else (0, 255, 0)
            cv2.putText(frame, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, text_color, 2)
            cv2.putText(frame, f"Fingers: {fingers}", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)

        return frame

    def get_shoot_signal(self):
        shoot = False
        if self.hand_visible and self.is_fist and not self.prev_fist_state:
            shoot = True
        self.prev_fist_state = self.is_fist if self.hand_visible else False
        return shoot

    def get_hand_position(self):
        if self.hand_visible:
            return (self.hand_x, self.hand_y)
        return None

    def stop(self):
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()

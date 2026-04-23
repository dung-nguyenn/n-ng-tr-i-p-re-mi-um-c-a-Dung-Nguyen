import mediapipe as mp
print("MediaPipe version:", getattr(mp, '__version__', 'unknown'))
print("Available attributes:", [attr for attr in dir(mp) if not attr.startswith('_')])

# Thử import solutions
try:
    hands = mp.solutions.hands
    print("mp.solutions.hands available")
except AttributeError as e:
    print("mp.solutions.hands not available:", e)

# Thử import trực tiếp
try:
    import mediapipe.solutions.hands as hands
    print("mediapipe.solutions.hands available")
except ImportError as e:
    print("mediapipe.solutions.hands not available:", e)
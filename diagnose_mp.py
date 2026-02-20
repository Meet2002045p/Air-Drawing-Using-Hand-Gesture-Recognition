import mediapipe as mp
print(f"MediaPipe Version: {getattr(mp, '__version__', 'unknown')}")
try:
    import mediapipe.python.solutions as solutions
    print("Found mediapipe.python.solutions via direct import")
except ImportError as e:
    print(f"Direct import failed: {e}")

try:
    print(f"mp.solutions: {mp.solutions}")
except AttributeError:
    print("mp.solutions NOT found")

print(f"Dir(mp): {dir(mp)}")

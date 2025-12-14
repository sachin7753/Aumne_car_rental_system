import sys
print(f"Python executable: {sys.executable}")
print(f"Path: {sys.path}")
try:
    import jose
    print(f"Jose imported: {jose.__file__}")
except ImportError as e:
    print(f"ImportError: {e}")

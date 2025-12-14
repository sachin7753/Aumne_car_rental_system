import sys
import os
print(f"CWD: {os.getcwd()}")
# print(f"Path: {sys.path}")
try:
    import backend.api_server
    print("Import successful")
except Exception as e:
    print(f"Import failed: {e}")
    import traceback
    traceback.print_exc()

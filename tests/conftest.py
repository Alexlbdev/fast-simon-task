import sys

# Workaround for Python 3.14 compatibility with older google-protobuf versions.
# Map the native C extensions to None in sys.modules to force a clean ImportError fallback
# and prevent "TypeError: Metaclasses with custom tp_new are not supported".
sys.modules['google._upb._message'] = None
sys.modules['google._upb'] = None

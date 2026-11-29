import uvicorn
import os
import sys
from pathlib import Path

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

if __name__ == "__main__":
    print("=" * 65)
    print("🌟 Starting PEACOCK – Smart Wedding Reception Management System")
    print("📍 URL: http://127.0.0.1:8000")
    print("🔑 Admin Account: admin@peacock.com / AdminPassword123!")
    print("💖 Customer Account: customer@peacock.com / CustomerPassword123!")
    print("=" * 65)
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)

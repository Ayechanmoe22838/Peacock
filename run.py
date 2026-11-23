import uvicorn
import os
import sys
from pathlib import Path

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

if __name__ == "__main__":
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", 8000))
    reload = os.environ.get("RELOAD", "false").lower() in ("true", "1", "yes")

    print("=" * 65)
    print("🌟 Starting PEACOCK – Smart Wedding Reception Management System")
    print(f"📍 URL: http://{host}:{port}")
    print("🔑 Admin Account: admin@peacock.com / AdminPassword123!")
    print("💖 Customer Account: customer@peacock.com / CustomerPassword123!")
    print("=" * 65)
    uvicorn.run("app.main:app", host=host, port=port, reload=reload)

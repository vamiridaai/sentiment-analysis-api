import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from src.api import app
    print("✓ Imported api from src.api")
except ImportError as e:
    print(f"✗ Could not import api module: {e}")
    sys.exit(1)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    host = os.environ.get("HOST", "0.0.0.0")
    
    print("="*60)
    print("Starting Sentiment Analysis API")
    print("="*60)
    print(f"Host: {host}")
    print(f"Port: {port}")
    print("="*60)
    
    app.run(host=host, port=port, debug=False)

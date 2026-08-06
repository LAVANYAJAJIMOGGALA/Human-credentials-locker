#!/usr/bin/env python
"""
Human Credential Locker - Web Server Launcher
==============================================

Run this script to start the web application.

Usage:
    python run_server.py

Then open: http://localhost:8000
"""

import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


def main():
    """Start the web server."""
    try:
        import uvicorn
    except ImportError:
        print("Error: uvicorn is not installed.")
        print("Please install web dependencies:")
        print("  pip install fastapi uvicorn[standard] python-multipart pydantic")
        sys.exit(1)

    print("="*60)
    print("  Human Credential Locker - Web Application")
    print("="*60)
    print()
    print("Starting server...")
    print()
    print("  Frontend:     http://localhost:8000")
    print("  API Docs:     http://localhost:8000/api/docs")
    print("  ReDoc:        http://localhost:8000/api/redoc")
    print()
    print("Press Ctrl+C to stop the server")
    print("="*60)
    print()

    # Run the server
    uvicorn.run(
        "web.api:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Auto-reload on code changes (dev mode)
        log_level="info"
    )


if __name__ == "__main__":
    main()

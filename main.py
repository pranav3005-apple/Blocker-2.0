#!/usr/bin/env python3
"""
Forensic Shield - Enhanced Main Launcher
"""
import threading
import time
import sys
import os

def start_detector():
    """Start the USB detector"""
    try:
        # Add src to Python path
        sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
        from core.detector import ForensicShield

        print("🛡️ Starting Enhanced USB Protection...")
        shield = ForensicShield()
        shield.start_monitoring()
    except Exception as e:
        print(f"❌ Detector Error: {e}")

def start_dashboard():
    """Start the web dashboard"""
    try:
        # Add src to Python path
        sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
        from web.app import app
        
        print("🌐 Starting Enhanced Dashboard...")
        print("   🔗 http://127.0.0.1:5000")
        print("   📊 Features: File Analysis, Hash Verification, Threat Detection")
        app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)
    except Exception as e:
        print(f"❌ Dashboard Error: {e}")

if __name__ == "__main__":
    print("🚀 Forensic Shield - Advanced Cyber Protection System")
    print("=" * 60)
    print("   Enhanced Features:")
    print("   • 📁 Accurate File Counting & Analysis")
    print("   • 🔍 File Type Detection & Hash Verification") 
    print("   • 🛡️ Real-time Threat Detection")
    print("   • 📊 Detailed Forensic Reports")
    print("   • 🔒 Multi-layer Protection")
    print("=" * 60)
    
    # Start detector in background thread
    detector_thread = threading.Thread(target=start_detector, daemon=True)
    detector_thread.start()
    
    # Wait a bit then start dashboard
    time.sleep(2)
    start_dashboard()
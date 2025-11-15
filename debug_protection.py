#!/usr/bin/env python3
"""
Debug script to test write protection
"""
import os

def test_protection(drive):
    """Test if we can write to the drive"""
    print(f"🧪 Testing {drive}...")
    
    test_file = os.path.join(drive, "test_file.txt")
    
    try:
        with open(test_file, 'w') as f:
            f.write("test")
        print("❌ WRITE SUCCEEDED - Protection NOT working")
        os.remove(test_file)
        return False
    except PermissionError:
        print("✅ WRITE BLOCKED - Protection IS working!")
        return True
    except Exception as e:
        print(f"⚠️ Error: {e}")
        return False

if __name__ == "__main__":
    test_protection("D:\\")
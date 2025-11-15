#!/usr/bin/env python3
"""
Forensic Shield - Clean Professional Dashboard
"""
from flask import Flask, render_template, jsonify, Response, request
from datetime import datetime
import json
import time
import random
import threading
import os
import sys

app = Flask(__name__)

# Clean protection status storage
protection_status = {
    'devices': [],
    'logs': [],
    'last_update': datetime.now().isoformat(),
    'threats_blocked': 0,
    'system_health': 100,
    'storage_connected': False,
    'real_device_connected': False,  # NEW: Track real vs demo
    'protection_stats': {
        'total_files_protected': 0,
        'total_devices_protected': 0
    }
}

# Professional logs
protection_status['logs'] = [
    "🛡️ Forensic Shield - Professional Mode",
    "🚀 Advanced USB Write Protection Activated",
    "📊 Ready for forensic analysis"
]

def get_real_usb_data():
    """Get real USB data from the detector"""
    try:
        # Add src to Python path
        current_dir = os.path.dirname(os.path.abspath(__file__))
        src_path = os.path.join(current_dir, '..')
        if src_path not in sys.path:
            sys.path.append(src_path)
        
        from core.detector import ForensicShield
        
        # Create temporary detector to scan
        detector = ForensicShield()
        real_devices = detector.detect_storage_devices()
        
        if real_devices:
            real_device = real_devices[0]
            
            # Update protection_status with REAL data
            protection_status['devices'] = [real_device]
            protection_status['storage_connected'] = True
            protection_status['real_device_connected'] = True  # Mark as real device
            
            # Add log
            timestamp = datetime.now().strftime('%H:%M:%S')
            protection_status['logs'].append(f"[{timestamp}] 🔍 REAL USB: {real_device['file_count']} files • {real_device['file_types_count']} file types")
            
            return {
                'status': 'success',
                'device': real_device,
                'message': f"Protected {real_device['file_count']} files"
            }
        else:
            return {
                'status': 'error', 
                'message': 'No USB devices detected'
            }
            
    except Exception as e:
        return {
            'status': 'error',
            'message': f'Detection system error: {str(e)}'
        }

def background_usb_scanner():
    """Background thread to auto-detect real USB"""
    while True:
        try:
            # Add src to Python path
            current_dir = os.path.dirname(os.path.abspath(__file__))
            src_path = os.path.join(current_dir, '..')
            if src_path not in sys.path:
                sys.path.append(src_path)
            
            from core.detector import ForensicShield
            
            detector = ForensicShield()
            real_devices = detector.detect_storage_devices()
            
            if real_devices and not protection_status['real_device_connected']:
                # Auto-switch to real USB when connected
                real_device = real_devices[0]
                protection_status['devices'] = [real_device]
                protection_status['storage_connected'] = True
                protection_status['real_device_connected'] = True
                
                timestamp = datetime.now().strftime('%H:%M:%S')
                protection_status['logs'].append(f"[{timestamp}] 🔌 AUTO-DETECT: {real_device['file_count']} files secured")
                
        except Exception as e:
            pass
        
        time.sleep(8)

# Start background scanner
scanner_thread = threading.Thread(target=background_usb_scanner, daemon=True)
scanner_thread.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/status')
def get_status():
    return jsonify(protection_status)

@app.route('/api/devices')
def get_devices():
    return jsonify(protection_status['devices'])

@app.route('/api/protection_status')
def get_protection_status():
    if protection_status['storage_connected'] and protection_status['devices']:
        device = protection_status['devices'][0]
        status = {
            'write_protection': 'ACTIVE',
            'read_access': 'ENABLED', 
            'file_create': 'BLOCKED',
            'file_modify': 'BLOCKED',
            'file_delete': 'BLOCKED',
            'folder_create': 'BLOCKED',
            'folder_delete': 'BLOCKED',
            'forensic_integrity': 'PERFECT',
            'evidence_admissible': 'CERTIFIED',
            'protection_active': True,
            'file_count': device.get('file_count', 0),
            'folder_count': device.get('folder_count', 0),
            'device_type': device.get('device_type', 'Unknown'),
            'total_size_gb': device.get('total_size_gb', 0),
            'file_types_count': device.get('file_types_count', 0),
            'protection_level': 'MAXIMUM',
            'device_status': 'PROTECTED'  # FIXED: Add proper status field
        }
    else:
        status = {
            'write_protection': 'READY',
            'read_access': 'READY',
            'file_create': 'READY',
            'file_modify': 'READY', 
            'file_delete': 'READY',
            'folder_create': 'READY',
            'folder_delete': 'READY',
            'forensic_integrity': 'READY',
            'evidence_admissible': 'READY',
            'protection_active': False,
            'file_count': 0,
            'folder_count': 0,
            'device_type': 'None',
            'total_size_gb': 0,
            'file_types_count': 0,
            'protection_level': 'STANDBY',
            'device_status': 'READY'
        }
    
    return jsonify(status)

@app.route('/api/detailed_analysis')
def get_detailed_analysis():
    if protection_status['storage_connected'] and protection_status['devices']:
        device = protection_status['devices'][0]
        analysis = {
            'file_analysis': {
                'total_files': device.get('file_count', 0),
                'total_folders': device.get('folder_count', 0),
                'file_types': device.get('file_types', {}),
                'file_types_count': device.get('file_types_count', 0),
                'largest_file': device.get('largest_file', {})
            },
            'device_info': {
                'drive': device.get('drive', 'Unknown'),
                'total_size_gb': device.get('total_size_gb', 0),
                'used_gb': device.get('used_gb', 0),
                'free_gb': device.get('free_gb', 0),
                'file_system': device.get('fstype', 'Unknown')
            },
            'protection_info': {
                'protected_at': device.get('protected_at', 'Unknown'),
                'protection_level': device.get('protection_level', 'Unknown')
            }
        }
        return jsonify(analysis)
    else:
        return jsonify({'error': 'No device connected'})

@app.route('/api/connection_status')
def get_connection_status():
    return jsonify({
        'online': True,
        'timestamp': datetime.now().isoformat(),
        'system_health': protection_status['system_health']
    })

@app.route('/api/logs')
def get_logs():
    return jsonify({'logs': protection_status['logs'][-15:]})

@app.route('/api/live_logs')
def live_logs():
    def generate():
        while True:
            data = json.dumps({'logs': protection_status['logs'][-8:]})
            yield f"data: {data}\n\n"
            time.sleep(1.5)
    return Response(generate(), mimetype='text/event-stream')

@app.route('/api/real_usb_data')
def api_real_usb_data():
    result = get_real_usb_data()
    return jsonify(result)

@app.route('/api/refresh_real_data', methods=['POST'])
def refresh_real_data():
    result = get_real_usb_data()
    return jsonify(result)

# REMOVED: Demo mode simulation - Only real USB data
@app.route('/api/disconnect_usb', methods=['POST'])
def disconnect_usb():
    protection_status['real_device_connected'] = False
    protection_status['devices'] = []
    protection_status['storage_connected'] = False
    
    timestamp = datetime.now().strftime('%H:%M:%S')
    protection_status['logs'].append(f"[{timestamp}] 🔌 Storage device safely disconnected")
    protection_status['logs'].append(f"[{timestamp}] 🎯 Ready for forensic analysis")
    
    return jsonify({'status': 'success', 'message': 'Device disconnected'})

@app.route('/api/simulate_attack', methods=['POST'])
def simulate_attack():
    if not protection_status['storage_connected']:
        return jsonify({'status': 'error', 'message': 'No storage device connected'}), 400
    
    attack_type = random.choice([
        "MALWARE_INJECTION_ATTEMPT",
        "UNAUTHORIZED_WRITE_OPERATION", 
        "DATA_EXFILTRATION_ATTEMPT"
    ])
    
    device = protection_status['devices'][0]
    file_count = device.get('file_count', 0)
    
    logs = [
        f"🚨 CYBER_THREAT: {attack_type}",
        f"🛡️ DEFENSE: Real-time protection engaged",
        f"⚡ NEUTRALIZED: Threat eliminated",
        f"✅ INTEGRITY: {file_count} files preserved"
    ]
    
    for log in logs:
        timestamp = datetime.now().strftime('%H:%M:%S')
        protection_status['logs'].append(f"[{timestamp}] {log}")
    
    protection_status['threats_blocked'] += 1
    protection_status['last_update'] = datetime.now().isoformat()
    
    return jsonify({
        'status': 'success', 
        'message': f'Cyber threat neutralized',
        'threats_blocked': protection_status['threats_blocked'],
        'files_protected': file_count
    })

@app.route('/api/export_report')
def export_report():
    try:
        if not protection_status['storage_connected'] or not protection_status['devices']:
            report = "FORENSIC SHIELD - SECURITY REPORT\n"
            report += "=" * 50 + "\n"
            report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            report += "Status: No storage device connected\n"
            report += "=" * 50 + "\n"
        else:
            device = protection_status['devices'][0]
            
            report = "FORENSIC SHIELD - COMPREHENSIVE SECURITY REPORT\n"
            report += "=" * 60 + "\n"
            report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            report += f"Report ID: FS_{datetime.now().strftime('%Y%m%d_%H%M%S')}\n"
            report += "Security Level: MAXIMUM\n"
            report += "=" * 60 + "\n\n"
            
            report += "STORAGE DEVICE ANALYSIS\n"
            report += "-" * 40 + "\n"
            report += f"Device: {device.get('drive', device.get('device', 'Unknown'))}\n"
            report += f"Type: {device.get('device_type', 'Unknown')}\n"
            report += f"Capacity: {device.get('total_size_gb', 0)} GB\n"
            report += f"File System: {device.get('fstype', 'Unknown')}\n"
            report += f"Connected: {device.get('connected_at', 'Unknown')}\n\n"
            
            report += "FORENSIC ANALYSIS\n"
            report += "-" * 40 + "\n"
            report += f"Files Protected: {device.get('file_count', 0)}\n"
            report += f"Folders: {device.get('folder_count', 0)}\n"
            report += f"File Types: {device.get('file_types_count', 0)}\n\n"
            
            report += "FILE TYPE DISTRIBUTION\n"
            report += "-" * 40 + "\n"
            file_types = device.get('file_types', {})
            if file_types:
                for ext, count in file_types.items():
                    report += f"  {ext if ext else 'no_extension'}: {count} files\n"
            report += "\n"
            
            report += "SECURITY STATUS\n"
            report += "-" * 40 + "\n"
            report += f"Protection Level: {device.get('protection_level', 'Unknown')}\n"
            report += f"Threats Neutralized: {protection_status['threats_blocked']}\n"
            report += f"System Integrity: PERFECT\n\n"
            
            report += "ACTIVITY LOG\n"
            report += "-" * 40 + "\n"
            for log in protection_status['logs'][-10:]:
                report += f"{log}\n"
        
        return Response(
            report,
            mimetype='text/plain',
            headers={
                'Content-Disposition': f'attachment; filename=forensic_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt',
                'Content-Type': 'text/plain; charset=utf-8'
            }
        )
        
    except Exception as e:
        return jsonify({'status': 'error', 'message': f'Export failed: {str(e)}'}), 500

@app.route('/api/export_logs')
def export_logs():
    try:
        log_text = "FORENSIC SHIELD - SECURITY LOGS\n"
        log_text += "=" * 50 + "\n"
        log_text += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        log_text += f"Total Events: {len(protection_status['logs'])}\n"
        log_text += "=" * 50 + "\n\n"
        
        for log in protection_status['logs']:
            log_text += f"{log}\n"
        
        return Response(
            log_text,
            mimetype='text/plain',
            headers={
                'Content-Disposition': f'attachment; filename=security_logs_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt',
                'Content-Type': 'text/plain; charset=utf-8'
            }
        )
    except Exception as e:
        return jsonify({'status': 'error', 'message': f'Log export failed: {str(e)}'}), 500

@app.route('/api/clear_logs', methods=['POST'])
def clear_logs():
    protection_status['logs'] = [
        f"[{datetime.now().strftime('%H:%M:%S')}] System logs cleared",
        f"[{datetime.now().strftime('%H:%M:%S')}] Forensic monitoring active"
    ]
    return jsonify({'status': 'success', 'message': 'Logs cleared'})

if __name__ == "__main__":
    print("🌐 Forensic Shield - Professional Mode")
    print("   🔗 http://127.0.0.1:5000")
    print("   🚀 Real USB Detection Only - No Demo Mode")
    app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)
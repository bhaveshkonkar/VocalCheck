#!/usr/bin/env python3
"""
Diagnostic script to check if all dependencies are properly installed and configured.
Run this before starting the app if you encounter errors.
"""

import sys
import os

def check_imports():
    """Check if all required packages are installed"""
    print("=" * 70)
    print("CHECKING PYTHON PACKAGES")
    print("=" * 70)
    
    packages = [
        ("flask", "Flask"),
        ("werkzeug", "werkzeug"),
        ("whisper", "openai-whisper"),
        ("google.generativeai", "google-generativeai"),
        ("moviepy", "moviepy"),
        ("numpy", "numpy"),
        ("gtts", "gTTS"),
        ("ratelimit", "ratelimit"),
        ("PyPDF2", "PyPDF2"),
        ("docx", "python-docx"),
        ("pptx", "python-pptx"),
        ("dotenv", "python-dotenv"),
        ("imageio_ffmpeg", "imageio-ffmpeg"),
    ]
    
    all_ok = True
    for import_name, package_name in packages:
        try:
            __import__(import_name)
            print(f"✓ {package_name:30s} OK")
        except ImportError as e:
            print(f"✗ {package_name:30s} MISSING - Install with: pip install {package_name}")
            all_ok = False
    
    return all_ok

def check_ffmpeg():
    """Check if FFmpeg is properly installed"""
    print("\n" + "=" * 70)
    print("CHECKING FFMPEG INSTALLATION")
    print("=" * 70)
    
    try:
        import shutil
        import imageio_ffmpeg
        
        # Try modern API
        try:
            ffmpeg_path = imageio_ffmpeg.get_ffmpeg()
        except AttributeError:
            # Try older API
            try:
                ffmpeg_path = imageio_ffmpeg.get_executable()
            except:
                # Fall back to searching in PATH
                ffmpeg_path = shutil.which('ffmpeg')
        
        if ffmpeg_path:
            print(f"✓ FFmpeg executable found")
            print(f"  Path: {ffmpeg_path}")
            
            # Check if file exists
            import os
            if os.path.isfile(ffmpeg_path):
                print(f"✓ File exists and is accessible")
                return True
            else:
                print(f"✗ File path does not exist!")
                return False
        else:
            print(f"✗ FFmpeg executable not found in PATH")
            return False
    except ImportError:
        print("✗ imageio-ffmpeg is not installed")
        print("  Install with: pip install imageio-ffmpeg")
        return False
    except Exception as e:
        print(f"✗ Error checking FFmpeg: {str(e)}")
        return False

def check_environment():
    """Check environment variables"""
    print("\n" + "=" * 70)
    print("CHECKING ENVIRONMENT VARIABLES")
    print("=" * 70)
    
    required_vars = ["GOOGLE_API_KEY"]
    
    for var in required_vars:
        if os.getenv(var):
            value = os.getenv(var)
            masked = value[:10] + "..." if len(value) > 10 else value
            print(f"✓ {var:30s} = {masked}")
        else:
            print(f"⚠ {var:30s} NOT SET (optional, but needed for API)")
    
    return True

def check_folders():
    """Check if required folders exist or can be created"""
    print("\n" + "=" * 70)
    print("CHECKING REQUIRED FOLDERS")
    print("=" * 70)
    
    folders = [
        "uploads",
        "audio",
        "transcriptions",
        "outputs",
        "tts_output",
        "improvements",
        "user_data",
        "ppt_uploads",
    ]
    
    all_ok = True
    for folder in folders:
        try:
            os.makedirs(folder, exist_ok=True)
            print(f"✓ {folder:30s} OK")
        except Exception as e:
            print(f"✗ {folder:30s} ERROR: {str(e)}")
            all_ok = False
    
    return all_ok

def main():
    print("\n")
    print("╔" + "═" * 68 + "╗")
    print("║" + " VOCAL CHECK - DEPENDENCY & CONFIGURATION CHECK ".center(68) + "║")
    print("╚" + "═" * 68 + "╝")
    print()
    
    results = {
        "Packages": check_imports(),
        "FFmpeg": check_ffmpeg(),
        "Environment": check_environment(),
        "Folders": check_folders(),
    }
    
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    
    for check, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{check:30s} {status}")
    
    if all(results.values()):
        print("\n✓ All checks passed! You can start the app with: python app.py")
        return 0
    else:
        print("\n✗ Some checks failed. Please fix the issues above and try again.")
        print("\nFor help, check the error messages above and follow the suggested commands.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
Verification script to check if all required files exist
"""
import os
import sys

def check_file(filepath, description):
    """Check if a file exists"""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        print(f"✓ {description}: {filepath} ({size} bytes)")
        return True
    else:
        print(f"✗ {description}: {filepath} - MISSING")
        return False

def main():
    print("=" * 60)
    print("FoodExpress - File Structure Verification")
    print("=" * 60)
    print()
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    all_good = True
    
    # Core files
    print("Core Application Files:")
    all_good &= check_file(os.path.join(base_dir, "app.py"), "Main application")
    all_good &= check_file(os.path.join(base_dir, "models.py"), "Database models")
    all_good &= check_file(os.path.join(base_dir, "requirements.txt"), "Dependencies")
    print()
    
    # Templates
    print("HTML Templates:")
    templates = ["base.html", "index.html", "menu.html", "cart.html", 
                 "checkout.html", "track.html", "driver.html"]
    for template in templates:
        all_good &= check_file(os.path.join(base_dir, "templates", template), 
                               f"Template: {template}")
    print()
    
    # Static files
    print("Static Files:")
    all_good &= check_file(os.path.join(base_dir, "static", "css", "style.css"), 
                          "CSS stylesheet")
    all_good &= check_file(os.path.join(base_dir, "static", "js", "cart.js"), 
                          "JavaScript cart")
    print()
    
    # Documentation
    print("Documentation:")
    all_good &= check_file(os.path.join(base_dir, "README.md"), "README")
    all_good &= check_file(os.path.join(base_dir, "INSTALLATION.md"), "Installation guide")
    print()
    
    print("=" * 60)
    if all_good:
        print("✓ All files present! Application structure is complete.")
        print()
        print("Next steps:")
        print("1. Install dependencies: pip3 install -r requirements.txt")
        print("2. Run the application: python3 app.py")
        print("3. Open browser: http://localhost:5000")
    else:
        print("✗ Some files are missing. Please check the structure.")
        sys.exit(1)
    print("=" * 60)

if __name__ == "__main__":
    main()

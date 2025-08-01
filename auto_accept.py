import pyautogui
import time
from threading import Thread
import psutil
import os
import cv2
import numpy as np
import mss

# Disable pyautogui failsafe for gaming
pyautogui.FAILSAFE = False

def load_accept_image():
    """Load the accept.png image"""
    try:
        if os.path.exists("accept.png"):
            template = cv2.imread("accept.png")
            if template is not None:
                print("✅ Loaded accept.png successfully")
                return template
            else:
                print("❌ Failed to load accept.png as image")
                return None
        else:
            print("❌ accept.png not found in the folder")
            print("Please place your accept button image as 'accept.png' in this folder")
            return None
    except Exception as e:
        print(f"❌ Failed to load accept.png: {e}")
        return None

def find_accept_button_opencv(template):
    """Find accept button using OpenCV and mss for multi-monitor support"""
    try:
        with mss.mss() as sct:
            # Capture full virtual screen (all monitors)
            monitor = sct.monitors[0]
            screenshot = np.array(sct.grab(monitor))
            screenshot = cv2.cvtColor(screenshot, cv2.COLOR_BGRA2BGR)
            
            # Use template matching
            result = cv2.matchTemplate(screenshot, template, cv2.TM_CCOEFF_NORMED)
            threshold = 0.8
            locations = np.where(result >= threshold)
            
            if len(locations[0]) > 0:
                # Get the best match
                min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
                
                if max_val >= threshold:
                    # Get template dimensions
                    h, w = template.shape[:2]
                    
                    # Calculate center of the template match in virtual screen coordinates
                    virtual_x = max_loc[0] + w // 2
                    virtual_y = max_loc[1] + h // 2
                    
                    # Convert to pyautogui coordinates
                    actual_x = virtual_x + monitor['left']
                    actual_y = virtual_y + monitor['top']
                    
                    return (actual_x, actual_y, max_val)
        
        return None
    except Exception as e:
        return None

def autoaccept():
    """Main auto-accept function"""
    print("League Auto Accept started")
    print("Press Ctrl+C to stop")
    
    accept_count = 0
    
    while "LeagueClientUxRender.exe" in (i.name() for i in psutil.process_iter()):
        time.sleep(1)
        
        try:
            result = find_accept_button_opencv(template)
            
            if result is not None:
                center_x, center_y, confidence = result
                
                # Click the button
                pyautogui.moveTo(center_x, center_y)
                time.sleep(0.1)
                pyautogui.leftClick(center_x, center_y)
                time.sleep(0.1)
                accept_count += 1
                print(f"✅ Accepted game! Total accepts: {accept_count}")
                
                # Wait for button to disappear
                time.sleep(5)
                
                # Check if button is gone
                try:
                    check_result = find_accept_button_opencv(template)
                    if check_result is None:
                        print("✅ Accept successful!")
                    else:
                        print("⚠️ Button still visible")
                except:
                    print("✅ Accept successful!")
                
                continue
                
        except Exception as e:
            pass

def main():
    global template
    
    # Load the accept image
    template = load_accept_image()
    if template is None:
        return
    
    # Start the auto-accept thread
    t1 = Thread(target=autoaccept, daemon=True)
    t1.start()
    
    # Keep main thread alive and handle Ctrl+C
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Auto-accept stopped")

if __name__ == '__main__':
    main() 
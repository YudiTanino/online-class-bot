import os, time, datetime
import win32api, win32con, win32clipboard, win32gui
import pandas as pd
import json

def click(point, delay):
    win32api.SetCursorPos(point)
    time.sleep(delay)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, point[0], point[1], 0, 0)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, point[0], point[1], 0, 0)

def open_chrome(profile_selector=False, profile=None):
    os.startfile(r'"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"')
    time.sleep(5)
    if profile_selector:
        click(point=profile, delay=1)

def enter_class(url):
    #Copy url (Ctrl + C)
    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardText(url, win32clipboard.CF_UNICODETEXT)
    win32clipboard.CloseClipboard()

    #Paste url (Ctrl + V)
    win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_EXTENDEDKEY, 0)
    win32api.keybd_event(0x56, 0, win32con.KEYEVENTF_EXTENDEDKEY, 0)
    time.sleep(1)
    win32api.keybd_event(0x56, 0, win32con.KEYEVENTF_KEYUP, 0)
    win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_EXTENDEDKEY | win32con.KEYEVENTF_KEYUP, 0)
    
    #Enter
    win32api.keybd_event(win32con.VK_RETURN, 0, win32con.KEYEVENTF_EXTENDEDKEY, 0)
    win32api.keybd_event(win32con.VK_RETURN, 0, win32con.KEYEVENTF_EXTENDEDKEY | win32con.KEYEVENTF_KEYUP, 0)

    #Buttons (Turn off; join)
    click(point=MICRO, delay=10)
    click(point=CAMERA, delay=2)
    click(point=JOIN, delay=2)

def run(link):
    open_chrome(profile_selector=PROFILE_SELECTOR, profile=PROFILE)
    click(point=LINK_FIELD, delay=0.7)
    enter_class(url=link)

#print(win32api.GetCursorPos())

data = json.loads(open("config.json", "r").read())

PROFILE_SELECTOR = data['PROFILE_SELECTOR']
PROFILE          = data['PROFILE']
LINK_FIELD       = data['LINK_FIELD']
MICRO            = data['MICRO']
CAMERA           = data['CAMERA']
JOIN             = data['JOIN']
JOINING_DELAY    = data['JOINING_DELAY']
EARLY_QUIT       = data['EARLY_QUIT']
TOLERANCE        = data['TOLERANCE']

SCREENSAVE_ACTIVE = win32gui.SystemParametersInfo(win32con.SPI_GETSCREENSAVEACTIVE)

def main():
    print('Press Ctrl + C to quit!\n')
    win32gui.SystemParametersInfo(win32con.SPI_SETSCREENSAVEACTIVE, 0)
    print('Blocking savescreen')

    try:
        classes = pd.read_excel('classes.xlsx')
        links = classes['link']
        classes_quantity = len(classes.index)

        for i in range(classes_quantity):
            class_now = classes.iloc[i]
            now = datetime.datetime.now()
            start_time = datetime.datetime(now.year, now.month, now.day, class_now['hour_start'], class_now['min_start'], 0, 0)
            end_time = datetime.datetime(now.year, now.month, now.day, class_now['hour_end'], class_now['min_end'], 0, 0)

            duration = (end_time - start_time).seconds
            waiting_time = (start_time - now).seconds if start_time >= now else -(now - start_time).seconds

            if waiting_time >= -duration*TOLERANCE:      #in the tolerance to join
                if waiting_time >= -JOINING_DELAY:       #early
                    waiting_time += JOINING_DELAY
                    print('Class begins in ' + str(waiting_time/60) + ' minutes')
                    time.sleep(waiting_time)
                    now = datetime.datetime.now()
                duration = (end_time - now).seconds
                print('Joining class: ' + class_now['class'])
                run(link=class_now['link'])

                time.sleep(duration-EARLY_QUIT)
                os.system('TASKKILL /F /IM "chrome.exe"')

        win32gui.SystemParametersInfo(win32con.SPI_SETSCREENSAVEACTIVE, SCREENSAVE_ACTIVE)
        print('Returning savescreen to original settings')
    
    except:
        win32gui.SystemParametersInfo(win32con.SPI_SETSCREENSAVEACTIVE, SCREENSAVE_ACTIVE)
        print('Returning savescreen to original settings')

main()
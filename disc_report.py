from re import Match
import shutil
text_for_input = """
    podaj który modył wariacie 

    domyślnie : / 
    np. /home/
    /bin/
    /mnt/usb
    """
path = input(text_for_input)
if path =="\n":
    print("y")
print(path)
#print(shutil.disk_usage(path))



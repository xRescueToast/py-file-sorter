import os
import shutil

#Define directory to be organized -- will be based off user input later
directory = os.path.join(os.path.expanduser("~"), "Desktop")


#define extensions that the program will search for and which folders they should be placed in
#IMPORTANT: folders must already exist on the system.
extensions = {
    ".jpg" : "Images",
    ".png" : "Images",
    ".gif" : "Images",
    ".mp4" : "Videos",
    ".mov" : "VIdeos",
    ".doc" : "Documents",
    ".pdf" : "Documents",
    ".txt" : "Documents",
    ".mp3" : "Music",
    ".wav" : "Music"
}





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

for filename in os.listdir(directory):
    #define the path to a specific file
    file_path = os.path.join(directory, filename)

    #check to make sure the path leads to a file and not a directory
    if os.path.isfile(file_path):
        #get the extension so we know where to place the file
        extension = os.path.splitext(filename)[1].lower()

        if extension in extensions:
            #get the name of the folder to place the file into
            folder_name = extensions[extension]

            #get the path to the folder the file should be placed into
            folder_path = os.path.join(directory, folder_name)
            os.makedirs(folder_path, exist_ok = True)

            destination_path = os.path.join(folder_path, filename)
            shutil.move(file_path, destination_path)

            print(f"Moved {filename} to {folder_name} folder")
        else:
            print(f"Skipped {filename}, unknown file extension")
    else:
        print(f"{filename} is a directory")

print("completed")

#TODO
#check temp,result,source directories is exist in project folder
#Get music
#Cut segment
#reformat this segment
#create tar archive
#finish!

import os
import subprocess
import sys
import tarfile
from typing import Tuple
from pydub import AudioSegment

NEW_FILENAME = ""
NEW_FILENAME_EXT = ""

def isDirsExist() -> None:
    folders = "Sourcefiles","Resultfiles"
    for folder in folders:
        if os.path.exists(folder):
            print(f'Folder {folder} exists, skipping...')
        else:
            print(f'Folder {folder} is absent, creating...')
            os.mkdir(folder)

def isResultDirEmpty() -> None:
    if not os.listdir("Resultfiles"):
        pass
    else:
        isneedtodelete = input("Resultdir is not empty. Delete all files in it? Y/N \n")
        if isneedtodelete == "Y" or isneedtodelete == "y":
            for filename in os.listdir("Resultfiles"):
                file_path = os.path.join("Resultfiles", filename)
                if os.path.isfile(file_path):
                    try:
                        os.remove(file_path)
                        print(f"Файл {file_path} успешно удален")
                    except Exception as e:
                        print(f"Ошибка при удалении {file_path}: {e}")

def choose_file() -> Tuple[str, str]:
    os.system('cls' if os.name == 'nt' else 'clear')
    filesInSourceDir = os.listdir("Sourcefiles")
    print("Finding all files in Sourcefiles dir:\n")
    for file in filesInSourceDir:
        print(filesInSourceDir.index(file)+1, file, flush=True)
    try:
        selected_idx = input("Input index of file:\n")
        selected_idx = int(selected_idx) - 1
        selected_filename = filesInSourceDir[selected_idx]
        print(f"You choose {selected_filename}")
    except IndexError:
        print("Error! Unexpected index of file\n")
        os.execv(sys.executable, ['python'] + sys.argv)
    dir_path = os.path.dirname(os.path.realpath(__file__))
    return selected_filename, os.path.join(dir_path, "Sourcefiles")

def music_processing(_chosenFilename: str, _chosenFilePath: str) -> None:
    song = AudioSegment.from_mp3(os.path.join(_chosenFilePath, _chosenFilename))
    iscutneeded = input("Need to cut song? Y/N\n")
    if iscutneeded == "Y" or iscutneeded == "y":
        startmillis = int(input("Enter start timestamp in seconds\n")) * 1000
        endmillis = int(input("Enter end timestamp in seconds\n")) * 1000
        if startmillis > endmillis:
            print("Please enter correct timestamps")
            os.execv(sys.executable, ['python'] + sys.argv)
        editedsong = song[startmillis:endmillis]
        editedsong = editedsong - 15
    else:
        editedsong = song

    global NEW_FILENAME
    global NEW_FILENAME_EXT
    NEW_FILENAME = input("Enter new name of file\n")
    NEW_FILENAME_EXT = NEW_FILENAME + ".wav"
    print("Saving....")
    editedsong.export(os.path.join(os.path.dirname(os.path.realpath(__file__)), "Resultfiles", NEW_FILENAME_EXT), format="wav", bitrate="128k")

def create_tar() -> None:
    current_dir = os.getcwd()
    os.chdir(os.path.join(os.path.dirname(os.path.realpath(__file__)), "Resultfiles"))
    subprocess.call(['tar', '-czf', f"{NEW_FILENAME}.tar.gz", NEW_FILENAME_EXT])
    os.chdir(current_dir)

def main():
    isDirsExist()
    isResultDirEmpty()
    chosenfilename, chosenfilepath = choose_file()
    music_processing(chosenfilename, chosenfilepath)
    create_tar()
    print()




# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

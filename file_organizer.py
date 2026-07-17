# Define the source directory containing files in a directory based on the file's extension
# Import the necessary modules
import os
import shutil
import glob
import  extensions

def file_organizer():

    path = r'/home/maria/Desktop'

    # setting verbose to 1 (or True) will show all file moves
    # setting verbose to 0 (or false) will show basic necessary info

    verbose = 1

    for extension, folder_name in extensions.extensions.items():
    
        # get all the files matching the extension
    
        files = glob.glob(os.path.join(path, f'*.{extension}'))
        print(f'[*] Found {len(files)} files with {extension} extension')
    
        # if a folder does not exist with the associated extension name
    
        if not os.path.isdir(os.path.join(path, folder_name)) and files:

            # create the folder if it does not exist before
        
            print(f'[+] Making (folder_name) folder')
            os.mkdir(os.path.join(path, folder_name, basename))
        for file in files:
        
            # for each file in that extension, move it to the corresponding folder
        
            basename = os.path.basename(file)
            dst = os.path.join(path, folder_name, basename)
            if verbose:
                print(f'[*] Moving {file} to {dst}')
            shutil.move(file, dst)

# call the function

file_organizer()

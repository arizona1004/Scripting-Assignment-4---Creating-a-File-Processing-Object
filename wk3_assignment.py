
'''
Assignment 4 - File Processing Object

Complete the script below to do the following:
1) Add your name, date, assignment number to the top of this script
2) Create a class named FileProcessor
   a) The Init method shall:
      i) verify the file exists
      ii) Extract key file system metadata from the file
          and store them as instance attribute
          i.e. FilePath, FileSize, MAC Times, Owner, Mode etc.
   b) Create a GetFileHeader Method which will
      i) Extract the first 20 bytes of the header
         and store them in an instance attribute
   c) Create a PrintFileDetails Method which will
      i) Print the metadata
      ii) Print the hex representation of the header
      
3) Demonstrate the use of the new class
   a) prompt the user for a directory path
   b) using the os.listdir() method extract the filenames from the directory path
   c) Loop through each filename and instantiate and object using the FileProcessor Class
   d) Using the object
      i) invoke the GetFileHeader Method
      ii) invoke the PrintFileDetails Method
      
4) Submit
   A) Screenshot of the results in your IDE
   B) Your Script
'''
'''
File Processing Class/Object and usage example
(Modeled after the class format shown in lecture)
'''
# Assignment 4 - File Processing Object
# Author: Wontae Kim
# Date  : 2025-09-07
# Course: CYBV473

import os
import time
import stat

class FileProcessor:
    """Process a file: metadata + first 20 bytes."""

    def __init__(self, filePath):
        # verify file exists
        if not os.path.isfile(filePath):
            raise ValueError("Invalid file: " + filePath)
        self.filePath = filePath
        st = os.stat(filePath)
        # store metadata
        self.fileSize = st.st_size
        self.modeOct  = oct(st.st_mode & 0o777)
        self.modeTxt  = stat.filemode(st.st_mode)
        self.mtime    = time.ctime(st.st_mtime)
        self.atime    = time.ctime(st.st_atime)
        self.ctime    = time.ctime(st.st_ctime)
        self.header   = b""

    def GetFileHeader(self, n=20):
        # read first n bytes
        with open(self.filePath, "rb") as f:
            self.header = f.read(n)

    def PrintFileDetails(self):
        # print metadata + header hex
        print("=" * 60)
        print("File Path :", self.filePath)
        print("Size      :", self.fileSize, "bytes")
        print("Mode      :", self.modeOct, self.modeTxt)
        print("Modified  :", self.mtime)
        print("Accessed  :", self.atime)
        print("Created   :", self.ctime)
        print("-" * 60)
        print("Header (first {} bytes):".format(len(self.header)))
        print(" ".join(f"{b:02X}" for b in self.header))
        print("=" * 60)

def main():
    print("File Processor Class Demo\n")
    directory = input("Enter directory path (blank for current '.'): ") or "."
    if not os.path.isdir(directory):
        print("Invalid directory"); return
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isfile(path):
            try:
                obj = FileProcessor(path)
                obj.GetFileHeader()
                obj.PrintFileDetails()
            except Exception as e:
                print("[SKIP]", path, "->", e)
    print("\nScript End")

if __name__ == "__main__":
    main()

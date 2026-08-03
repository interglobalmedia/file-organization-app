# File Organizer App

A Python3 script that sorts files into folders automatically based on their
file extension.

Point it at a directory, and it organizes everything inside into
extension-named folders: `.py` files go into `python-files`, `.jpg` files go
into `jpg-files`, and so on, for a few dozen extensions covering text, code,
media, and archive formats.

The extension-to-folder mapping lives in its own `extensions.py` file as a
dictionary, kept separate from `file_organizer.py`, which does the actual
work of finding and moving files.

## Running the application

Clone the repository and `cd` into it:

```shell
git clone https://github.com/interglobalmedia/file-organization-app.git
cd file-organization-app
```

Open `file_organizer.py` and set the `path` variable to the directory you
want organized:

```python
path = r'/home/maria/Desktop'
```

Then run the script with:

```shell
python3 file_organizer.py
```

The script will create extension-named folders inside that directory as
needed, and move each file into its matching folder. Set `verbose = 0` in
`file_organizer.py` if you'd rather not see each file move printed to the
terminal.

## Further reading

For a full line-by-line walkthrough of how the script works, check out the
companion post: [Creating a file organizer based on file extension using
Python3](https://www.mariadcampbell.com/blog/creating-a-file-organizer-based-on-file-extension-using-python3).
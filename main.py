import FreeSimpleGUI as sg
from zipcreator import make_archive

# Line one
label1 = sg.Text("Select files to compress:")
input1 = sg.Input()
# Special button chose files
choose_button1 = sg.FilesBrowse("Choose", key="Files")

# Line 2
label2 = sg.Text("Select destination folder:")
input2 = sg.Input()
# Special button chose folder
choose_button2 = sg.FolderBrowse("Choose", key="Folder")

compress_button = sg.Button("Compress")
output_label = sg.Text(key="Output", text_color="dark blue")

layout = [[label1, input1, choose_button1],
          [label2, input2, choose_button2],
          [compress_button, output_label]]

window = sg.Window("File Compressor", layout=layout)

while True:
    event, values = window.read()
    print(event, values)
    # Making list of filepaths
    filepaths = values["Files"].split(";")
    # Getting folder path
    folder = values["Folder"]
    make_archive(filepaths, folder)
    window["Output"].update(value="Compression complete!")
    match event:
        case sg.WIN_CLOSED:
            break
window.close()
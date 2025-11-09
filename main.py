import FreeSimpleGUI as sg

# Line one
label1 = sg.Text("Select files to compress:")
input1 = sg.Input()
# Special button chose files
choose_button1 = sg.FileBrowse("Choose")

# Line 2
label2 = sg.Text("Select destination folder:")
input2 = sg.Input()
# Special button chose folder
choose_button2 = sg.FolderBrowse("Choose")

compress_button = sg.Button("Compress")

window = sg.Window("File Compresser", [[label1, input1, choose_button1],
                                                [label2, input2, choose_button2],
                                       [compress_button]])
window.read()
window.close()
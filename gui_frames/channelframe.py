import tkinter as tk
from tkinter import ttk

class ChannelLabelFrame(ttk.LabelFrame):
    def __init__(self, master, frame, settings, mxr):
        super().__init__(master, text= 'Channel', style= 'Panel.TLabelframe',)

        self.frame = frame

        self.button_channel_1 = ttk.Button(
            master= self, text= 'Channel 1', padding= 2, 
            style= 'HeightTwo.TButton',
            command= lambda: mxr.call_channel_and_label(frame= self.frame, change_channel= 1)
            )
        self.button_channel_2 = ttk.Button(
            master= self, text= 'Channel 2', padding= 2, 
            style= 'HeightTwo.TButton',
            command= lambda: mxr.call_channel_and_label(frame= self.frame, change_channel= 2)
            )
        self.button_channel_3 = ttk.Button(
            master= self, text= 'Channel 3', padding= 2, 
            style= 'HeightTwo.TButton',
            command= lambda: mxr.call_channel_and_label(frame= self.frame, change_channel= 3)
            )
        self.button_channel_4 = ttk.Button(
            master= self, text= 'Channel 4', padding= 2, 
            style= 'HeightTwo.TButton',
            command= lambda: mxr.call_channel_and_label(frame= self.frame, change_channel= 4)
            )
        self.button_wmemory_1 = ttk.Button(
            master= self, text= 'Wmemory 1', padding= 2, 
            style= 'HeightTwo.TButton',
            command= lambda: mxr.call_channel_and_label(frame= self.frame, change_channel= 5)
            )
        self.button_wmemory_2 = ttk.Button(
            master= self, text= 'Wmemory 2', padding= 2, 
            style= 'HeightTwo.TButton',
            command= lambda: mxr.call_channel_and_label(frame= self.frame, change_channel= 6)
            )
        self.button_wmemory_3 = ttk.Button(
            master= self, text= 'Wmemory 3', padding= 2, 
            style= 'HeightTwo.TButton',
            command= lambda: mxr.call_channel_and_label(frame= self.frame, change_channel= 7)
            )
        self.button_wmemory_4 = ttk.Button(
            master= self, text= 'Wmemory 4', padding= 2, 
            style= 'HeightTwo.TButton',
            command= lambda: mxr.call_channel_and_label(frame= self.frame, change_channel= 8)
            )
        ################################################

        ### Weight        
        ###########################
        for i in range(2):
            self.rowconfigure(i, weight= 1, uniform= 'row')
        for j in range(4):
            self.columnconfigure(j, weight= 1, uniform= 'col')    
        ## Grid  ==============================================================================================================================================
        self.button_channel_1.grid(row= 0, column= 0, padx= 5, pady= 5, sticky= 'nesw')
        self.button_channel_2.grid(row= 0, column= 1, padx= 5, pady= 5, sticky= 'nesw')
        self.button_channel_3.grid(row= 0, column= 2, padx= 5, pady= 5, sticky= 'nesw')
        self.button_channel_4.grid(row= 0, column= 3, padx= 5, pady= 5, sticky= 'nesw')
        self.button_wmemory_1.grid(row= 1, column= 0, padx= 5, pady= 5, sticky= 'nesw')
        self.button_wmemory_2.grid(row= 1, column= 1, padx= 5, pady= 5, sticky= 'nesw')
        self.button_wmemory_3.grid(row= 1, column= 2, padx= 5, pady= 5, sticky= 'nesw')
        self.button_wmemory_4.grid(row= 1, column= 3, padx= 5, pady= 5, sticky= 'nesw')
        ###########################

        ## settings  ==============================================================================================================================================

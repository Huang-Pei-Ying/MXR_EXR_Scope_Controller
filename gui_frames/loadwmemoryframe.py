import tkinter as tk
from tkinter import ttk
import utils

class LoadWmemoryLabelFrame(ttk.LabelFrame):
    def __init__(self, master, settings, mxr):
        super().__init__(master, text= 'Load Wmemory', style= 'Panel.TLabelframe',)

        self.frame_load_waveform_top= tk.Frame(master= self, background= "#002329")
        self.frame_load_waveform_base= tk.Frame(master= self, background= "#002329")

        self.intvar_load_waveform_savelocation= tk.IntVar()
        self.radiobutton_load_waveform_scopedesktop= ttk.Radiobutton(
            master= self.frame_load_waveform_top, text= 'Scope Desktop', value= 0, variable= self.intvar_load_waveform_savelocation, 
            style= 'Pink.TRadiobutton')
        self.radiobutton_load_waveform_server= ttk.Radiobutton(
            master= self.frame_load_waveform_top, text= 'Server', value= 1, variable= self.intvar_load_waveform_savelocation, 
            style= 'Pink.TRadiobutton')
        
        self.strvar_load_waveform_server_segment= tk.StringVar()
        self.combobox_load_waveform_server_segment= ttk.Combobox(
            master= self.frame_load_waveform_top, textvariable= self.strvar_load_waveform_server_segment, 
            style= 'TCombobox', justify= 'center')

        self.label_load_waveform_scopefolder= ttk.Label(
            master= self.frame_load_waveform_base, text= 'Folder', 
            style= 'Panel.TLabel',
            ) 
        self.strvar_load_waveform_scopefolder= tk.StringVar()
        self.entry_load_waveform_scopefolder= ttk.Entry(
            master= self.frame_load_waveform_base, textvariable= self.strvar_load_waveform_scopefolder, 
            style= 'TEntry')
        self.button_load_waveform_browse_scopefolder= ttk.Button(
            master= self.frame_load_waveform_base, text= 'Browse', padding= 1,
            style= 'HeightOne.TButton',
            command= lambda: utils.browse_folder(entry_var= self.strvar_load_waveform_scopefolder, target_entry= self.entry_load_waveform_scopefolder)
            )

        self.label_load_waveform_wmemory= ttk.Label(
            master= self.frame_load_waveform_base, text= 'Wmemory', 
            style= 'Panel.TLabel',
            ) 
        self.strvar_load_waveform_wmemory= tk.StringVar()
        self.combobox_load_waveform_wmemory= ttk.Combobox(
            master= self.frame_load_waveform_base, textvariable= self.strvar_load_waveform_wmemory, 
            style= 'TCombobox', justify= 'center', 
            values= ['1', '2', '3', '4']
            )

        self.label_load_waveform_filename= ttk.Label(
            master= self.frame_load_waveform_base, text= 'File Name', 
            style= 'Panel.TLabel',
            ) 
        self.strvar_load_waveform_filename= tk.StringVar()
        self.entry_load_waveform_filename= ttk.Entry(
            master= self.frame_load_waveform_base, textvariable= self.strvar_load_waveform_filename, 
            style= 'TEntry')
        self.button_load_waveform_filename_load= ttk.Button(
            master= self.frame_load_waveform_base, text= 'Load', padding= 1,
            style= 'HeightOne.TButton',
            command= lambda: mxr.load_wmemory(
                location_choice= self.intvar_load_waveform_savelocation.get(), 
                server_code= self.strvar_load_waveform_server_segment.get(), 
                folder_path= self.strvar_load_waveform_scopefolder.get(), 
                channel= self.strvar_load_waveform_wmemory.get(), 
                wme_name= self.strvar_load_waveform_filename.get()
            ))
        self.button_load_waveform_filename_clear= ttk.Button(
            master= self.frame_load_waveform_base, text= 'Clear', padding= 1,
            style= 'HeightOne.TButton',
            command= lambda: mxr.clear_wmemory(channel= self.strvar_load_waveform_wmemory.get())
            )
        ################################################

        ### Weight        
        self.rowconfigure(0, weight= 1, uniform= 'row')
        self.rowconfigure(1, weight= 2, uniform= 'row')
        self.columnconfigure(0, weight= 1, uniform= 'col')

        self.frame_load_waveform_top.rowconfigure(0, weight= 1, uniform= 'row')
        self.frame_load_waveform_top.columnconfigure(0, weight= 2, uniform= 'col')
        self.frame_load_waveform_top.columnconfigure(1, weight= 1, uniform= 'col')
        self.frame_load_waveform_top.columnconfigure(2, weight= 1, uniform= 'col')
        self.frame_load_waveform_top.columnconfigure(3, weight= 4, uniform= 'col')

        self.frame_load_waveform_base.rowconfigure(0, weight= 1, uniform= 'row')
        self.frame_load_waveform_base.rowconfigure(1, weight= 1, uniform= 'row')
        self.frame_load_waveform_base.columnconfigure(0, weight= 2, uniform= 'col')
        self.frame_load_waveform_base.columnconfigure(1, weight= 2, uniform= 'col')
        self.frame_load_waveform_base.columnconfigure(2, weight= 2, uniform= 'col')
        self.frame_load_waveform_base.columnconfigure(3, weight= 4, uniform= 'col')
        self.frame_load_waveform_base.columnconfigure(4, weight= 1, uniform= 'col')
        self.frame_load_waveform_base.columnconfigure(5, weight= 1, uniform= 'col')
        ###########################

        ## Grid  ==============================================================================================================================================
        self.frame_load_waveform_top.grid(row= 0, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        self.frame_load_waveform_base.grid(row= 1, column= 0, padx= 2, pady= 2, sticky= 'nesw')

        self.radiobutton_load_waveform_scopedesktop.grid(row= 0, column= 0, padx= 2, pady= 6, sticky= 'nesw')
        self.radiobutton_load_waveform_server.grid(row= 0, column= 1, padx= 2, pady= 6, sticky= 'nesw')
        self.combobox_load_waveform_server_segment.grid(row= 0, column= 2, padx= 2, pady= 6, sticky= 'nesw')

        self.label_load_waveform_scopefolder.grid(row= 0, column= 0, padx= 2, pady= 6, sticky= 'nesw')
        self.entry_load_waveform_scopefolder.grid(row= 0, column= 1, padx= 2, pady= 6, sticky= 'nesw', columnspan= 3)
        self.button_load_waveform_browse_scopefolder.grid(row= 0, column= 4, padx= 2, pady= 6, sticky= 'nesw', columnspan= 2)

        self.label_load_waveform_wmemory.grid(row= 1, column= 0, padx= 2, pady= 6, sticky= 'nesw')
        self.combobox_load_waveform_wmemory.grid(row= 1, column= 1, padx= 2, pady= 6, sticky= 'nesw')
        
        self.label_load_waveform_filename.grid(row= 1, column= 2, padx= 2, pady= 6, sticky= 'nesw')
        self.entry_load_waveform_filename.grid(row= 1, column= 3, padx= 2, pady= 6, sticky= 'nesww')
        self.button_load_waveform_filename_load.grid(row= 1, column= 4, padx= 2, pady= 6, sticky= 'nesw')
        self.button_load_waveform_filename_clear.grid(row= 1, column= 5, padx= 2, pady= 6, sticky= 'nesw')

        ###########################

        ## settings  ==============================================================================================================================================
        settings.apply('Load_WMemory_Setup_Config', {
            'LoadWMemoryLocation': self.intvar_load_waveform_savelocation, 
            'LoadWMemoryFolder': self.strvar_load_waveform_scopefolder, 
            'LoadWMemoryChannel': self.strvar_load_waveform_wmemory, 
            'LoadWMemoryFileName': self.strvar_load_waveform_filename, 
        })
        settings.apply('Load_WMemory_Selected_Values', {
            'LoadWMemoryServerCode': self.strvar_load_waveform_server_segment, 
        })

        # combobox options
        settings.setup_combobox(combobox= self.combobox_load_waveform_server_segment, combobox_var= self.strvar_load_waveform_server_segment, key= "LoadWMemoryServerCode",)

        ## else  ==============================================================================================================================================
        utils.move_mouse_entry_end(entry= self.entry_load_waveform_scopefolder)
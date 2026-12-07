import tkinter as tk
from tkinter import ttk
import utils

class SaveOthersLabelFrame(ttk.LabelFrame):
    def __init__(self, master, settings, mxr):
        super().__init__(master, text= 'Save Others - in Scope', style= "Panel.TLabelframe",)

        self.frame_save_others_top= tk.Frame(master= self, background= "#002329")
        self.frame_save_others_base= tk.Frame(master= self, background= "#002329")
        
        self.intvar_save_others_savelocation= tk.IntVar()
        self.radiobutton_save_others_scopedesktop= ttk.Radiobutton(
            master= self.frame_save_others_top, text= 'Scope Desktop', value= 0, variable= self.intvar_save_others_savelocation, style= 'Pink.TRadiobutton')
        self.radiobutton_save_others_server= ttk.Radiobutton(
            master= self.frame_save_others_top, text= 'Server', value= 1, variable= self.intvar_save_others_savelocation, style= 'Pink.TRadiobutton')
        
        self.strvar_save_others_server_segment= tk.StringVar()
        self.combobox_save_others_server_segment= ttk.Combobox(
            master= self.frame_save_others_top, textvariable= self.strvar_save_others_server_segment, style= 'TCombobox', justify= 'center')
        
        self.intvar_save_others_filetype= tk.IntVar()
        self.radiobutton_save_others_wfmfile= ttk.Radiobutton(
            master= self.frame_save_others_top, text= 'Waveform File', value= 0, variable= self.intvar_save_others_filetype, style= 'DarkPink.TRadiobutton')
        self.radiobutton_save_others_setupfile= ttk.Radiobutton(
            master= self.frame_save_others_top, text= 'Setup File', value= 1, variable= self.intvar_save_others_filetype, style= 'DarkPink.TRadiobutton')

        self.label_save_others_scopefolder= ttk.Label(
            master= self.frame_save_others_base, text= 'Folder', style= "Panel.TLabel",
            ) 
        self.strvar_save_others_scopefolder= tk.StringVar()
        self.entry_save_others_scopefolder= ttk.Entry(
            master= self.frame_save_others_base, textvariable= self.strvar_save_others_scopefolder)
        self.button_save_others_browse_scopefolder= ttk.Button(
            master= self.frame_save_others_base, text= 'Browse', padding= 1,
            style= 'HeightOne.TButton',
            command= lambda: utils.browse_folder(entry_var= self.strvar_save_others_scopefolder, target_entry= self.entry_save_others_scopefolder)
            )

        self.label_save_others_channel= ttk.Label(
            master= self.frame_save_others_base, text= 'Channel', style= "Panel.TLabel",
            ) 
        self.strvar_save_others_channel= tk.StringVar()
        self.combobox_save_others_channel= ttk.Combobox(
            master= self.frame_save_others_base, textvariable= self.strvar_save_others_channel, style= 'TCombobox', justify= 'center', 
            values= ['1', '2', '3', '4']
            )

        self.label_save_others_filename= ttk.Label(
            master= self.frame_save_others_base, text= 'File Name', style= "Panel.TLabel",
            ) 
        self.strvar_save_others_filename= tk.StringVar()
        self.entry_save_others_filename= ttk.Entry(
            master= self.frame_save_others_base, textvariable= self.strvar_save_others_filename)
        self.button_save_others_filename_save= ttk.Button(
            master= self.frame_save_others_base, text= 'Save', padding= 1,
            style= 'HeightOne.TButton',
            command= lambda: mxr.save_scope_file(
                location_choice= self.intvar_save_others_savelocation.get(), 
                server_code= self.strvar_save_others_server_segment.get(), 
                folder_path= self.strvar_save_others_scopefolder.get(), 
                channel= self.strvar_save_others_channel.get(), 
                ext_type= self.intvar_save_others_filetype.get(),
                current_file_name= self.strvar_save_others_filename.get()
            )
            )
        ################################################

        ### Weight        
        self.rowconfigure(0, weight= 1, uniform= 'row')
        self.rowconfigure(1, weight= 1, uniform= 'row')
        self.columnconfigure(0, weight= 1, uniform= 'col')

        self.frame_save_others_top.rowconfigure(0, weight= 1, uniform= 'row')
        self.frame_save_others_top.rowconfigure(1, weight= 1, uniform= 'row')
        self.frame_save_others_top.columnconfigure(0, weight= 2, uniform= 'col')
        self.frame_save_others_top.columnconfigure(1, weight= 1, uniform= 'col')
        self.frame_save_others_top.columnconfigure(2, weight= 1, uniform= 'col')
        self.frame_save_others_top.columnconfigure(3, weight= 4, uniform= 'col')

        self.frame_save_others_base.rowconfigure(0, weight= 1, uniform= 'row')
        self.frame_save_others_base.rowconfigure(1, weight= 1, uniform= 'row')
        self.frame_save_others_base.columnconfigure(0, weight= 1, uniform= 'col')
        self.frame_save_others_base.columnconfigure(1, weight= 1, uniform= 'col')
        self.frame_save_others_base.columnconfigure(2, weight= 1, uniform= 'col')
        self.frame_save_others_base.columnconfigure(3, weight= 3, uniform= 'col')
        self.frame_save_others_base.columnconfigure(4, weight= 1, uniform= 'col')
        ###########################

        ## Grid  ==============================================================================================================================================
        self.frame_save_others_top.grid(row= 0, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        self.frame_save_others_base.grid(row= 1, column= 0, padx= 2, pady= 2, sticky= 'nesw')

        self.radiobutton_save_others_scopedesktop.grid(row= 0, column= 0, padx= 2, pady= 8, sticky= 'nesw')
        self.radiobutton_save_others_server.grid(row= 0, column= 1, padx= 2, pady= 8, sticky= 'nesw')
        self.combobox_save_others_server_segment.grid(row= 0, column= 2, padx= 10, pady= 8, sticky= 'nesw')

        self.radiobutton_save_others_wfmfile.grid(row= 1, column= 0, padx= 2, pady= 8, sticky= 'nesw')
        self.radiobutton_save_others_setupfile.grid(row= 1, column= 1, padx= 2, pady= 8, sticky= 'nesw', columnspan= 2)

        self.label_save_others_scopefolder.grid(row= 0, column= 0, padx= 5, pady= 8, sticky= 'nesw')
        self.entry_save_others_scopefolder.grid(row= 0, column= 1, padx= 5, pady= 8, sticky= 'nesw', columnspan= 3)
        self.button_save_others_browse_scopefolder.grid(row= 0, column= 4, padx= 5, pady= 8, sticky= 'nesw')

        self.label_save_others_channel.grid(row= 1, column= 0, padx= 5, pady= 8, sticky= 'nesw')
        self.combobox_save_others_channel.grid(row= 1, column= 1, padx= 5, pady= 8, sticky= 'nesw')
        
        self.label_save_others_filename.grid(row= 1, column= 2, padx= 5, pady= 8, sticky= 'nesw')
        self.entry_save_others_filename.grid(row= 1, column= 3, padx= 5, pady= 8, sticky= 'nesw')
        self.button_save_others_filename_save.grid(row= 1, column= 4, padx= 5, pady= 8, sticky= 'nesw')
        ###########################

        ## settings  ==============================================================================================================================================
        settings.apply('Save_Other_Setup_Config', {
            'SaveOtherLocation': self.intvar_save_others_savelocation, 
            'SaveOtherFileType': self.intvar_save_others_filetype, 
            'SaveOtherFolder': self.strvar_save_others_scopefolder, 
            'SaveOtherChannel': self.strvar_save_others_channel, 
            'SaveOtherFileName': self.strvar_save_others_filename, 
        })
        settings.apply('Save_Other_Selected_Values', {
            'SaveOtherServerCode': self.strvar_save_others_server_segment, 
        })

        # combobox options
        settings.setup_combobox(combobox= self.combobox_save_others_server_segment, combobox_var= self.strvar_save_others_server_segment, key= "SaveOtherServerCode",)

        ## else  ==============================================================================================================================================
        utils.move_mouse_entry_end(entry= self.entry_save_others_scopefolder)

        utils.block_by_choice_savesetup(
            var_value= self.intvar_save_others_filetype.get(), 
            non_used_list= [
                self.label_save_others_channel, 
                self.combobox_save_others_channel
            ],
            )            
        
        self.radiobutton_save_others_wfmfile.config(command= lambda: utils.block_by_choice_savesetup(
            var_value= self.intvar_save_others_filetype.get(), 
            non_used_list= [
                self.label_save_others_channel, 
                self.combobox_save_others_channel
            ],
            ))
        self.radiobutton_save_others_setupfile.config(command= lambda: utils.block_by_choice_savesetup(
            var_value= self.intvar_save_others_filetype.get(), 
            non_used_list= [
                self.label_save_others_channel, 
                self.combobox_save_others_channel
            ],
            ))

import tkinter as tk
from tkinter import messagebox, ttk
import configparser
import os
import sys
import ctypes
from tkinter import font

from ini_setting import Settings
from gui_frames import ScaleLabelFrame, ThresholdLabelFrame, ChannelLabelFrame, ControlLabelFrame, AcquisitionLabelFrame, MeasurementLabelFrame, MarkerLabelFrame, LabelNameLabelFrame, SaveImageLabelFrame, SaveOthersLabelFrame, LoadWmemoryLabelFrame, LoadSetupLabelFrame
from scope_functions import MXR


window_name= '[Keysight] MXR/EXR-Series Controller Pro_v1.0.0'

def enable_dpi_awareness_windows():
    """Try to enable DPI awareness on Windows. Call BEFORE creating Tk()."""
    if sys.platform != "win32":
        return False
    try:
        user32 = ctypes.windll.user32
        if hasattr(user32, "SetProcessDpiAwarenessContext"):
            user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
            return True
    except Exception:
        pass
    try:
        shcore = ctypes.windll.shcore
        shcore.SetProcessDpiAwareness(2)  # PROCESS_PER_MONITOR_DPI_AWARE
        return True
    except Exception:
        pass
    try:
        ctypes.windll.user32.SetProcessDPIAware()
        return True
    except Exception:
        pass
    return False

# DEVMODE for EnumDisplaySettings
class DEVMODEW(ctypes.Structure):
    _fields_ = [
        ("dmDeviceName", ctypes.c_wchar * 32),
        ("dmSpecVersion", ctypes.c_ushort),
        ("dmDriverVersion", ctypes.c_ushort),
        ("dmSize", ctypes.c_ushort),
        ("dmDriverExtra", ctypes.c_ushort),
        ("dmFields", ctypes.c_uint),
        ("dmOrientation", ctypes.c_short),
        ("dmPaperSize", ctypes.c_short),
        ("dmPaperLength", ctypes.c_short),
        ("dmPaperWidth", ctypes.c_short),
        ("dmScale", ctypes.c_short),
        ("dmCopies", ctypes.c_short),
        ("dmDefaultSource", ctypes.c_short),
        ("dmPrintQuality", ctypes.c_short),
        ("dmColor", ctypes.c_short),
        ("dmDuplex", ctypes.c_short),
        ("dmYResolution", ctypes.c_short),
        ("dmTTOption", ctypes.c_short),
        ("dmCollate", ctypes.c_short),
        ("dmFormName", ctypes.c_wchar * 32),
        ("dmLogPixels", ctypes.c_ushort),
        ("dmBitsPerPel", ctypes.c_uint),
        ("dmPelsWidth", ctypes.c_uint),
        ("dmPelsHeight", ctypes.c_uint),
        ("dmDisplayFlags", ctypes.c_uint),
        ("dmDisplayFrequency", ctypes.c_uint),
        ("dmICMMethod", ctypes.c_uint),
        ("dmICMIntent", ctypes.c_uint),
        ("dmMediaType", ctypes.c_uint),
        ("dmDitherType", ctypes.c_uint),
        ("dmReserved1", ctypes.c_uint),
        ("dmReserved2", ctypes.c_uint),
        ("dmPanningWidth", ctypes.c_uint),
        ("dmPanningHeight", ctypes.c_uint),
    ]

def get_primary_physical_resolution_enumdisplay():
    """Return (width, height) of primary display using EnumDisplaySettings (fallback to GetSystemMetrics)."""
    try:
        user32 = ctypes.windll.user32
        enum = user32.EnumDisplaySettingsW
        enum.argtypes = [ctypes.c_wchar_p, ctypes.c_uint, ctypes.POINTER(DEVMODEW)]
        ENUM_CURRENT_SETTINGS = -1
        dm = DEVMODEW()
        dm.dmSize = ctypes.sizeof(DEVMODEW)
        ok = enum(None, ENUM_CURRENT_SETTINGS, ctypes.byref(dm))
        if ok:
            return int(dm.dmPelsWidth), int(dm.dmPelsHeight)
    except Exception:
        pass
    try:
        user32 = ctypes.windll.user32
        return user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)
    except Exception:
        return (800, 600)

# ---------- reference list & helper ----------
REFERENCE_RESO = [
    (2560, 1600),  # primary requested reference
    (1920, 1200),
    (1920, 1080),
    (1366, 768),
    (3840, 2160),
    (1280, 800),
]

def pick_reference_by_aspect(mw, mh, refs=REFERENCE_RESO):
    target_ar = mw / mh
    best = None
    best_diff = 1e9
    for (rw, rh) in refs:
        ar = rw / rh
        diff = abs(ar - target_ar)
        if diff < best_diff:
            best_diff = diff
            best = (rw, rh)
    return best


def choose_available_font(root, preferred_list, fallback="TkDefaultFont"):
    avail = set(font.families(root))
    for fam in preferred_list:
        if fam in avail:
            return fam
    return fallback

# 第一個視窗取得scope id並開啟主視窗
def show_main_window(old_scope_ips):
    # 取得scope id
    selected_value = str_scope_ip.get()

    # 新增scope id
    if selected_value and selected_value not in old_scope_ips:
        config = configparser.ConfigParser()
        config.optionxform = str
        config.read(os.path.join(os.path.dirname(__file__), 'InitConfig_setup_new.ini'), encoding='utf-8',)
        config.set('Scope_IPs', f'IP_{len(old_scope_ips)-1}', selected_value)

        # 寫回ini
        with open(os.path.join(os.path.dirname(__file__), 'InitConfig_setup_new.ini'), 'w') as configfile:
            config.write(configfile)
        
    # 關閉第一個視窗
    id_window.destroy()
    
    # 創建主視窗
    main_window(scope_ip= selected_value)
    

# =====================================================================================================================================================
def main_window(scope_ip):

    def close_window():
        if messagebox.askyesno('Message', 'Exit?'):
            settings.save()
            # window.destroy()
            sys.exit()

    class ToolTip:
        def __init__(self, widget, text):
            self.widget = widget
            self.text = text
            self.tip_window = None
            self.widget.bind("<Enter>", self.show_tip)
            self.widget.bind("<Leave>", self.hide_tip)

        def show_tip(self, event= None):
            "Display text in tooltip window"
            if self.tip_window or not self.text:
                return
            x, y, cx, cy = self.widget.bbox("insert")
            if not x == None:
                x += self.widget.winfo_rootx() + 57
                y += self.widget.winfo_rooty() + 21
                self.tip_window = tw = tk.Toplevel(self.widget)
                tw.wm_overrideredirect(True)
                tw.wm_geometry("+%d+%d" % (x, y))
                label = tk.Label(tw, text=self.text, justify=tk.LEFT,
                                background="#ffffe0", relief=tk.SOLID, borderwidth=1,
                                font=("tahoma", "8", "normal"))
                label.pack(ipadx=1)
            else:
                return

        def hide_tip(self, event=None):
            if self.tip_window:
                self.tip_window.destroy()
                self.tip_window = None


    # 整個程式只讀取一次 INI
    settings = Settings(f"{os.path.join(os.path.dirname(__file__), 'InitConfig_setup_new.ini')}")
    try:
        mxr = MXR(scope_ip= scope_ip)
    except ConnectionError as e:
        messagebox.showerror('Error', str(e))
        close_window()
    else:
        # 連線成功後執行主程式的其他工作    

        # Get physical resolution (prefer EnumDisplaySettings)
        if sys.platform == "win32":
            phys_w, phys_h = get_primary_physical_resolution_enumdisplay()
        else:
            # non-windows: fallback to tkinter reported screen size later
            phys_w, phys_h = None, None
        print("physical resolution (fallback) ->", phys_w, phys_h)


        window = tk.Tk()
        window.title(window_name)

        # If physical resolution not available (non-windows), use Tk reported screen
        # 取得螢幕解析度（像素）
        tk_screen_w = window.winfo_screenwidth()
        tk_screen_h = window.winfo_screenheight()
        print("Tk reported screen ->", tk_screen_w, tk_screen_h)

        if not phys_w or not phys_h:
            screen_w, screen_h = tk_screen_w, tk_screen_h
        else:
            screen_w, screen_h = phys_w, phys_h

        # pick reference by aspect and compute scale (resolution-primary)
        ref_w, ref_h = pick_reference_by_aspect(screen_w, screen_h)
        res_scale = min(screen_w / ref_w, screen_h / ref_h)
        if res_scale <= 0:
            res_scale = 1.0

        print("selected ref:", (ref_w, ref_h), "res_scale:", round(res_scale, 3))

        
        # 設定style ========================================================================================================================================================================
        style = ttk.Style(window)
        style.theme_use('clam')

        # 依照參考圖片設定的近似色
        C = {
            "window": "#075568",       # 視窗外圍
            "panel": "#002329",        # 面板背景
            "border": "#8CAFB1",       # 面板框線
            "cyan": "#8CC6CF",         # 淺青色元件
            "input": "#E8F2F3",        # Entry 背景
            "combo": "#CDE6E9",        # Combobox 背景
            "text": "#D9EEEE",         # 一般文字
            "pink": "#F0B9C9",         # RadioButton 文字
            "yellow": "#FFF6A5",       # Checkbutton 文字1
            "light_blue": "#78C8E8",       # Checkbutton 文字2
            "blue": "#59C6E8",         # 主按鈕
            "blue_hover": "#43B5D9",
            "dark_blue_hover": "#338CA7",
            "dark_cyan": "#5EA4AF", 
            "deep_dark_cyan": "#49818A", 
            "dark_text": "#002329",
        }

        # -------------------------
        # 自訂 Checkbutton 方框圖片
        # 未選取：空心方框
        # 已選取：實心青色方框
        # -------------------------
        
        # 保留圖片參照，避免 PhotoImage 被回收
        checkbox_images = []   

        def create_checkbox_style(style, style_name, color, element_name):
            """建立無勾號的 Checkbutton：選取後方框填滿指定顏色。"""

            def make_box(selected):
                img = tk.PhotoImage(width=24, height=16)

                # 空框底色
                img.put(C['panel'], to=(0, 0, 24, 16))

                # 方框外框
                img.put(color, to=(1, 1, 15, 2))
                img.put(color, to=(1, 14, 15, 15))
                img.put(color, to=(1, 1, 2, 15))
                img.put(color, to=(14, 1, 15, 15))

                # 選取時填滿，不畫勾勾
                if selected:
                    img.put(color, to=(5, 5, 11, 11))

                checkbox_images.append(img)
                return img

            unchecked_img = make_box(selected=False)
            checked_img = make_box(selected=True)

            indicator_name = f"{element_name}.indicator"

            style.element_create(
                indicator_name,
                "image",
                unchecked_img,
                ("selected", checked_img),
            )

            style.layout(
                style_name,
                [
                    (
                        "Checkbutton.padding",
                        {
                            "sticky": "nswe",
                            "children": [
                                (indicator_name, {"side": "left", "sticky": ""}),
                                ("Checkbutton.label", {"side": "left", "sticky": "nswe"}),
                            ],
                        },
                    )
                ],
            )

            style.configure(
                style_name,
                background= C['panel'],
                foreground=color,
                padding=3,
                font=("Candara", max(8, int(round(10 * res_scale))), 'bold'),
            )
            style.map(
                style_name,
                background=[("active", C['panel'])],
            )
        # -------------------------
        # ttk 樣式
        # -------------------------

        # 面板
        style.configure("Panel.TFrame", 
                        background=C["panel"])

        style.configure("Panel.TLabelframe",
            background=C["panel"],
            bordercolor=C["border"],
            relief="solid",
            padding=5,
        )
        style.configure("Panel.TLabelframe.Label",
            background=C["panel"],
            foreground="#AFCBCD",
            font=("Candara", 10, "bold"),
        )

        # 標籤
        ui_label_font= font.Font(root= window, family= 'Candara', size= max(8, int(round(10 * res_scale))), weight= 'bold')
        style.configure( "Panel.TLabel",
            background= C["panel"],
            foreground= C["text"],
            font= ui_label_font,
            anchor="center",  # 文字在 Label 內置中
        )
        style.map("Panel.TLabel",
            background=[("disabled", C["panel"])],
            foreground=[("disabled", "#686C6C")],
        )
        
        # 一般高度按鈕
        ui_button_font= font.Font(
            root= window, 
            family= f'Candara', 
            size= max(8, int(round(10 * res_scale))), 
            weight= 'bold'
            )        
        style.configure("HeightOne.TButton",
            background= C["cyan"],
            foreground= C["dark_text"],
            borderwidth= 0,
            padding= 5,
            font= ui_button_font,
        )
        style.map("HeightOne.TButton",
            background=[
                ("pressed", C["deep_dark_cyan"]),
                ("active", C["dark_cyan"]),
                ("disabled", "#686C6C")
            ],
        )

        # 雙倍高度按鈕
        style.configure("HeightTwo.TButton",
            background= C["cyan"],
            foreground= C["dark_text"],
            borderwidth= 0,
            padding= 10,
            font= ui_button_font,
        )
        style.map("HeightTwo.TButton",
            background=[
                ("pressed", C["deep_dark_cyan"]),
                ("active", C["dark_cyan"]),
                ("disabled", "#686C6C"), 
            ],
        )

        # 亮藍色主按鈕
        style.configure("Primary.TButton",
            background= C["blue"],
            foreground= "white",
            borderwidth= 0,
            padding= 10,
            font= ui_button_font,
        )
        style.map("Primary.TButton",
            background=[
                ("pressed", C["dark_blue_hover"]),
                ("active", C["blue_hover"]),
                ("disabled", "#686C6C"), 
            ],
        )

        # Entry
        ui_entry_font= font.Font(
            root= window, 
            family= f'Calibri', 
            size= min(10, int(round((10-1) * res_scale)))
            )        
        style.configure("TEntry",
            fieldbackground= C["input"],
            foreground= C["dark_text"],
            insertcolor= C["dark_text"],
            borderwidth= 0,
            padding= 6,
            font= ui_entry_font
        )
        style.map("TEntry",
            fieldbackground= [("disabled", "#686C6C")],
            foreground=[("disabled", "#4D4D4D")],
        )
        
        # Combobox
        ui_combobox_font= font.Font(
            root= window, 
            family= f'Calibri', 
            size= max(10, int(round((10-1) * res_scale)))
            )        
        style.configure("TCombobox",
            fieldbackground= C["combo"],
            background= C["combo"],
            foreground= C["dark_text"],
            arrowcolor= "#A7A7A7",
            borderwidth= 0,
            padding= 4,
            font= ui_combobox_font
        )
        style.map("TCombobox",
            fieldbackground=[
                ("readonly", C["combo"]),
                ("disabled", "#686C6C"),
            ],
            selectbackground=[
                ("readonly", C["combo"]), 
                ("disabled", "#686C6C")
            ],
            selectforeground=[
                ("readonly", C["dark_text"]),
                ("disabled", "#4D4D4D")
            ],
        )

        # RadioButton (pink)
        ui_radiobutton_font= font.Font(
            root= window, 
            family= f'Candara', 
            size= max(8, int(round(10 * res_scale))), 
            weight= 'bold'
            )
        style.configure("Pink.TRadiobutton",
            background= C["panel"],
            foreground= C["pink"],
            indicatorcolor= C["cyan"],
            padding= 4,
            font= ui_radiobutton_font,
        )
        style.map("Pink.TRadiobutton",
            background= [("active", C["panel"])],
            indicatorcolor=[
                ("selected", C["pink"]),
                ("!selected", C["cyan"]),
            ],
        )

        # RadioButton (orange)
        style.configure("Orange.TRadiobutton",
            background= C["panel"],
            foreground= '#F6C6AD',
            indicatorcolor= C["cyan"],
            padding= 4,
            font= ui_radiobutton_font,
        )
        style.map("Orange.TRadiobutton",
            background= [("active", C["panel"])],
            indicatorcolor=[
                ("selected", '#F6C6AD'),
                ("!selected", C["cyan"]),
            ],
        )

        # RadioButton (dark pink)
        style.configure("DarkPink.TRadiobutton",
            background= C["panel"],
            foreground= '#E59EDD',
            indicatorcolor= C["cyan"],
            padding= 4,
            font= ui_radiobutton_font,
        )
        style.map("DarkPink.TRadiobutton",
            background= [("active", C["panel"])],
            indicatorcolor=[
                ("selected", '#E59EDD'),
                ("!selected", C["cyan"]),
            ],
        )

        # 建立黃色、藍色兩種 Checkbutton 樣式
        create_checkbox_style(
            style, "Yellow.TCheckbutton", C['yellow'], "Yellow"
        )
        create_checkbox_style(
            style, "Blue.TCheckbutton", C['light_blue'], "Blue"
)        

        # # -------------------------
        # # 設定按鈕大小, 初始按鈕尺寸以 dpi_scale 調整（width/height 為字元/行數）
        # def set_button_size(base_btn_w, base_btn_h):
        #     btn_w = max(4, int(round(base_btn_w * res_scale)))
        #     btn_h = max(1, int(round(base_btn_h * res_scale)))

        #     return btn_w, btn_h
        
        # def set_entry_width(base_entry_width):
        #     entry_w = max(10, int(round(base_entry_width * res_scale)))
        #     return entry_w
        
        # entry_width_scale_area= set_entry_width(base_entry_width= 20)
        # button_width_scale_area, button_height_scale_area= set_button_size(base_btn_w= 20, base_btn_h= 1)

        # =============================================================================================================================================================================

        # initial window size (occupy a ratio of monitor)
        win_w = int(screen_w * 0.9)
        win_h = int(screen_h * 0.8)
        window.geometry(f"{win_w}x{win_h}")
        window.minsize(360, 240)

        # # window.geometry('1500x760+2+2')
        window.geometry('+2+2')
        window.configure(bg= '#075568')
        # window.resizable(True, True)

        window.rowconfigure(0 , weight= 1, uniform= 'row')
        window.columnconfigure(0 , weight= 2, uniform= 'col')
        window.columnconfigure(1 , weight= 5, uniform= 'col')

        frame_left= tk.Frame(master= window, background= '#075568')
        frame_right= tk.Frame(master= window, background= '#075568')

        frame_left.grid(row= 0, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        frame_right.grid(row= 0, column= 1, padx= 2, pady= 2, sticky= 'nesw')

        # Left Area  ==============================================================================================================================================
        
        # Scale/Offset/Trigger  ===================================================================================================================================

        scale_frame = ScaleLabelFrame(master= frame_left, settings= settings, mxr= mxr)
        threshold_frame = ThresholdLabelFrame(master= frame_left, settings= settings, mxr= mxr)
        control_frame = ControlLabelFrame(master= frame_left, settings= settings, mxr= mxr)
        acquisition_frame = AcquisitionLabelFrame(master= frame_left, settings= settings, mxr= mxr)

        # Right Area  ==============================================================================================================================================
        frame_right_top= tk.Frame(master= frame_right, background= '#075568')
        frame_right_bottom_left= tk.Frame(master= frame_right, background= '#075568')
        frame_right_bottom_right= tk.Frame(master= frame_right, background= '#075568')

        measurement_frame= MeasurementLabelFrame(master= frame_right_top, settings= settings, mxr= mxr)
        marker_frame= MarkerLabelFrame(master= frame_right_bottom_left, settings= settings, mxr= mxr)
        labelname_frame= LabelNameLabelFrame(master= frame_right_bottom_left, settings= settings, mxr= mxr)
        saveimage_frame= SaveImageLabelFrame(master= frame_right_bottom_left, settings= settings, mxr= mxr)
        saveothers_frame= SaveOthersLabelFrame(master= frame_right_bottom_right, settings= settings, mxr= mxr)
        loadwmemory_frame= LoadWmemoryLabelFrame(master= frame_right_bottom_right, settings= settings, mxr= mxr)

        channel_frame = ChannelLabelFrame(master= frame_left, frame= labelname_frame, settings= settings, mxr= mxr)
        loadsetup_frame= LoadSetupLabelFrame(master= frame_right_bottom_right, frame= labelname_frame, settings= settings, mxr= mxr)
        ################################################
        # Weight  ==============================================================================================================================================
        frame_left.rowconfigure(0, weight= 4, uniform= 'row')  # scale/offset/trigger
        frame_left.rowconfigure(1, weight= 4, uniform= 'row')  # threshold
        frame_left.rowconfigure(2, weight= 2, uniform= 'row')  # channel
        frame_left.rowconfigure(3, weight= 2, uniform= 'row')  # control
        frame_left.rowconfigure(4, weight= 2, uniform= 'row')  # acquisition

        frame_left.columnconfigure(0, weight= 1, uniform= 'col')

        frame_right.rowconfigure(0, weight= 3, uniform= 'row')  # right top
        frame_right.rowconfigure(1, weight= 5, uniform= 'row')  # right bottom

        frame_right.columnconfigure(0, weight= 1, uniform= 'col')  # right bottom left
        frame_right.columnconfigure(1, weight= 1, uniform= 'col')  # right bottom right

        frame_right_top.rowconfigure(0, weight= 1, uniform= 'row')  # measurement
        frame_right_top.columnconfigure(0, weight= 1, uniform= 'col')

        frame_right_bottom_left.rowconfigure(0, weight= 3, uniform= 'row')  # marker
        frame_right_bottom_left.rowconfigure(1, weight= 3, uniform= 'row')  # label/bookmark
        frame_right_bottom_left.rowconfigure(2, weight= 2, uniform= 'row')  # save image
        frame_right_bottom_left.columnconfigure(0, weight= 1, uniform= 'col')

        frame_right_bottom_right.rowconfigure(0, weight= 4, uniform= 'row')  # save others
        frame_right_bottom_right.rowconfigure(1, weight= 3, uniform= 'row')  # load waveform
        frame_right_bottom_right.rowconfigure(2, weight= 5, uniform= 'row')  # load setup
        frame_right_bottom_right.columnconfigure(0, weight= 1, uniform= 'col')
        ###########################
        
        # Grid  ==============================================================================================================================================
        scale_frame.grid(row= 0, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        threshold_frame.grid(row= 1, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        channel_frame.grid(row= 2, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        control_frame.grid(row= 3, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        acquisition_frame.grid(row= 4, column= 0, padx= 2, pady= 2, sticky= 'nesw')

        frame_right_top.grid(row= 0, column= 0, padx= 2, pady= 2, columnspan= 2, sticky= 'nesw')
        frame_right_bottom_left.grid(row= 1, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        frame_right_bottom_right.grid(row= 1, column= 1, padx= 2, pady= 2, sticky= 'nesw')

        measurement_frame.grid(row= 0, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        
        marker_frame.grid(row= 0, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        labelname_frame.grid(row= 1, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        saveimage_frame.grid(row= 2, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        
        saveothers_frame.grid(row= 0, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        loadwmemory_frame.grid(row= 1, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        loadsetup_frame.grid(row= 2, column= 0, padx= 2, pady= 2, sticky= 'nesw')
        ###########################

        # ToolTip(combobox_voltage_scale, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_voltage_offset, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_trigger_level, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(button_waveform_intensity, '可用滑鼠滾輪調整數字大小')
        # ToolTip(combobox_start_risefall, '嗚啦!')
        # ToolTip(combobox_start_N, '呀哈!')
        # ToolTip(combobox_stop_risefall, '噗嚕!')
        # ToolTip(combobox_general_percent_top, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_general_percent_middle, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_general_percent_base, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_general_value_top, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_general_value_middle, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_general_value_base, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_risefall_percent_top, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_risefall_percent_base, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_risefall_value_top, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(combobox_risefall_value_base, '可用滑鼠滾輪選擇\n新增選項: 輸入後按Enter\n刪除選項: 選擇後按Delete')
        # ToolTip(entry_label_4, '133 221 333 123 111')
        # ToolTip(entry_label_6, '電倉鼠!')
        # ToolTip(button_autoscale, '好的不得了')
        # ToolTip(button_clear_display, '嗚嚕嗚啦')
        # ToolTip(button_default, '6666')
        # ToolTip(checkbutton_marker_2, '防塵套不要亂丟')
        # ToolTip(checkbutton_marker_9, '花椒串')
        # ToolTip(combobox_channel_single, '累')
        # ToolTip(combobox_channel_delta_start, '隨波逐流的')
        # ToolTip(combobox_channel_delta_stop, '人生')
        # # ToolTip(e_image_folder, '自己打字，按按鈕會幫你新增資料夾')
        # ToolTip(entry_image, '嗚哩哩')
        # ToolTip(entry_image_pc_folder, '可以直接存電腦啦~')
        # ToolTip(entry_wmemory_folder, '自己打字，按按鈕會幫你新增資料夾')
        # ToolTip(entry_other_file, 'Channel要選對欸')
        # ToolTip(entry_wmemory_pc_folder, '示波器有沒有先存檔ㄏㄚˋ')
        # ToolTip(entry_wmemory_2, '呀哈呀哈')
        # ToolTip(entry_wmemory_4, '噗嚕!')

        # ToolTip(text_result_mean_3, '取小數點後三位')
        # ToolTip(text_result_minmax_7, '無條件捨去')
        # ToolTip(text_result_minmax_9, '芭樂綠茶')
        # ToolTip(text_result_mean_12, '多多檢查')
        
        window.protocol('WM_DELETE_WINDOW', close_window)

        window.mainloop()

# 選擇 Scope IP ============================================================================================================================================

config_initial = configparser.ConfigParser()
config_initial.optionxform = str
config_initial.read(os.path.join(os.path.dirname(__file__), 'InitConfig_setup_new.ini'), encoding='UTF-8',)

scope_ips= []
for i in range(len(config_initial['Scope_IPs'])):
    scope_ips.append(config_initial['Scope_IPs'][f'IP_{i}'])
scope_ips.append('')

# Enable DPI awareness on Windows BEFORE creating Tk
dpi_awared = enable_dpi_awareness_windows()
print("enable_dpi_awareness_windows ->", dpi_awared)

id_window = tk.Tk()
id_window.title(window_name)
id_window.resizable(width= False, height= False)
id_window.geometry('+500+150')
id_window.configure(background= '#075568')

label_scope_ip = tk.Label(id_window, text= 'Enter Scope IP', background= '#075568', fg= '#D9EEEE', font= ('Candara', 12, 'bold'),)
str_scope_ip = tk.StringVar()
combobox_scope_ip = ttk.Combobox(id_window, 
                           foreground= '#002329', 
                           textvariable= str_scope_ip, values= scope_ips)
button_scope_ip = tk.Button(id_window, text= 'OK', width= 10, height= 1, 
                       background= '#8CC6CF', 
                       fg= '#002329', 
                       font= ('Candara', 12, 'bold'), 
                       command= lambda: show_main_window(old_scope_ips= scope_ips), )

label_note = tk.Label(id_window, text= '★★★ 確認電腦IP與Scope在同一網域 ★★★', 
                background= '#075568', fg= '#FFF6A5', font= ('Candara', 14, 'bold'),)

label_scope_ip.pack(padx= 5, pady= 5)
combobox_scope_ip.pack(padx= 5, pady= 5)
button_scope_ip.pack(padx= 5, pady= 5)
label_note.pack(padx= 5, pady= 5)

id_window.mainloop()

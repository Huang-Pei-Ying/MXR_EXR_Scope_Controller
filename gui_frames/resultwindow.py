import tkinter as tk
from tkinter import ttk


class ResultsWindow:
    def __init__(self, parent, mxr):
        self.window = tk.Toplevel(parent)
        self.window.title("Results")
        self.window.geometry("1800x600")
        self.window.configure(bg="#bdbdbd")

        self.window.rowconfigure(1, weight=1)
        self.window.columnconfigure(0, weight=1)

        title = tk.Label(
            self.window,
            text="Results",
            font=("Candara", 20, "bold"),
            fg="#777777",
            bg="#bdbdbd",
            anchor="w",
        )
        title.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=12,
            pady=(0, 10),
        )

        table_frame = tk.Frame(self.window, bg="#bdbdbd")
        table_frame.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=12,
            pady=5,
        )
        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

        columns = ("measurement", "current", "mean", "min", "max", "count")

        style = ttk.Style(self.window)
        style.configure(
            "Results.Treeview",
            font=("Times New Roman", 12),
            rowheight=38,
            background="#eee8e2",
            fieldbackground="#eee8e2",
            foreground="#292929",
        )
        style.configure(
            "Results.Treeview.Heading",
            font=("Candara", 12, "bold"),
            background="#e5ddd5",
            foreground="#873600",
            padding=10,
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Results.Treeview",
        )

        headings = {
            "measurement": "Measurement",
            "current": "Current",
            "mean": "Mean",
            "min": "Min",
            "max": "Max",
            "count": "Count",
        }

        widths = {
            "measurement": 250,
            "current": 280,
            "mean": 280,
            "min": 280,
            "max": 280,
            "count": 150,
        }

        for column in columns:
            self.table.heading(column, text=headings[column])
            self.table.column(
                column,
                width=widths[column],
                minwidth=100,
                anchor="center",
            )

        # 從 function.py 取得資料
        for row in mxr.extract_results():
            self.table.insert("", "end", values=row)

        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview,
        )
        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.table.xview,
        )

        self.table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set,
        )

        self.table.grid(row=0, column=0, sticky="nsew")
        vertical_scrollbar.grid(row=0, column=1, sticky="ns")
        horizontal_scrollbar.grid(row=1, column=0, sticky="ew")

        # 在資料儲存格上連點兩下，複製該格內容
        self.table.bind("<Double-Button-1>", self._copy_cell_on_double_click)

        close_button = tk.Button(
            self.window,
            text="Close",
            font=("Candara", 12),
            fg="white",
            bg="#001f24",
            activebackground="#123940",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=10,
            command=self.window.destroy,
        )
        close_button.grid(
            row=2,
            column=0,
            sticky="e",
            padx=25,
            pady=20,
        )

    def _copy_cell_on_double_click(self, event):
        # 只複製資料格，不處理標題或空白區域
        if self.table.identify_region(event.x, event.y) != "cell":
            return "break"

        item_id = self.table.identify_row(event.y)
        column_id = self.table.identify_column(event.x)

        if not item_id or not column_id:
            return "break"

        # Treeview 欄位編號從 #1 開始，Python 索引從 0 開始
        column_index = int(column_id[1:]) - 1
        values = self.table.item(item_id, "values")

        if column_index >= len(values):
            return "break"

        cell_text = str(values[column_index])

        self.window.clipboard_clear()
        self.window.clipboard_append(cell_text)
        self.window.update()

        return "break"






# import tkinter as tk
# from tkinter import ttk


# class ResultsWindow:
#     def __init__(self, parent, mxr):
#         self.window = tk.Toplevel(parent)
#         self.window.title("Results")
#         self.window.geometry("1100x600")
#         self.window.configure(bg="#bdbdbd")

#         self.window.rowconfigure(1, weight=1)
#         self.window.columnconfigure(0, weight=1)

#         # 記錄目前點選的儲存格：(item_id, column_index)
#         self._active_cell = None

#         title = tk.Label(
#             self.window,
#             text="Results",
#             font=("Candara", 20, "bold"),
#             fg="#777777",
#             bg="#bdbdbd",
#             anchor="w",
#         )
#         title.grid(
#             row=0,
#             column=0,
#             sticky="ew",
#             padx=12,
#             pady=(0, 10),
#         )

#         table_frame = tk.Frame(self.window, bg="#bdbdbd")
#         table_frame.grid(
#             row=1,
#             column=0,
#             sticky="nsew",
#             padx=12,
#             pady=5,
#         )
#         table_frame.rowconfigure(0, weight=1)
#         table_frame.columnconfigure(0, weight=1)

#         columns = ("measurement", "current", "mean", "min", "max", "count")

#         style = ttk.Style(self.window)

#         style.configure(
#             "Results.Treeview",
#             font=("Times New Roman", 12),
#             rowheight=38,
#             background="#eee8e2",
#             fieldbackground="#eee8e2",
#             foreground="#292929",
#         )

#         style.configure(
#             "Results.Treeview.Heading",
#             font=("Candara", 12, "bold"),
#             background="#e5ddd5",
#             foreground="#873600",
#             padding=10,
#         )

#         self.table = ttk.Treeview(
#             table_frame,
#             columns=columns,
#             show="headings",
#             style="Results.Treeview",
#             selectmode="browse",
#         )

#         headings = {
#             "measurement": "Measurement",
#             "current": "Current",
#             "mean": "Mean",
#             "min": "Min",
#             "max": "Max",
#             "count": "Count",
#         }

#         widths = {
#             "measurement": 220,
#             "current": 180,
#             "mean": 180,
#             "min": 180,
#             "max": 180,
#             "count": 120,
#         }

#         for column in columns:
#             self.table.heading(column, text=headings[column])
#             self.table.column(
#                 column,
#                 width=widths[column],
#                 minwidth=100,
#                 anchor="center",
#             )

#         # 從 function.py 取得資料
#         for row in mxr.extract_results():
#             self.table.insert("", "end", values=row)

#         vertical_scrollbar = ttk.Scrollbar(
#             table_frame,
#             orient="vertical",
#             command=self.table.yview,
#         )
#         horizontal_scrollbar = ttk.Scrollbar(
#             table_frame,
#             orient="horizontal",
#             command=self.table.xview,
#         )

#         self.table.configure(
#             yscrollcommand=vertical_scrollbar.set,
#             xscrollcommand=horizontal_scrollbar.set,
#         )

#         self.table.grid(row=0, column=0, sticky="nsew")
#         vertical_scrollbar.grid(row=0, column=1, sticky="ns")
#         horizontal_scrollbar.grid(row=1, column=0, sticky="ew")

#         # 點選資料格時，記錄該格位置
#         self.table.bind("<ButtonRelease-1>", self._on_cell_click)

#         # Ctrl+C 複製目前點選的單一儲存格
#         self.table.bind("<Control-c>", self._copy_active_cell)
#         self.table.bind("<Control-C>", self._copy_active_cell)

#         close_button = tk.Button(
#             self.window,
#             text="Close",
#             font=("Candara", 12),
#             fg="white",
#             bg="#001f24",
#             activebackground="#123940",
#             activeforeground="white",
#             relief="flat",
#             padx=20,
#             pady=10,
#             command=self.window.destroy,
#         )
#         close_button.grid(
#             row=2,
#             column=0,
#             sticky="e",
#             padx=25,
#             pady=20,
#         )

#     def _on_cell_click(self, event):
#         """記錄滑鼠點選的資料儲存格。"""

#         # 若點到標題、捲軸區或空白處，就清除目前儲存格
#         if self.table.identify_region(event.x, event.y) != "cell":
#             self._active_cell = None
#             return

#         item_id = self.table.identify_row(event.y)
#         column_id = self.table.identify_column(event.x)  # 例如 "#1"

#         if not item_id or not column_id:
#             self._active_cell = None
#             return

#         # "#1" 轉成索引 0、"#2" 轉成索引 1，以此類推
#         column_index = int(column_id[1:]) - 1
#         self._active_cell = (item_id, column_index)

#     def _copy_active_cell(self, event=None):
#         """將目前點選的單一儲存格複製到剪貼簿。"""

#         if self._active_cell is None:
#             return "break"

#         item_id, column_index = self._active_cell
#         values = self.table.item(item_id, "values")

#         if column_index >= len(values):
#             return "break"

#         cell_text = str(values[column_index])

#         self.window.clipboard_clear()
#         self.window.clipboard_append(cell_text)
#         self.window.update()

#         return "break"




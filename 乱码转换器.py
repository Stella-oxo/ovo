import tkinter as tk
from tkinter import ttk
import ctypes

# 开启 Windows 高分屏适配，解决画面模糊问题
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

class MojibakeConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("GBK / UTF-8 乱码转换器")
        self.root.geometry("700x520")
        self.root.configure(bg="#f8f9fa") # 更现代的极浅灰背景色

        # 统一定义现代化字体
        self.font_main = ("Microsoft YaHei UI", 10)
        self.font_label = ("Microsoft YaHei UI", 10, "bold")

        # 使用现代风格的 ttk 控件
        style = ttk.Style()
        style.theme_use('clam') # 使用较现代的主题
        style.configure("TButton", font=self.font_main, padding=5)
        style.configure("TCheckbutton", font=self.font_main, background="#f8f9fa")

        # 顶部按钮区
        btn_frame = tk.Frame(self.root, bg="#f8f9fa")
        btn_frame.pack(pady=(15, 5), fill=tk.X, padx=20)

        ttk.Button(btn_frame, text="自动转换", command=self.auto_convert).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(btn_frame, text="中文 → 乱码", command=self.to_mojibake).pack(side=tk.LEFT, padx=10)
        ttk.Button(btn_frame, text="乱码 → 中文", command=self.to_chinese).pack(side=tk.LEFT, padx=10)

        self.lossless_var = tk.BooleanVar()
        ttk.Checkbutton(btn_frame, text="无损模式 (xxNN转义，可原样还原)", variable=self.lossless_var).pack(side=tk.LEFT, padx=15)

        # 提示文字
        tk.Label(self.root, text="粘贴文本 → 选择方向（或自动判断） → 下方查看结果。快捷键 Ctrl+Enter", 
                 fg="#888888", bg="#f8f9fa", font=("Microsoft YaHei UI", 9)).pack(anchor="w", padx=22, pady=(0, 10))

        # 输入区
        tk.Label(self.root, text="输入", bg="#f8f9fa", font=self.font_label, fg="#333333", anchor="w").pack(fill=tk.X, padx=20)
        self.input_text = tk.Text(self.root, height=8, wrap=tk.WORD, font=self.font_main, 
                                  bg="white", relief="flat", highlightthickness=1, highlightbackground="#cccccc")
        self.input_text.pack(pady=(5, 15), fill=tk.X, padx=20)
        # 留空，不填入默认文字

        # 输出区
        tk.Label(self.root, text="输出", bg="#f8f9fa", font=self.font_label, fg="#333333", anchor="w").pack(fill=tk.X, padx=20)
        self.output_text = tk.Text(self.root, height=8, wrap=tk.WORD, font=self.font_main, 
                                   bg="white", relief="flat", highlightthickness=1, highlightbackground="#cccccc")
        self.output_text.pack(pady=(5, 20), fill=tk.X, padx=20)
        # 留空，不填入默认乱码

        # 快捷键绑定
        self.root.bind('<Control-Return>', lambda event: self.auto_convert())

    def to_mojibake(self):
        text = self.input_text.get("1.0", "end-1c")
        if not text.strip():
            return
        try:
            # 中文 -> UTF-8编码 -> GBK解码 -> 乱码
            result = text.encode('utf-8').decode('gbk', errors='replace')
        except Exception:
            result = "转换失败：包含无法转换的字符"
        
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", result)

    def to_chinese(self):
        text = self.input_text.get("1.0", "end-1c")
        if not text.strip():
            return
        try:
            # 乱码 -> GBK编码 -> UTF-8解码 -> 中文
            result = text.encode('gbk').decode('utf-8', errors='replace')
        except Exception:
            result = "转换失败：包含无法转换的字符"
            
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", result)

    def auto_convert(self):
        text = self.input_text.get("1.0", "end-1c").strip()
        if not text:
            return
        
        # 简单启发式判断：如果包含典型乱码特征，则尝试还原
        mojibake_keywords = ['锟斤拷', '烫烫烫', '鎴', '閲', '悶', '瀹', '氫', '簡', '浣', '犲', 'ソ']
        is_mojibake = any(kw in text for kw in mojibake_keywords)
        
        if is_mojibake:
            self.to_chinese()
        else:
            # 尝试反向转，如果转出来没报错，说明原本就是乱码
            try:
                test = text.encode('gbk').decode('utf-8', errors='strict')
                if len(test) > 0:
                    self.to_chinese()
                    return
            except:
                pass
            self.to_mojibake()

if __name__ == "__main__":
    root = tk.Tk()
    app = MojibakeConverter(root)
    root.mainloop()
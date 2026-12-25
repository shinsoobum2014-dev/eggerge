"""Tkinter desktop application for UAI."""
import tkinter as tk
from tkinter import ttk, messagebox
from .assistant import UAssistant

class UAIApp:
    def __init__(self, root):
        self.root=root
        self.root.title("UAI — Universal Artificial Intelligence")
        self.root.geometry("940x680")
        self.root.minsize(720,520)
        self.assistant=UAssistant()
        self._build()
        self._load_history()

    def _build(self):
        self.root.configure(bg="#101827")
        header=tk.Frame(self.root,bg="#17243a",padx=18,pady=14); header.pack(fill="x")
        tk.Label(header,text="UAI",font=("Segoe UI",22,"bold"),fg="#ffffff",bg="#17243a").pack(side="left")
        tk.Label(header,text="Universal Artificial Intelligence  •  Local LLM 0.6.0",font=("Segoe UI",10),fg="#b8c7dc",bg="#17243a").pack(side="left",padx=14)
        body=tk.Frame(self.root,bg="#101827",padx=16,pady=14); body.pack(fill="both",expand=True)
        self.chat=tk.Text(body,wrap="word",state="disabled",font=("Segoe UI",11),bg="#182438",fg="#e8eef7",insertbackground="white",relief="flat",padx=14,pady=12)
        self.chat.pack(fill="both",expand=True)
        self.chat.tag_configure("user",foreground="#83c5ff",spacing1=10)
        self.chat.tag_configure("assistant",foreground="#b8efc5",spacing1=10)
        self.chat.tag_configure("meta",foreground="#aab7ca")
        controls=tk.Frame(body,bg="#101827"); controls.pack(fill="x",pady=(12,0))
        self.entry=tk.Text(controls,height=3,wrap="word",font=("Segoe UI",11),bg="#22324a",fg="white",insertbackground="white",relief="flat",padx=10,pady=8)
        self.entry.pack(side="left",fill="x",expand=True)
        self.entry.bind("<Control-Return>",self._send_event)
        ttk.Button(controls,text="보내기",command=self.send).pack(side="left",padx=(10,0),ipady=12)
        footer=tk.Label(body,text="안내: 첫 사용 전 /model download 로 로컬 Qwen 모델을 준비하세요. /model status 로 상태 확인",bg="#101827",fg="#8fa2bc",font=("Segoe UI",9))
        footer.pack(anchor="w",pady=(8,0))

    def _append(self, role, text):
        self.chat.configure(state="normal")
        label="나" if role=="user" else "UAI"
        self.chat.insert("end",f"{label}\n{text}\n\n",role)
        self.chat.configure(state="disabled"); self.chat.see("end")

    def _load_history(self):
        for row in self.assistant.db.recent_messages(100):
            self._append(row["role"],row["content"])

    def _send_event(self,event):
        self.send(); return "break"

    def send(self):
        message=self.entry.get("1.0","end").strip()
        if not message: return
        self.entry.delete("1.0","end")
        self._append("user",message)
        try:
            reply=self.assistant.chat(message)
            self._append("assistant",reply)
        except Exception as exc:
            messagebox.showerror("UAI 오류",str(exc))

def launch():
    root=tk.Tk()
    UAIApp(root)
    root.mainloop()

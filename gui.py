import tkinter as tk
from tkinter import scrolledtext
from main import KB_PATH, load_knowledge, build_question_keywords, match_question, build_keyword_index, extract_keywords
knowledge = load_knowledge(KB_PATH)
question_keywords = build_question_keywords(knowledge)
keyword_index = build_keyword_index(question_keywords)
history = []
def find_answer(question):
    matched_question = match_question(question, question_keywords, keyword_index)
    show(f"用户问题: {question}")
    if matched_question:
        answer = knowledge[matched_question]
        show(f"匹配到的问题: {matched_question}\n答案: {answer}")
    else:
        show("抱歉，未找到相关答案…请尝试其他问题。")
def show(text):
    chat.config(state="normal")
    chat.insert(tk.END, text + "\n")
    chat.config(state="disabled")
    chat.see(tk.END)

def ask(event=None):
    question = entry.get().strip()
    if not question:
        show("提示：请输入问题！")
        return
    if question.lower() == "退出":
        print("提问记录：", history)
        windows.destroy()
        return
    history.append(question)
    find_answer(question)
    entry.delete(0, tk.END)

#主窗口
windows = tk.Tk()
windows.title("人工智能基础问答系统")
windows.geometry("600x450")
tk.Label(windows, text="请输入您关于人工智能基础的问题:(输入“退出”结束)").pack(pady=8)
bottom = tk.Frame(windows)
bottom.pack(side="bottom", fill="x", padx=10, pady=10)
entry = tk.Entry(bottom)
entry.pack(side="left", fill="x", expand=True, padx=5)
tk.Button(bottom, text="提问", command=ask).pack(side="left", padx=(8,0))
chat=scrolledtext.ScrolledText(windows, wrap="word", state="disabled")
chat.pack(fill="both", expand=True, padx=10, pady=(0,10))
entry.bind("<Return>", ask)
entry.focus()
windows.mainloop()
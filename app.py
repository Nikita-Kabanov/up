"""GUI-приложение для генерации оглавления Markdown с современным интерфейсом."""
import customtkinter as ctk
from tkinter import messagebox
from src.toc_generator import MarkdownTocParser


# Настройка глобальной темы
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class TocApp(ctk.CTk):
    """Графический интерфейс для парсера Markdown."""

    def __init__(self) -> None:
        super().__init__()

        self.title("Markdown ToC Generator")
        self.geometry("1000x700")
        self.minsize(800, 600)
        
        self.parser = MarkdownTocParser()
        self.create_widgets()

    def create_widgets(self) -> None:
        """Создает современные элементы интерфейса."""
        
        # --- ВЕРХНЯЯ ПАНЕЛЬ (Header) ---
        header_frame = ctk.CTkFrame(self, height=60, corner_radius=0)
        header_frame.pack(fill="x", padx=0, pady=0)
        
        title_label = ctk.CTkLabel(
            header_frame, 
            text="📝 Markdown ToC Generator", 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.pack(side="left", padx=20, pady=15)

        # Настройка глубины
        depth_label = ctk.CTkLabel(header_frame, text="Глубина:", font=ctk.CTkFont(size=14))
        depth_label.pack(side="right", padx=(0, 10), pady=15)

        self.depth_var = ctk.StringVar(value="3")
        depth_menu = ctk.CTkOptionMenu(
            header_frame, 
            values=["1", "2", "3", "4", "5", "6"], 
            variable=self.depth_var,
            width=70
        )
        depth_menu.pack(side="right", padx=(0, 20), pady=15)

        # --- ОСНОВНАЯ РАБОЧАЯ ОБЛАСТЬ ---
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=1)
        main_frame.grid_rowconfigure(0, weight=1)

        # --- ЛЕВАЯ ПАНЕЛЬ (Ввод) ---
        left_frame = ctk.CTkFrame(main_frame)
        left_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        # Заголовок и кнопка Вставить (слева)
        left_top_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
        left_top_frame.pack(fill="x", padx=15, pady=(10, 5))
        
        left_label = ctk.CTkLabel(left_top_frame, text="Исходный Markdown", font=ctk.CTkFont(size=16, weight="bold"))
        left_label.pack(side="left")

        paste_btn = ctk.CTkButton(
            left_top_frame, 
            text="📋 Вставить из буфера", 
            command=self.paste_from_clipboard,
            font=ctk.CTkFont(size=12),
            fg_color="#4CAF50", # Зеленая кнопка
            hover_color="#388E3C",
            width=160,
            height=25
        )
        paste_btn.pack(side="right")

        self.input_text = ctk.CTkTextbox(
            left_frame, 
            font=ctk.CTkFont(family="Consolas", size=14),
            wrap="word"
        )
        self.input_text.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # --- ПРАВАЯ ПАНЕЛЬ (Вывод) ---
        right_frame = ctk.CTkFrame(main_frame)
        right_frame.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        right_label = ctk.CTkLabel(right_frame, text="Сгенерированное оглавление", font=ctk.CTkFont(size=16, weight="bold"))
        right_label.pack(anchor="w", padx=15, pady=(10, 5))

        self.output_text = ctk.CTkTextbox(
            right_frame, 
            font=ctk.CTkFont(family="Consolas", size=14),
            wrap="word",
            state="disabled",
            fg_color=("#E0E0E0", "#1E1E1E") 
        )
        self.output_text.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # --- НИЖНЯЯ ПАНЕЛЬ (Кнопки) ---
        bottom_frame = ctk.CTkFrame(self, fg_color="transparent")
        bottom_frame.pack(fill="x", padx=20, pady=(0, 20))

        clear_btn = ctk.CTkButton(
            bottom_frame, text="Очистить всё", command=self.clear_all,
            font=ctk.CTkFont(size=14), fg_color="#555555", hover_color="#333333", width=120
        )
        clear_btn.pack(side="left")

        copy_btn = ctk.CTkButton(
            bottom_frame, text="Копировать результат 📋", command=self.copy_to_clipboard,
            font=ctk.CTkFont(size=14, weight="bold"), fg_color="#2196F3", hover_color="#1976D2", width=180
        )
        copy_btn.pack(side="right", padx=(10, 0))

        generate_btn = ctk.CTkButton(
            bottom_frame, text="Сгенерировать оглавление ➔", command=self.generate_toc,
            font=ctk.CTkFont(size=16, weight="bold"), height=45, corner_radius=10, width=250
        )
        generate_btn.pack(side="right")

        test_text = "# Введение\nТекст.\n## Цели и задачи\n### Подзадача 1\n## Второй раздел"
        self.input_text.insert("1.0", test_text)

    def paste_from_clipboard(self) -> None:
        """Вставляет текст из буфера обмена в левое окно."""
        try:
            text = self.clipboard_get()
            self.input_text.insert("insert", text)
        except Exception:
            messagebox.showwarning("Ошибка", "Буфер обмена пуст или содержит не текст.")

    def generate_toc(self) -> None:
        """Вызывает парсер и выводит результат."""
        markdown_text = self.input_text.get("1.0", "end-1c")
        
        try:
            depth = int(self.depth_var.get())
            toc_result = self.parser.generate_toc(markdown_text, max_depth=depth)

            self.output_text.configure(state="normal")
            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", toc_result)
            self.output_text.configure(state="disabled")
            
        except ValueError as e:
            messagebox.showerror("Ошибка парсера", str(e))

    def copy_to_clipboard(self) -> None:
        """Копирует результат из правого поля в буфер обмена."""
        self.output_text.configure(state="normal")
        text = self.output_text.get("1.0", "end-1c")
        self.output_text.configure(state="disabled")
        
        if text.strip():
            self.clipboard_clear()
            self.clipboard_append(text)
            messagebox.showinfo("Успех", "Оглавление скопировано в буфер обмена!")
        else:
            messagebox.showwarning("Внимание", "Оглавление пустое. Сначала нажмите 'Сгенерировать'.")

    def clear_all(self) -> None:
        """Очищает оба текстовых поля."""
        self.input_text.delete("1.0", "end")
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.configure(state="disabled")


if __name__ == "__main__":
    app = TocApp()
    app.mainloop()
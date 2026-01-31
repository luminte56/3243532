import tkinter as tk
import random
import urllib.request
import io
import threading
from PIL import Image, ImageTk

BLUE = "#0078D7"

class BSOD:
    def __init__(self, root):
        self.root = root
        self.percent = 0
        self.images_loaded = False
        self.first_image = None
        self.second_image = None
        self.third_image = None
        self.image_window = None
        self.image_label = None
        self.x_speed = 5
        self.y_speed = 3
        self.x_pos = 100
        self.y_pos = 100

        root.attributes("-fullscreen", True)
        root.configure(bg=BLUE)
        root.bind("<Escape>", lambda e: root.destroy())

        # :( ниже
        tk.Label(
            root,
            text=":(",
            font=("Segoe UI", 120),
            fg="white",
            bg=BLUE
        ).place(x=90, y=180)

        # основной текст ниже
        self.text = tk.Label(
            root,
            justify="left",
            fg="white",
            bg=BLUE,
            font=("Segoe UI", 22),
            wraplength=1100
        )
        self.text.place(x=100, y=420)

        # мелкий текст ещё ниже
        self.small = tk.Label(
            root,
            justify="left",
            fg="white",
            bg=BLUE,
            font=("Segoe UI", 13)
        )
        self.small.place(x=100, y=690)
        
        self.draw_windows_logo()
        
        # Предзагрузка изображений в отдельном потоке
        threading.Thread(target=self.preload_images, daemon=True).start()
        
        self.update_percent()

    def draw_windows_logo(self):
        canvas = tk.Canvas(self.root, bg=BLUE, highlightthickness=0)
        canvas.place(relx=0.78, rely=0.28, width=260, height=200)

        gap = 12
        size = 90

        canvas.create_rectangle(0, 0, size, size, fill="white", width=0)
        canvas.create_rectangle(size+gap, 0, size*2+gap, size, fill="white", width=0)
        canvas.create_rectangle(0, size+gap, size, size*2+gap, fill="white", width=0)
        canvas.create_rectangle(size+gap, size+gap, size*2+gap, size*2+gap, fill="white", width=0)

    def preload_images(self):
        """Предзагрузка изображений в фоне"""
        try:
            # Загружаем первое изображение
            with urllib.request.urlopen("https://raw.githubusercontent.com/luminte56/3324/main/image.png") as u:
                img_data = io.BytesIO(u.read())
                image = Image.open(img_data)
                screen_width = self.root.winfo_screenwidth()
                screen_height = self.root.winfo_screenheight()
                image = image.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
                self.first_image = ImageTk.PhotoImage(image)
                
            # Загружаем второе изображение
            with urllib.request.urlopen("https://raw.githubusercontent.com/luminte56/1232123/main/WhatsApp%20Image%202026-01-30%20at%2017.15.15.jpeg") as u:
                img_data = io.BytesIO(u.read())
                image = Image.open(img_data)
                image = image.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
                self.second_image = ImageTk.PhotoImage(image)
                
            # Загружаем третье изображение (полный размер)
            with urllib.request.urlopen("https://raw.githubusercontent.com/luminte56/342/main/memchik.ru_terebonka_1769888597.jpg") as u:
                img_data = io.BytesIO(u.read())
                image = Image.open(img_data)
                # Сохраняем оригинальный размер или задаем побольше
                width, height = image.size
                # Если изображение слишком большое, уменьшаем до разумных размеров
                if width > 400 or height > 300:
                    image = image.resize((400, 300), Image.Resampling.LANCZOS)
                self.third_image = ImageTk.PhotoImage(image)
                self.image_width = image.width
                self.image_height = image.height
                
            self.images_loaded = True
            print(f"Изображения успешно загружены. Размер третьего: {self.image_width}x{self.image_height}")
            
        except Exception as e:
            print(f"Ошибка загрузки изображений: {e}")
            self.images_loaded = False

    def show_fullscreen_image(self, image, duration):
        """Показывает полноэкранное изображение"""
        img_window = tk.Toplevel(self.root)
        img_window.attributes("-fullscreen", True)
        img_window.configure(bg="black")
        
        label = tk.Label(img_window, image=image, bg="black")
        label.image = image
        label.pack(fill="both", expand=True)
        
        img_window.after(duration, img_window.destroy)

    def create_jumping_image(self):
        """Создает прыгающее изображение с прозрачным фоном"""
        if not self.image_window and hasattr(self, 'image_width') and hasattr(self, 'image_height'):
            self.image_window = tk.Toplevel(self.root)
            self.image_window.overrideredirect(True)  # Убираем рамки окна
            self.image_window.attributes('-topmost', True)  # Поверх всех окон
            
            # Используем прозрачность вместо прозрачного цвета
            self.image_window.wm_attributes('-alpha', 1.0)  # Полная непрозрачность
            self.image_window.configure(bg='white')
            
            # Создаем Label с изображением
            self.image_label = tk.Label(
                self.image_window, 
                image=self.third_image, 
                bg='white'
            )
            self.image_label.pack()
            
            # Настраиваем геометрию окна под размер изображения
            window_width = self.image_width
            window_height = self.image_height
            
            # Начальная позиция в случайном месте
            screen_width = self.root.winfo_screenwidth()
            screen_height = self.root.winfo_screenheight()
            
            self.x_pos = random.randint(0, max(0, screen_width - window_width))
            self.y_pos = random.randint(0, max(0, screen_height - window_height))
            
            # Случайная начальная скорость
            self.x_speed = random.choice([-6, -5, -4, 4, 5, 6])
            self.y_speed = random.choice([-6, -5, -4, 4, 5, 6])
            
            # Устанавливаем размеры окна и позицию
            self.image_window.geometry(f"{window_width}x{window_height}+{self.x_pos}+{self.y_pos}")
            
            # Прозрачный фон для окна (белый цвет будет прозрачным)
            self.image_window.wm_attributes('-transparentcolor', 'white')
            
            # Запускаем анимацию прыгания
            self.animate_jumping()
        else:
            print(f"Не могу создать прыгающее изображение: image_window={self.image_window}, width={getattr(self, 'image_width', 'N/A')}, height={getattr(self, 'image_height', 'N/A')}")

    def animate_jumping(self):
        """Анимация прыгания изображения"""
        if self.image_window and self.image_window.winfo_exists():
            # Обновляем позицию
            self.x_pos += self.x_speed
            self.y_pos += self.y_speed
            
            # Получаем размеры экрана
            screen_width = self.root.winfo_screenwidth()
            screen_height = self.root.winfo_screenheight()
            
            # Отскок от краев экрана
            if self.x_pos <= 0 or self.x_pos >= screen_width - self.image_width:
                self.x_speed = -self.x_speed
                # Добавляем немного случайности
                self.x_speed += random.uniform(-1, 1)
                
            if self.y_pos <= 0 or self.y_pos >= screen_height - self.image_height:
                self.y_speed = -self.y_speed
                # Добавляем немного случайности
                self.y_speed += random.uniform(-1, 1)
            
            # Ограничиваем максимальную скорость
            self.x_speed = max(-10, min(10, self.x_speed))
            self.y_speed = max(-10, min(10, self.y_speed))
            
            # Обновляем позицию окна
            try:
                self.image_window.geometry(f"{self.image_width}x{self.image_height}+{int(self.x_pos)}+{int(self.y_pos)}")
                
                # Продолжаем анимацию
                self.root.after(30, self.animate_jumping)
            except:
                # Если окно было закрыто, прекращаем анимацию
                pass

    def update_percent(self):
        if self.percent <= 100:
            self.text.config(text=(
                "Your PC ran into a problem and needs to restart. "
                "We're just collecting some error info, and then we'll restart for you.\n\n"
                f"{self.percent}% complete"
            ))

            self.small.config(text=(
                "For more information about this issue and possible fixes, visit https://www.windows.com/stopcode\n"
                "Stop code: CRITICAL_PROCESS_DIED"
            ))

            # Проверяем, достигли ли 10% и изображения загружены
            if self.percent == 10 and self.images_loaded:
                # Показываем первое изображение на 2 секунды
                self.show_fullscreen_image(self.first_image, 2000)
                
                # Через 2 секунды показываем второе изображение на 0.7 секунды
                self.root.after(2000, lambda: self.show_fullscreen_image(self.second_image, 700))
                
                # Через 2.7 секунды создаем прыгающее изображение
                self.root.after(2700, self.create_jumping_image)

            self.percent += random.choice([0, 1, 1, 2])
            self.root.after(random.randint(300, 700), self.update_percent)
        else:
            # Уничтожаем окно с прыгающим изображением перед закрытием
            if self.image_window:
                self.image_window.destroy()
            self.root.after(3000, self.root.destroy())


if __name__ == "__main__":
    root = tk.Tk()
    bsod = BSOD(root)
    root.mainloop()
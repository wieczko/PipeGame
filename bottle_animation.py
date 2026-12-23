# bottle_animation.py
import tkinter as tk
from PIL import Image, ImageDraw, ImageTk
import math
import random
import os
import sys
import urllib.request

class PipeAnimation:
    def __init__(self, size=300):
        self.size = size
        resource_dir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
        self.image_path = os.path.join(resource_dir, "pipe.png")
        self.url = "https://tabakiera.com.pl/img/cms/Lufka%20Hartowana%20-%20Grube%20szk%C5%82o.png"
        self._ensure_image_exists()
        self.processed_img = self._process_image()

    def _ensure_image_exists(self):
        """Pobiera zdjęcie lufki, jeśli go nie ma"""
        if not os.path.exists(self.image_path):
            try:
                opener = urllib.request.build_opener()
                opener.addheaders = [('User-Agent', 'Mozilla/5.0')]
                urllib.request.install_opener(opener)
                urllib.request.urlretrieve(self.url, self.image_path)
            except Exception as e:
                print(f"Błąd pobierania: {e}")

    def _process_image(self):
        """Usuwa białe tło i przygotowuje obraz"""
        try:
            if os.path.exists(self.image_path):
                img = Image.open(self.image_path).convert("RGBA")
                
                # Usuwanie białego tła
                data = img.getdata()
                new_data = []
                for item in data:
                    # Jeśli piksel jest biały/bardzo jasny, zrób go przezroczystym
                    if item[0] > 220 and item[1] > 220 and item[2] > 220:
                        new_data.append((255, 255, 255, 0))
                    else:
                        new_data.append(item)
                img.putdata(new_data)
                
                # Kadrowanie do zawartości
                bbox = img.getbbox()
                if bbox:
                    img = img.crop(bbox)
                
                # Skalowanie
                img.thumbnail((self.size, self.size), Image.Resampling.LANCZOS)
                
                # Umieszczenie na środku przezroczystego płótna
                canvas = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
                offset = ((self.size - img.width) // 2, (self.size - img.height) // 2)
                canvas.paste(img, offset, img)
                return canvas
        except:
            pass
        return self._create_fallback_canvas()

    def _create_fallback_canvas(self):
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        c = self.size // 2
        draw.line([c, c, c, c-80], fill="white", width=10)
        return img

    def get_pipe_image(self, angle=0):
        # Obrót o -90 zamiast +90 sprawia, że druga strona (ustnik) wskazuje górę
        return self.processed_img.rotate(-angle - 90, resample=Image.BICUBIC)

class PipeSpinner(tk.Canvas):
    def __init__(self, parent, players=None, callback=None, size=300, **kwargs):
        super().__init__(parent, highlightthickness=0, **kwargs)
        self.size = size
        self.players = players or []
        self.callback = callback
        self.pipe_anim = PipeAnimation(size)
        self.current_angle = 0
        self.is_spinning = False
        self.photo = None
        self.config(width=size+150, height=size+150)
        self.draw_scene()

    def set_players(self, players):
        self.players = players
        self.draw_scene()

    def draw_scene(self):
        self.delete("all")
        cx, cy = (self.size + 150) // 2, (self.size + 150) // 2
        
        if self.players:
            n = len(self.players)
            radius = self.size // 2 + 40
            for i, name in enumerate(self.players):
                angle_rad = (2 * math.pi * i / n) - (math.pi / 2)
                px = cx + radius * math.cos(angle_rad)
                py = cy + radius * math.sin(angle_rad)
                
                self.create_oval(px-32, py-32, px+32, py+32,
                                 fill="#111111", outline="#C7FCE1", width=3)
                self.create_text(px, py, text=name.upper(), fill="#FFFFFF",
                                 font=("Arial", 11, "bold"), anchor="center",
                                 width=60)

        self.draw_pipe()

    def draw_pipe(self):
        cx, cy = (self.size + 150) // 2, (self.size + 150) // 2
        img = self.pipe_anim.get_pipe_image(self.current_angle)
        self.photo = ImageTk.PhotoImage(img)
        self.delete("pipe")
        self.create_image(cx, cy, image=self.photo, tags="pipe")

    def spin(self):
        if self.is_spinning or not self.players: return
        self.is_spinning = True
        target_idx = random.randint(0, len(self.players) - 1)
        angle_per = 360 / len(self.players)
        final_angle = (target_idx * angle_per) + (360 * 6)
        self._animate(final_angle, 0, 100)

    def _animate(self, target, step, total):
        if step > total:
            self.is_spinning = False
            idx = int((self.current_angle + (360/len(self.players)/2)) % 360 / (360/len(self.players))) % len(self.players)
            if self.callback: self.callback(self.players[idx])
            return
        progress = step / total
        ease = 1 - (1 - progress) ** 3
        self.current_angle = ease * target
        self.draw_pipe()
        self.after(15, self._animate, target, step + 1, total)

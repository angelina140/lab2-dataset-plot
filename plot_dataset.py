"""
Лабораторна робота: відображення точок датасету на координатній площині.

Програма:
  1) зчитує датасет (пари цілих чисел "x y") з текстового файлу;
  2) створює полотно розміром 960x540 пікселів;
  3) малює точки, вважаючи (0; 0) лівим нижнім кутом
     (вісь X спрямована праворуч, вісь Y — вгору);
  4) зберігає результат у графічний файл (PNG).

Бібліотека: Pillow (PIL) — модулі Image та ImageDraw.
Запуск:  python3 plot_dataset.py [вхідний_файл] [вихідний_файл]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

CANVAS_WIDTH = 960
CANVAS_HEIGHT = 540
BACKGROUND = (255, 255, 255)   # білий фон
POINT_COLOR = (0, 0, 0)        # чорні точки


def read_dataset(path):
    """Зчитує файл і повертає список кортежів (x, y) цілих чисел."""
    points = []
    with open(path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            parts = line.split()
            if not parts:
                continue                    # пропускаємо порожні рядки
            if len(parts) != 2:
                print(f"Рядок {line_no} пропущено: {line.strip()!r}")
                continue
            x, y = int(parts[0]), int(parts[1])
            points.append((x, y))
    return points


def to_canvas(x, y):
    """Переводить математичні координати (0;0 — лівий нижній кут, Y вгору)
    в координати зображення (0;0 — лівий верхній кут, Y вниз)."""
    return x, CANVAS_HEIGHT - 1 - y


def draw_points(points):
    """Створює полотно 960x540 і малює на ньому кожну точку одним пікселем."""
    image = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)
    canvas_points = [to_canvas(x, y) for x, y in points
                     if 0 <= x < CANVAS_WIDTH and 0 <= y < CANVAS_HEIGHT]
    draw.point(canvas_points, fill=POINT_COLOR)
    return image, len(canvas_points)


def main():
    here = Path(__file__).resolve().parent
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / "DS7.txt"
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else here / "result.png"

    points = read_dataset(src)
    image, drawn = draw_points(points)
    image.save(dst)
    print(f"Зчитано точок: {len(points)}, відображено: {drawn}")
    print(f"Зображення {CANVAS_WIDTH}x{CANVAS_HEIGHT} збережено у {dst}")


if __name__ == "__main__":
    main()

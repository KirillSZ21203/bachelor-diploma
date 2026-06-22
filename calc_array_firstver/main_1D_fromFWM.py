import numpy as np
import matplotlib.pyplot as plt

path_to_file = r"calc_array_firstver\patch_for_array_rect_1_theta_0_phi_0.txt"
data = np.loadtxt(path_to_file, skiprows=2)
theta = data[:, 0]  # Первый столбец — углы theta
abs_dir = data[:, 2]  # Третий столбец — Abs(Dir.) [dBi]

# Нормировка на максимум
# dn_norm = abs_dir - np.max(abs_dir)


# Построение графика
plt.figure(figsize=(10, 5))
plt.plot(theta, abs_dir, linewidth=2)
plt.xlim(-90, 90)
plt.xticks(np.arange(-90, 90 + 1, 10.0))
plt.ylim(-30, 35)
plt.xlabel("Угол θ (град.)", fontsize=12)
plt.ylabel("Уровень, дБ", fontsize=12)
plt.title("Ненормированная диаграмма направленности (φ=0°)", fontsize=13)
plt.grid(True)
plt.show()

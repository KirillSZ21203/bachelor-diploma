import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import c

from tools import (
    plot_array,
    get_side_lobes,
    calc_F_theta_phi,
    get_directivity_uv,
)
from arraygrid import load_from_tsv

if __name__ == "__main__":
    coord = load_from_tsv(r"calc_array_firstver\main_uv_out_18x18_rect.tsv")

    freq = 10e9  # Частота в Гц (10 ГГц)
    wavelength = c / freq  # Длина волны в метрах

    # Направление фазирования
    theta_0 = 0.0
    phi_0 = 0.0

    # Параметры для построения одномерной ДН
    phi_slice = 0.0  # Срез ДН
    theta_min = -90.0
    theta_max = 90.0
    step_theta = 0.5

    # Создание массива углов theta для построения ДН
    theta = np.arange(theta_min, theta_max + step_theta, step_theta)

    # Создание сетки для расчета ДН
    theta_mesh = np.tile(
        theta, (1, 1)
    ).T  # Копия массива theta, т.к. calc_F_theta_phi работает с 2D матрицами
    phi_mesh = np.ones_like(theta_mesh) * phi_slice

    # Вывод параметров антенной решетки
    print(f"Частота: {freq / 1e9} ГГц")
    print(f"Длина волны: {wavelength / 1e-3} мм")
    print(f"Число элементов: {coord.shape[0]}")
    print(f"Направление фазирования: theta={theta_0} phi={phi_0} град.")
    print(f"Срез ДН при phi={phi_slice} град.")

    # Расчет ДН из координат элементов (tsv-файл)
    F = calc_F_theta_phi(coord, freq, theta_0, phi_0, theta_mesh, phi_mesh)
    F_dB = 10 * np.log10(F)

    # Ограничение минимального значения для визуализации
    F_dB[F_dB < -50] = -50

    # Поиск максимального значения ДН для нормировки
    max_F_dB = np.max(F_dB)
    F_dB_norm = F_dB - max_F_dB

    # Расчет УБЛ для расчетной ДН
    side_lobes = get_side_lobes(F_dB)
    if len(side_lobes) > 1:
        first_lobe = (
            side_lobes[1][2] - side_lobes[0][2]
        )  # Уровень первого БЛ относительно главного
        print(f"УБЛ расчетной ДН: {first_lobe} дБ")

    # Визуализация расположения элементов антенной решетки
    plt.figure(figsize=(10, 6))
    plot_array(coord)
    plt.title(
        f"Расположение элементов антенной решетки, содержащей ({coord.shape[0]} элементов)"
    )

    # Создаем фигуру для сравнительного графика
    plt.figure(figsize=(12, 8))

    # Строим расчетную ДН
    plt.plot(theta, F_dB, "b-", linewidth=2)
    plt.xticks(np.arange(-90, 90 + 1, 10.0))
    plt.grid(True)
    plt.xlabel("Угол θ, град.", fontsize=12)
    plt.ylabel("Ненормированная ДН, дБ", fontsize=12)
    plt.title(
        f"Диаграмма направленности при φ={phi_slice}°\n"
        f"(направление фазирования: θ₀={theta_0}°, φ₀={phi_0}°)",
        fontsize=14,
    )
    plt.xlim([theta_min, theta_max])
    plt.ylim([-50, 0])

    """
    # Линия, указывающая направление фазирования
    if theta_min <= theta_0 <= theta_max:
        plt.axvline(x=theta_0, color='g', linestyle='--', 
                   label=f'Направление фазирования θ₀={theta_0}°')
    """

    plt.tight_layout()
    plt.show()

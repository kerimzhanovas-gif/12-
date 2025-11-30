import tkinter as tk
import sounddevice as sd
from scipy.io.wavfile import write
from scipy.fft import rfft, rfftfreq
import numpy as np
import threading

fs = 44100
duration = 3
audio_data = None

def record_audio():
    status.config(text="Идёт запись...")
    def rec():
        global audio_data
        audio_data = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='float32')
        sd.wait()
        status.config(text="Запись завершена")
    threading.Thread(target=rec).start()

def analyze_audio():
    if audio_data is None:
        status.config(text="Нет данных")
        return

    s = audio_data.flatten()
    N = len(s)
    spectrum = np.abs(rfft(s))
    freqs = rfftfreq(N, 1/fs)

    peak = freqs[np.argmax(spectrum)]

    if 400 <= peak <= 850:
        status.config(text="Опознано: КОШКА (мяу)")
    elif 250 <= peak <= 600:
        status.config(text="Опознано: СОБАКА (гав)")
    else:
        status.config(text="Неизвестный звук")

def save_audio():
    if audio_data is not None:
        write("record.wav", fs, (audio_data * 32767).astype(np.int16))
        status.config(text="Файл сохранён")

window = tk.Tk()
window.title("Диктофон")
window.geometry("330x260")
window.configure(bg="#ffb6c1")

btn_record = tk.Button(window, text="Записать", font=("Arial", 14),
                       bg="#ff69b4", fg="white", activebackground="#ff85c2",
                       command=record_audio)
btn_record.pack(pady=15)

btn_analyze = tk.Button(window, text="Определить животное", font=("Arial", 14),
                        bg="#ff8fbf", fg="white", activebackground="#ffb6d9",
                        command=analyze_audio)
btn_analyze.pack(pady=10)

btn_save = tk.Button(window, text="Сохранить запись", font=("Arial", 14),
                     bg="#ff9dcf", fg="white", activebackground="#ffc7e6",
                     command=save_audio)
btn_save.pack(pady=10)

status = tk.Label(window, text="", bg="#ffb6c1",
                  font=("Arial", 13), fg="#a80059")
status.pack(pady=15)

window.mainloop()
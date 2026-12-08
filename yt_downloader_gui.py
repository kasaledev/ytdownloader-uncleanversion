import tkinter as tk
from tkinter import ttk, messagebox
import yt_dlp

def progress_hook(d):
    if d['status'] == 'downloading':
        percent = float(d['_percent_str'].replace('%', '').strip())
        progress_var.set(percent)
        progress_bar.update()
        status_label.config(text="📥 Downloading... " + d['_percent_str'])
    elif d['status'] == 'finished':
        status_label.config(text="✅ Download complete!")

def download_video():
    url = url_entry.get()
    is_audio = audio_var.get()

    if not url:
        messagebox.showerror("Missing URL", "Please enter a YouTube video link.")
        return

    # Reset progress bar
    progress_var.set(0)
    progress_bar.update()

    ydl_opts = {
        'progress_hooks': [progress_hook],
        'outtmpl': 'Downloads/%(title)s.%(ext)s'
    }

    if is_audio:
        ydl_opts.update({
            'format': 'bestaudio',
            'extractaudio': True,
            'audioformat': 'mp3',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    else:
        ydl_opts.update({
            'format': 'bv[height<=480]+ba/best[height<=480]',
            'merge_output_format': 'mp4',
            'postprocessors': [{
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp4',
            }],
        })

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        messagebox.showerror("Error", str(e))

def toggle_dark_mode():
    if dark_mode_var.get():
        app.configure(bg="#1e1e1e")
        style.configure("TLabel", background="#1e1e1e", foreground="#ffffff")
        style.configure("TEntry", fieldbackground="#333333", foreground="#ffffff")
        style.configure("TButton", background="#444444", foreground="#ffffff")
    else:
        app.configure(bg="#f5f5f5")
        style.configure("TLabel", background="#f5f5f5", foreground="#000000")
        style.configure("TEntry", fieldbackground="#ffffff", foreground="#000000")
        style.configure("TButton", background="#e0e0e0", foreground="#000000")

# ========== GUI SETUP ==========
app = tk.Tk()
app.title("🎬 YouTube Downloader Pro")
app.geometry("520x350")
app.configure(bg="#f5f5f5")

# Styles
style = ttk.Style(app)
style.theme_use("clam")
style.configure("TLabel", font=("Segoe UI", 11), background="#f5f5f5")
style.configure("TButton", font=("Segoe UI", 10), padding=6)
style.configure("TEntry", font=("Segoe UI", 10), padding=5)

# URL input
ttk.Label(app, text="📥 Enter YouTube Video URL:").pack(pady=(20, 5))
url_entry = ttk.Entry(app, width=60)
url_entry.pack(ipady=4, pady=5)

# Audio-only checkbox
audio_var = tk.BooleanVar()
ttk.Checkbutton(app, text="🎵 Audio Only (MP3)", variable=audio_var).pack(pady=5)

# Download button
ttk.Button(app, text="⬇️ Start Download", command=download_video).pack(pady=15)

# Progress bar
progress_var = tk.DoubleVar()
progress_bar = ttk.Progressbar(app, length=400, variable=progress_var, maximum=100)
progress_bar.pack(pady=5)

# Status
status_label = ttk.Label(app, text="", foreground="#007acc")
status_label.pack()

# Dark mode toggle
dark_mode_var = tk.BooleanVar()
ttk.Checkbutton(app, text="🌙 Dark Mode", variable=dark_mode_var, command=toggle_dark_mode).pack(pady=10)

# Run app
app.mainloop()

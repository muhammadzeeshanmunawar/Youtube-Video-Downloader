import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox
from pytube import YouTube
import os

# ------------------- Download Function -------------------
def download_video():
    url = url_entry.get().strip()
    choice = choice_var.get()
    download_path = path_label.cget("text")

    if not url:
        messagebox.showerror("Error", "Please enter a YouTube URL.")
        return
    if download_path == "No folder selected":
        messagebox.showerror("Error", "Please select a download folder.")
        return

    try:
        yt = YouTube(url, on_progress_callback=on_progress)

        status_label.config(text=f"Downloading: {yt.title}", bootstyle="info")
        root.update_idletasks()

        if choice == "Video":
            stream = yt.streams.get_highest_resolution()
            stream.download(output_path=download_path)
            status_label.config(text="✅ Video downloaded successfully!", bootstyle="success")

        elif choice == "Audio":
            stream = yt.streams.filter(only_audio=True).first()
            out_file = stream.download(output_path=download_path)
            base, ext = os.path.splitext(out_file)
            new_file = base + ".mp3"
            os.rename(out_file, new_file)
            status_label.config(text="✅ Audio downloaded successfully as MP3!", bootstyle="success")

        else:
            messagebox.showerror("Error", "Please select Video or Audio.")

    except Exception as e:
        status_label.config(text=f"⚠️ Error: {str(e)}", bootstyle="danger")


def choose_folder():
    folder = filedialog.askdirectory()
    if folder:
        path_label.config(text=folder, bootstyle="info")

# ------------------- Progress Bar -------------------
def on_progress(stream, chunk, bytes_remaining):
    total_size = stream.filesize
    bytes_downloaded = total_size - bytes_remaining
    percentage = int((bytes_downloaded / total_size) * 100)
    progress_bar["value"] = percentage
    progress_label.config(text=f"{percentage}%")
    root.update_idletasks()

# ------------------- GUI -------------------
root = ttk.Window(themename="cosmo")  # Modern Windows 11-like theme

root.title("YouTube Downloader")
root.geometry("550x420")
root.resizable(False, False)

# Title
title_label = ttk.Label(root, text="📥 YouTube Downloader", font=("Segoe UI", 18, "bold"), bootstyle="primary")
title_label.pack(pady=15)

# URL input
ttk.Label(root, text="YouTube URL:", font=("Segoe UI", 12, "bold")).pack(pady=5)
url_entry = ttk.Entry(root, width=50, font=("Segoe UI", 11))
url_entry.pack(pady=5, ipady=4)

# Choice (Video/Audio)
choice_var = ttk.StringVar(value="Video")
frame = ttk.Frame(root)
frame.pack(pady=5)
ttk.Radiobutton(frame, text="🎞 Video", variable=choice_var, value="Video", bootstyle="primary").pack(side="left", padx=15)
ttk.Radiobutton(frame, text="🎵 Audio (MP3)", variable=choice_var, value="Audio", bootstyle="primary").pack(side="left", padx=15)

# Folder selection button
ttk.Button(root, text="📂 Choose Download Folder", command=choose_folder, bootstyle="info-outline", width=25).pack(pady=5)
path_label = ttk.Label(root, text="No folder selected", bootstyle="secondary", font=("Segoe UI", 10))
path_label.pack(pady=5)

# Progress bar
progress_bar = ttk.Progressbar(root, orient="horizontal", length=400, mode="determinate", bootstyle="success-striped")
progress_bar.pack(pady=10)
progress_label = ttk.Label(root, text="", bootstyle="secondary", font=("Segoe UI", 10, "bold"))
progress_label.pack()

# ✅ Download button (working now)
download_btn = ttk.Button(
    root,
    text="⬇ Download",
    command=download_video,
    bootstyle="success",
    width=20
)
download_btn.pack(pady=15)

# Status label
status_label = ttk.Label(root, text="", font=("Segoe UI", 11, "bold"))
status_label.pack(pady=5)

root.mainloop()

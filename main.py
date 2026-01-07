import flet as ft
import yt_dlp
import os
import threading

def main(page: ft.Page):
    # Configuración adaptable
    page.title = "YT Downloader"
    page.theme_mode = "dark"
    page.padding = 20
    # En Android el tamaño se ajusta solo

    url_input = ft.TextField(label="Link de YouTube", prefix_icon="link")
    texto_estado = ft.Text("Listo para descargar", color="grey")
    barra = ft.ProgressBar(visible=False, color="red")

    def hook(d):
        if d['status'] == 'downloading':
            try:
                p = d.get('_percent_str', '0%')
                texto_estado.value = f"Descargando: {p}"
                page.update()
            except:
                pass
        if d['status'] == 'finished':
            texto_estado.value = "Guardando archivo..."
            page.update()

    def descargar(e):
        link = url_input.value
        if not link: return
        
        texto_estado.value = "Iniciando..."
        barra.visible = True
        btn.disabled = True
        page.update()

        def tarea():
            try:
                # Configuración para Android (Guardar en carpeta pública)
                path_descargas = "/storage/emulated/0/Download"
                
                ydl_opts = {
                    'format': 'best[ext=mp4]', # Solo MP4 (sin unir audio para evitar error de ffmpeg)
                    'outtmpl': f'{path_descargas}/%(title)s.%(ext)s', 
                    'progress_hooks': [hook],
                    'quiet': True,
                    'nocheckcertificate': True
                }
                
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.download([link])
                
                texto_estado.value = "✅ ¡Guardado en Descargas!"
                texto_estado.color = "green"
            except Exception as ex:
                texto_estado.value = f"Error: {ex}"
                texto_estado.color = "red"
            
            barra.visible = False
            btn.disabled = False
            page.update()

        threading.Thread(target=tarea).start()

    btn = ft.ElevatedButton("Descargar Video", on_click=descargar, bgcolor="red", color="white")
    
    page.add(
        ft.Text("YT Downloader Android", size=24, weight="bold"),
        url_input, 
        btn, 
        barra, 
        texto_estado
    )

ft.app(target=main)
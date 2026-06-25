# -*- coding: utf-8 -*-
import flet as ft
import random
import asyncio
import math

# --- 1. Definición de Datos de Clima Simulados ---
WEATHER_DATA = {
    "Madrid, ES": {
        "state": "Mayormente Soleado",
        "temp": "26",
        "h_temp": "28",
        "l_temp": "18",
        "icon": ft.Icons.WB_SUNNY_ROUNDED,
        "gradient_colors": ["#dc2626", "#f97316", "#fbbf24", "#fb923c", "#dc2626", "#991b1b"],
        "hourly_icons": [ft.Icons.WB_SUNNY, ft.Icons.WB_SUNNY, ft.Icons.CLOUD_QUEUE, ft.Icons.CLOUD, ft.Icons.THUNDERSTORM],
        "has_animated_bg": True,
        "effect_type": "fire"
    },
    "Londres, UK": {
        "state": "Lluvia Fuerte",
        "temp": "12",
        "h_temp": "14",
        "l_temp": "8",
        "icon": ft.Icons.WATER_DROP,
        "gradient_colors": ["#0f172a", "#1e293b", "#334155"],
        "hourly_icons": [ft.Icons.WATER_DROP, ft.Icons.WATER_DROP, ft.Icons.WATER_DROP_OUTLINED, ft.Icons.CLOUD, ft.Icons.WATER_DROP_OUTLINED],
        "has_animated_bg": True,
        "effect_type": "rain"
    },
    "Berlín, DE": {
        "state": "Cielo Nublado",
        "temp": "18",
        "h_temp": "20",
        "l_temp": "15",
        "icon": ft.Icons.CLOUD,
        "gradient_colors": ["#94a3b8", "#64748b", "#334155"],
        "hourly_icons": [ft.Icons.CLOUD, ft.Icons.CLOUD_QUEUE, ft.Icons.CLOUD, ft.Icons.CLOUD, ft.Icons.CLOUD],
        "has_animated_bg": True,
        "effect_type": "clouds"
    },
}

glass_color = ft.Colors.with_opacity(0.2, ft.Colors.WHITE)
secondary_text_color = ft.Colors.with_opacity(0.8, ft.Colors.WHITE)

def main(page: ft.Page):
    # --- 2. Configuración de la Ventana ---
    page.title = "WeatherPro"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.window.width = 430
    page.window.height = 900
    page.window.resizable = True
    page.window.maximizable = False
    page.bgcolor = ft.Colors.BLACK

    # Variables de Control
    app_container = ft.Container(expand=True)
    
    # Contenedor para efectos de fondo animados
    liquid_container = ft.Stack(
        width=430,
        height=900,
        controls=[]
    )
    

    
    main_icon = ft.Icon(size=80)
    main_temp_text = ft.Text(size=70, color=ft.Colors.WHITE, weight=ft.FontWeight.W_200, height=1.2)
    main_state_text = ft.Text(size=18, color=ft.Colors.WHITE, weight=ft.FontWeight.W_500)
    h_temp_text = ft.Text(color=secondary_text_color, size=14)
    l_temp_text = ft.Text(color=secondary_text_color, size=14)
    hourly_cards_row = ft.Row(spacing=10)

    bg_animation_active = False
    animation_time = 0
    current_effect = "none"

    # Crear blobs para efectos líquidos
    liquid_blobs = []
    for i in range(35):  # Aumentado para más densidad visual
        blob = ft.Container(
            width=430,
            height=900,
            blur=ft.Blur(25, 25, ft.BlurTileMode.CLAMP)  # Menos blur para más definición
        )
        liquid_blobs.append(blob)
        liquid_container.controls.append(blob)



    # --- Animación de fondo líquido ---
    async def animate_background_loop():
        nonlocal bg_animation_active, animation_time, current_effect
        
        # Colores de fuego para Madrid
        flame_colors = [
            ["#ffeb3b", "#fdd835", "#fbc02d", "#f9a825"],
            ["#ffa726", "#ff9800", "#fb8c00", "#f57c00"],
            ["#ff5722", "#f4511e", "#e64a19", "#d84315"],
            ["#ef5350", "#e53935", "#d32f2f", "#c62828"],
            ["#ffeb3b", "#ff9800", "#ff5722", "#e53935"],
        ]
        
        # Colores de lluvia fuerte: azules y tonalidades muy oscuras (sin brillo)
        water_colors = [
            ["#0a1628", "#0f172a", "#1e293b", "#334155"],  # Azul marino muy oscuro
            ["#0c1e3a", "#172554", "#1e3a8a", "#1e40af"],  # Azul oscuro profundo
            ["#0f172a", "#1e293b", "#334155", "#475569"],  # Gris azulado oscuro
            ["#020617", "#0c1e3a", "#172554", "#1e3a8a"],  # Casi negro azulado
            ["#1e293b", "#334155", "#475569", "#64748b"],  # Gris pizarra oscuro
        ]
        
        # Colores de nubes: grises suaves y plateados
        cloud_colors = [
            ["#cbd5e1", "#94a3b8", "#64748b", "#475569"],  # Gris claro a medio
            ["#e2e8f0", "#cbd5e1", "#94a3b8", "#64748b"],  # Gris muy claro
            ["#94a3b8", "#64748b", "#475569", "#334155"],  # Gris medio a oscuro
            ["#f1f5f9", "#e2e8f0", "#cbd5e1", "#94a3b8"],  # Casi blanco a gris
            ["#64748b", "#475569", "#334155", "#1e293b"],  # Gris oscuro
        ]
        
        while bg_animation_active:
            animation_time += 0.008  # Movimiento más lento y suave
            
            if current_effect == "fire":
                colors_set = flame_colors
            elif current_effect == "rain":
                colors_set = water_colors
            else:  # clouds
                colors_set = cloud_colors
            
            for idx, blob in enumerate(liquid_blobs):
                if current_effect == "fire":
                    # Efecto de fuego ascendente
                    speed = 0.4 + (idx * 0.02)
                    phase = idx * 0.5
                    
                    x_pos = -1.0 + ((idx % 8) * 0.25) + math.sin(animation_time * speed + phase) * 0.1
                    y_base = 1.5 - ((animation_time * speed + phase) % 4.0)
                    y_pos = y_base + math.cos(animation_time * (speed * 0.8) + phase * 1.5) * 0.15
                    
                    flicker = (math.sin(animation_time * (speed * 2) + phase * 2) + 1) / 2
                    blob.opacity = 0.5 + (flicker * 0.3)
                    
                    distance_from_bottom = abs(y_pos - 1.5)
                    size = 1.3 - (distance_from_bottom * 0.25) + (flicker * 0.15)
                    size = max(0.6, size)
                    
                    color_set_idx = idx % len(colors_set)
                    colors = colors_set[color_set_idx]
                    
                    blob.gradient = ft.RadialGradient(
                        center=ft.Alignment(x_pos, y_pos),
                        radius=size,
                        colors=[
                            colors[0],
                            colors[1],
                            colors[2],
                            colors[3],
                            ft.Colors.with_opacity(0, colors[3]),
                        ],
                        stops=[0.0, 0.25, 0.5, 0.75, 1.0],
                    )
                
                elif current_effect == "rain":
                    # Efecto de llamaradas oscuras (como fuego pero en azul oscuro)
                    speed = 0.35 + (idx * 0.018)
                    phase = idx * 0.6
                    
                    # Movimiento ascendente como llamas
                    x_pos = -1.0 + ((idx % 7) * 0.3) + math.sin(animation_time * speed + phase) * 0.12
                    
                    # Posición Y: sube desde abajo (como llamaradas)
                    y_base = 1.8 - ((animation_time * speed + phase) % 4.5)
                    y_pos = y_base + math.cos(animation_time * (speed * 0.9) + phase * 1.8) * 0.18
                    
                    # Parpadeo/ondulación de las llamaradas
                    flicker1 = (math.sin(animation_time * (speed * 2.2) + phase * 2.5) + 1) / 2
                    flicker2 = (math.cos(animation_time * (speed * 1.7) + phase * 3) + 1) / 2
                    flicker = (flicker1 + flicker2) / 2
                    
                    blob.opacity = 0.5 + (flicker * 0.35)
                    
                    # Tamaño variable según distancia del "origen" (más grande cerca del origen)
                    distance_from_bottom = abs(y_pos - 1.8)
                    base_size = 1.5 - (distance_from_bottom * 0.22)
                    size = base_size + (flicker * 0.25)
                    size = max(0.7, size)
                    
                    # Seleccionar colores oscuros
                    color_set_idx = idx % len(colors_set)
                    colors = colors_set[color_set_idx]
                    
                    # Gradiente radial tipo llamarada (más intenso en centro, se desvanece)
                    blob.gradient = ft.RadialGradient(
                        center=ft.Alignment(x_pos, y_pos),
                        radius=size,
                        colors=[
                            colors[0],  # Centro oscuro
                            colors[1],
                            colors[2],
                            colors[3],
                            ft.Colors.with_opacity(0.4, colors[3]),
                            ft.Colors.with_opacity(0, colors[3]),
                        ],
                        stops=[0.0, 0.25, 0.5, 0.75, 0.9, 1.0],
                    )
                
                elif current_effect == "clouds":
                    # Efecto de llamaradas suaves tipo nubes ascendentes
                    speed = 0.25 + (idx * 0.012)
                    phase = idx * 0.7
                    
                    # Movimiento ascendente lento como nubes elevándose
                    x_pos = -1.1 + ((idx % 6) * 0.35) + math.sin(animation_time * speed + phase) * 0.15
                    
                    # Posición Y: sube lentamente desde abajo
                    y_base = 1.6 - ((animation_time * speed * 0.4 + phase) % 5.0)
                    y_pos = y_base + math.cos(animation_time * (speed * 0.7) + phase * 2.2) * 0.25
                    
                    # Ondulación suave de nubes
                    wave1 = (math.sin(animation_time * (speed * 1.8) + phase * 2) + 1) / 2
                    wave2 = (math.cos(animation_time * (speed * 1.3) + phase * 2.8) + 1) / 2
                    wave = (wave1 + wave2) / 2
                    
                    blob.opacity = 0.45 + (wave * 0.3)
                    
                    # Tamaño variable - nubes más grandes y esponjosas
                    distance_from_bottom = abs(y_pos - 1.6)
                    base_size = 1.7 - (distance_from_bottom * 0.18)
                    size = base_size + (wave * 0.35)
                    size = max(0.8, size)
                    
                    # Seleccionar colores de nubes
                    color_set_idx = idx % len(colors_set)
                    colors = colors_set[color_set_idx]
                    
                    # Gradiente radial suave tipo nube
                    blob.gradient = ft.RadialGradient(
                        center=ft.Alignment(x_pos, y_pos),
                        radius=size,
                        colors=[
                            colors[0],  # Centro más claro
                            colors[1],
                            colors[2],
                            colors[3],
                            ft.Colors.with_opacity(0.5, colors[3]),
                            ft.Colors.with_opacity(0, colors[3]),
                        ],
                        stops=[0.0, 0.3, 0.55, 0.75, 0.88, 1.0],
                    )
            
            page.update()
            await asyncio.sleep(0.035)  # Actualización más rápida

    # --- 4. Funciones de Actualización de UI ---
    def create_hourly_card(time, icon, temp, is_active=False):
        bg = "#2563eb" if is_active else ft.Colors.with_opacity(0.1, ft.Colors.WHITE)
        return ft.Container(
            width=70, height=110,
            bgcolor=bg,
            border_radius=20,
            padding=10,
            border=ft.border.all(1, ft.Colors.with_opacity(0.1, ft.Colors.WHITE)) if not is_active else None,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(time, color=ft.Colors.WHITE, size=12),
                    ft.Icon(icon, color=ft.Colors.WHITE, size=24),
                    ft.Text(temp, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=13),
                ]
            )
        )

    def update_hourly_forecast(icon_list):
        hourly_cards_row.controls.clear()
        hourly_cards_row.controls.extend([ft.Container(width=10)])
        
        temps = ["26", "27", "26", "25", "22"]
        times = ["Ahora", "13:00", "14:00", "15:00", "16:00"]
        
        for i, icon in enumerate(icon_list):
             hourly_cards_row.controls.append(
                 create_hourly_card(times[i], icon, f"{temps[i]}\u00B0", i == 0)
             )
        hourly_cards_row.controls.append(ft.Container(width=10))
        
    def create_daily_row(day, icon, min_t, max_t):
        return ft.Container(
            padding=ft.padding.all(12),
            bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.WHITE),
            border_radius=20,
            margin=ft.margin.only(bottom=8),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text(day, color=ft.Colors.WHITE, width=70, weight=ft.FontWeight.W_500, size=14),
                    ft.Icon(icon, color="#93c5fd", size=22),
                    ft.Row(
                        controls=[
                            ft.Text(min_t, color=secondary_text_color, size=14),
                            ft.Text(max_t, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=14),
                        ],
                        width=70,
                        alignment=ft.MainAxisAlignment.END,
                        spacing=12
                    )
                ]
            )
        )

    def change_city(e):
        nonlocal bg_animation_active, animation_time, current_effect
        city_name = location_dropdown.value
        data = WEATHER_DATA.get(city_name)
        
        if data:
            effect_type = data.get("effect_type", "none")
            
            if data.get("has_animated_bg", False):
                # Activar animación de fondo
                app_container.gradient = None
                app_container.bgcolor = "#0a0a0a"
                
                animation_time = 0
                current_effect = effect_type
                
                if not bg_animation_active:
                    bg_animation_active = True
                    page.run_task(animate_background_loop)
            else:
                # Desactivar animaciones
                bg_animation_active = False
                current_effect = "none"
                for blob in liquid_blobs:
                    blob.opacity = 0
                
                app_container.gradient = ft.LinearGradient(
                    begin=ft.alignment.top_center,
                    end=ft.alignment.bottom_center,
                    colors=data["gradient_colors"],
                )
                app_container.bgcolor = None
            
            main_icon.name = data["icon"]
            main_temp_text.value = f'{data["temp"]}\u00B0'
            main_state_text.value = data["state"]
            h_temp_text.value = f'H: {data["h_temp"]}\u00B0'
            l_temp_text.value = f'L: {data["l_temp"]}\u00B0'
            
            update_hourly_forecast(data["hourly_icons"])

            page.update()

    # --- 5. Componentes de UI Fijos ---
    location_dropdown = ft.Dropdown(
        options=[
            ft.dropdown.Option("Madrid, ES"),
            ft.dropdown.Option("Londres, UK"),
            ft.dropdown.Option("Berlín, DE"),
        ],
        width=150,
        value="Madrid, ES",
        border_radius=10,
        border_color=ft.Colors.with_opacity(0.2, ft.Colors.WHITE),
        focused_border_color=ft.Colors.WHITE,
        content_padding=ft.padding.only(left=8, right=8, top=2, bottom=2),
        text_style=ft.TextStyle(color=ft.Colors.WHITE, size=14, weight=ft.FontWeight.W_600),
        on_change=change_city
    )
    
    header = ft.Container(
        padding=ft.padding.only(left=20, right=20, top=20, bottom=15),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(
                            ft.Icons.WB_SUNNY,
                            color="#fbbf24",
                            size=26
                        ),
                        ft.Text(
                            "WeatherPro",
                            color=ft.Colors.WHITE,
                            size=18,
                            weight=ft.FontWeight.BOLD
                        )
                    ]
                ),
                location_dropdown,
            ]
        )
    )

    main_weather = ft.Container(
        padding=ft.padding.symmetric(vertical=15),
        alignment=ft.alignment.center,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
            controls=[
                main_icon,
                main_temp_text,
                ft.Container(height=5),
                main_state_text,
                ft.Container(height=5),
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=15,
                    controls=[
                        h_temp_text,
                        l_temp_text,
                    ]
                )
            ]
        )
    )

    def create_stat_item(icon, label, value):
        return ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=2,
            controls=[
                ft.Icon(icon, color=secondary_text_color, size=18),
                ft.Text(label, color=secondary_text_color, size=11),
                ft.Text(value, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=13),
            ]
        )

    divider = ft.Container(width=1, height=30, bgcolor=ft.Colors.with_opacity(0.2, ft.Colors.WHITE))

    stats_grid = ft.Container(
        margin=ft.margin.symmetric(horizontal=20, vertical=15),
        padding=12,
        bgcolor=glass_color,
        border_radius=25,
        border=ft.border.all(1, ft.Colors.with_opacity(0.1, ft.Colors.WHITE)),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_EVENLY,
            controls=[
                create_stat_item(ft.Icons.AIR, "Viento", "12 km/h"),
                divider,
                create_stat_item(ft.Icons.WATER_DROP_OUTLINED, "Humedad", "48%"),
                divider,
                create_stat_item(ft.Icons.UMBRELLA_OUTLINED, "Lluvia", "10%"),
            ]
        )
    )

    hourly_forecast_section = ft.Column(
        spacing=10,
        controls=[
            ft.Container(
                padding=ft.padding.symmetric(horizontal=25),
                margin=ft.margin.only(bottom=10),
                content=ft.Text("Hoy", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=16)
            ),
            hourly_cards_row
        ]
    )

    weekly_forecast = ft.Container(
        padding=ft.padding.only(left=20, right=20, top=25, bottom=15),
        content=ft.Column(
            controls=[
                ft.Container(
                    padding=ft.padding.symmetric(horizontal=5),
                    margin=ft.margin.only(bottom=10),
                    content=ft.Text("Próximos 3 Días", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=16)
                ),
                create_daily_row("Mañana", ft.Icons.WATER_DROP, "18\u00B0", "24\u00B0"),
                create_daily_row("Viernes", ft.Icons.WB_SUNNY, "19\u00B0", "27\u00B0"),
                create_daily_row("Sábado", ft.Icons.CLOUD, "20\u00B0", "25\u00B0"),
            ]
        )
    )

    # --- 6. Ensamblaje con Stack ---
    content_column = ft.Column(
        spacing=0,
        controls=[
            header,
            main_weather,
            stats_grid,
            hourly_forecast_section,
            weekly_forecast,
            ft.Container(height=30)
        ]
    )
    
    app_container.content = ft.Stack(
        controls=[
            liquid_container,     # Fondo de agua en movimiento
            content_column,       # Contenido principal
        ]
    )

    page.add(app_container)
    
    change_city(None)

ft.app(target=main)
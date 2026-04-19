import flet as ft
import asyncio
import os
from ai_service import AIService
from audio_recorder import recorder

# --- BRIGHTNESS & BRANDING ---
PRIMARY_EMERALD = "#01411C"
ACCENT_GOLD = "#D4AF37"
BG_CHARCOAL = "#121212"
GLASS_OPACITY = 0.1

STRINGS = {
    "EN": {
        "title": "Muawin",
        "subtitle": "Pakistan Digital Authority | AI Intelligence",
        "new_record": "Capture New Idea",
        "recent_meetings": "Recent Captures",
        "start_recording": "Start Recording",
        "stop_recording": "Analyzing Idea...",
        "recording_active": "Recording in Progress...",
        "summary": "Executive Summary",
        "decisions": "Key Decisions",
        "actions": "Action Items",
        "transcript": "Meeting Transcript",
        "lang_toggle": "اردو",
    },
    "UR": {
        "title": "معاون",
        "subtitle": "پاکستان ڈیجیٹل اتھارٹی | اے آئی انٹیلی جنس",
        "new_record": "نیا آئیڈیا ریکارڈ کریں",
        "recent_meetings": "حالیہ ریکارڈنگز",
        "start_recording": "ریکارڈنگ شروع کریں",
        "stop_recording": "تجزیہ ہو رہا ہے...",
        "recording_active": "ریکارڈنگ جاری ہے...",
        "summary": "خلاصہ",
        "decisions": "اہم فیصلے",
        "actions": "اہداف",
        "transcript": "میٹنگ کی تفصیلات",
        "lang_toggle": "English",
    }
}

def safe_icon(name, fallback=ft.Icons.QUESTION_MARK):
    try:
        return getattr(ft.Icons, name)
    except (AttributeError, KeyError):
        return fallback

async def muawin_app(page: ft.Page):
    page.title = "Muawin — AI Meeting Assistant"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 40
    page.window_width = 1100
    page.window_height = 800
    page.window_resizable = False
    
    # State
    current_lang = "EN"

    def get_str(key):
        return STRINGS[current_lang][key]

    # --- UI COMPONENTS ---
    def create_card(title, subtitle, status):
        return ft.Container(
            content=ft.Column([
                ft.Text(title, size=18, weight=ft.FontWeight.BOLD),
                ft.Text(subtitle, size=14, color=ft.Colors.GREY_400),
                ft.Row([
                    ft.Container(
                        content=ft.Text(status, size=10, color=ft.Colors.WHITE),
                        bgcolor=PRIMARY_EMERALD,
                        padding=ft.Padding.only(left=8, right=8, top=4, bottom=4),
                        border_radius=4
                    )
                ], alignment=ft.MainAxisAlignment.END)
            ]),
            padding=20,
            bgcolor=ft.Colors.with_opacity(GLASS_OPACITY, ft.Colors.WHITE),
            border_radius=12,
            width=300,
        )

    content_area = ft.Column(expand=True, spacing=30)

    async def show_dashboard(e=None):
        content_area.controls.clear()
        content_area.controls.append(
            ft.Row([
                ft.Text(get_str("recent_meetings"), size=24, weight=ft.FontWeight.BOLD),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
        )
        grid = ft.Row([
            create_card("Energy Policy Review", "Apr 7, 2026", "RESTRICTED"),
            create_card("IT Infrastructure", "Apr 6, 2026", "INTERNAL"),
            create_card("Resource Allocation", "Apr 4, 2026", "T3 CONFIDENTIAL"),
        ], wrap=True, spacing=20)
        content_area.controls.append(grid)
        
        content_area.controls.append(
            ft.Container(
                content=ft.Row([
                    ft.Icon(safe_icon("MIC"), color=ft.Colors.WHITE),
                    ft.Text(get_str("new_record"), weight=ft.FontWeight.BOLD)
                ], alignment=ft.MainAxisAlignment.CENTER),
                bgcolor=PRIMARY_EMERALD,
                padding=20,
                border_radius=12,
                on_click=show_recorder,
                alignment=ft.Alignment.CENTER
            )
        )
        page.update()

    async def show_recorder(e=None):
        content_area.controls.clear()
        mic_icon = ft.Icon(safe_icon("MIC_ROUNDED"), size=100, color=PRIMARY_EMERALD)
        status_text = ft.Text(get_str("start_recording"), size=20, weight=ft.FontWeight.BOLD)
        
        async def on_rec_click(e):
            if not recorder.is_recording:
                recorder.start()
                status_text.value = get_str("recording_active")
                mic_icon.color = ft.Colors.RED_600
                page.update()
            else:
                status_text.value = get_str("stop_recording")
                mic_icon.color = ft.Colors.AMBER_600
                page.update()
                audio_path = recorder.stop()
                result = AIService.generate_notes(audio_path)
                await show_result(result)

        content_area.controls.append(
            ft.Container(
                content=ft.Column([
                    ft.Container(
                        content=mic_icon,
                        padding=50,
                        shape=ft.BoxShape.CIRCLE,
                        border=ft.Border.all(2, PRIMARY_EMERALD),
                        on_click=on_rec_click,
                    ),
                    ft.Container(height=20),
                    status_text,
                    ft.Text("Capture institutional memory with live AI analysis", color=ft.Colors.GREY_500)
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                alignment=ft.Alignment.CENTER,
                expand=True
            )
        )
        page.update()

    async def show_result(result):
        is_error = result.get("source") == "ERROR"
        content_area.controls.clear()
        content_area.controls.append(
            ft.Row([
                ft.Row([
                    ft.Text(result.get("summary", "Analysis")[:30] + "...", size=24, weight=ft.FontWeight.BOLD),
                    ft.Container(
                        content=ft.Text(result.get("source", "UNKNOWN"), size=10, weight=ft.FontWeight.BOLD),
                        bgcolor=ft.Colors.GREEN_700 if not is_error else ft.Colors.RED_700,
                        padding=ft.Padding.symmetric(horizontal=8, vertical=4),
                        border_radius=4
                    )
                ], spacing=10),
                ft.Container(
                    content=ft.Text(result.get("classification", "INTERNAL"), size=12),
                    bgcolor=ACCENT_GOLD if not is_error else ft.Colors.GREY_700,
                    padding=5,
                    border_radius=4
                )
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
        )
        
        content_area.controls.append(
            ft.Column([
                ft.Text(get_str("summary"), size=18, weight=ft.FontWeight.BOLD, color=PRIMARY_EMERALD if not is_error else ft.Colors.RED_400),
                ft.Text(result.get("summary", "No summary generated."), size=16, color=ft.Colors.GREY_300 if not is_error else ft.Colors.RED_200),
            ])
        )

        content_area.controls.append(
            ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Icon(safe_icon("NOTES"), size=18, color=ACCENT_GOLD),
                        ft.Text(get_str("transcript"), size=18, weight=ft.FontWeight.BOLD, color=ACCENT_GOLD),
                    ]),
                    ft.Container(
                        content=ft.Text(result.get("transcript", "Transcription unavailable."), size=14, color=ft.Colors.GREY_400, italic=True),
                        bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.WHITE),
                        padding=15,
                        border_radius=8,
                    )
                ]),
            )
        )
        
        cols = ft.Row([
            ft.Column([
                ft.Text(get_str("decisions"), size=18, weight=ft.FontWeight.BOLD, color=PRIMARY_EMERALD),
                *[ft.Row([ft.Icon(safe_icon("CHECK_CIRCLE"), size=16, color=ACCENT_GOLD), ft.Text(d, width=350)]) for d in result.get("decisions", [])]
            ], expand=True),
            ft.Column([
                ft.Text(get_str("actions"), size=18, weight=ft.FontWeight.BOLD, color=PRIMARY_EMERALD),
                *[ft.Row([ft.Icon(safe_icon("PUSH_PIN"), size=16, color=ft.Colors.RED_400), ft.Text(f"{a['task']} ({a['assignee']})", width=350)]) for a in result.get("action_items", [])]
            ], expand=True),
        ], vertical_alignment=ft.CrossAxisAlignment.START)
        
        content_area.controls.append(cols)
        content_area.controls.append(
            ft.Row([
                ft.Button("Save & Return", icon=safe_icon("SAVE"), on_click=show_dashboard, bgcolor=PRIMARY_EMERALD, color=ft.Colors.WHITE),
                ft.TextButton("Discard", on_click=show_dashboard)
            ])
        )
        page.update()

    async def toggle_lang(e):
        nonlocal current_lang
        current_lang = "UR" if current_lang == "EN" else "EN"
        lang_btn.text = get_str("lang_toggle")
        title_txt.value = get_str("title")
        subtitle_txt.value = get_str("subtitle")
        await show_dashboard()
        page.update()

    title_txt = ft.Text(get_str("title"), size=32, weight=ft.FontWeight.BOLD)
    subtitle_txt = ft.Text(get_str("subtitle"), size=14, color=ft.Colors.GREY_400)
    lang_btn = ft.TextButton(get_str("lang_toggle"), on_click=toggle_lang)
    
    header = ft.Row([
        ft.Column([title_txt, subtitle_txt]),
        ft.Row([
            ft.Container(
                content=ft.Row([
                    ft.Container(width=8, height=8, bgcolor=ft.Colors.GREEN_400, border_radius=4),
                    ft.Text("NATIVE OFFLINE ENGINE ACTIVE", size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_400)
                ], spacing=5),
                padding=ft.Padding.all(8),
                border=ft.Border.all(1, ft.Colors.with_opacity(0.2, ft.Colors.GREEN_400)),
                border_radius=8,
            ),
            lang_btn
        ], spacing=20)
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    page.add(header, ft.Divider(height=40, color=ft.Colors.with_opacity(0.1, ft.Colors.WHITE)), content_area)
    await show_dashboard()

if __name__ == "__main__":
    ft.run(muawin_app)

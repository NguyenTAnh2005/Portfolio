from datetime import datetime, timezone, timedelta

vie_tz = timezone(timedelta(hours=7))
list_achieves = [
    {
        "title": "Academic Excellence Award 2024–2025",
        "desc": "Recognized for outstanding academic performance and learning attitude during the 2024-2025 academic year.",
        "achieved_at": datetime(month=11, day=16, year=2025, tzinfo=vie_tz),
        "img_url": "https://res.cloudinary.com/df5mtvzkn/image/upload/v1785836962/Portfolio/Achievements/2024-2025-academic-year_amqh4e.jpg",
        "img_public_id": "Portfolio/Achievements/2024-2025-academic-year_amqh4e"
    },
    {
        "title": "Five Good Student Award (University Level) 2024–2025",
        "desc": "Awarded for excellence in academics, ethics, physical fitness, volunteering, and community engagement — recognizing well-rounded achievement beyond the classroom.",
        "achieved_at": datetime(month=3, day=24, year=2026, tzinfo=vie_tz),
        "img_url": "https://res.cloudinary.com/df5mtvzkn/image/upload/v1785836962/Portfolio/Achievements/five-good-student_fzz1gx.jpg",
        "img_public_id": "Portfolio/Achievements/five-good-student_fzz1gx"
    },
    {
        "title": "Runner-up, IT Faculty Chess Tournament",
        "desc": "Competed in the chess event at the IT Faculty Sports Festival and advanced to the final. Lost a close match 1.5–2.5, including a 5-minute blitz tiebreaker where, despite holding the advantage, I ran out of time. Finished as runner-up.",
        "achieved_at": datetime(month=6, day=19, year=2026, tzinfo=vie_tz),
        "img_url": "https://res.cloudinary.com/df5mtvzkn/image/upload/v1785836962/Portfolio/Achievements/it-faculty-chess-tournament_cj1dpg.jpg",
        "img_public_id": "Portfolio/Achievements/it-faculty-chess-tournament_cj1dpg"
    }
]
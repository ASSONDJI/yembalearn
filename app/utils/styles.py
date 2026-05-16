CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');

* { font-family: 'Nunito', sans-serif !important; box-sizing: border-box; }
.main, .block-container {
    background: #f0f4f8 !important;
    padding-top: 1rem !important;
    max-width: 1200px !important;
}

/* HERO */
.hero {
    background: linear-gradient(135deg, #58CC02 0%, #1CB0F6 100%);
    border-radius: 20px; padding: 48px 32px;
    text-align: center; color: white; margin-bottom: 28px;
    box-shadow: 0 8px 32px rgba(88,204,2,0.2);
}
.hero h1 { font-size: 2.8em; font-weight: 900; margin: 0; }
.hero p  { font-size: 1.1em; opacity: 0.9; margin-top: 8px; font-weight: 600; }

/* STAT CARD */
.stat-card {
    background: white; border-radius: 16px; padding: 24px 16px;
    text-align: center; box-shadow: 0 4px 16px rgba(0,0,0,0.07);
    border-bottom: 5px solid #58CC02; height: 100%;
}
.stat-number { font-size: 2.4em; font-weight: 900; color: #58CC02; line-height: 1; }
.stat-label  { font-size: 0.8em; color: #999; font-weight: 700;
               text-transform: uppercase; letter-spacing: 1px; margin-top: 6px; }

/* SECTION TITLE */
.section-title {
    font-size: 1.4em; font-weight: 800; color: #1A1A1A;
    margin: 24px 0 12px; border-left: 5px solid #58CC02;
    padding-left: 12px; line-height: 1.3;
}

/* WORD CARD */
.word-card {
    background: white; border-radius: 16px; padding: 20px 24px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.06);
    border-left: 5px solid #58CC02; height: 100%;
    display: flex; flex-direction: column; justify-content: center;
}
.word-yemba { font-size: 1.8em; font-weight: 900; color: #1A1A1A; line-height: 1.2; }
.word-phon  { font-size: 0.9em; color: #1CB0F6; font-weight: 600; margin-top: 4px; }
.word-fr    { font-size: 1em; color: #444; margin-top: 8px; font-weight: 700; }
.word-en    { font-size: 0.9em; color: #999; margin-top: 2px; }
.word-theme { display:inline-block; background:#f0f4f8; color:#666;
              padding:3px 10px; border-radius:8px; font-size:0.78em;
              font-weight:700; margin-top:8px; }

/* IMAGE */
.img-wrapper {
    border-radius: 16px; overflow: hidden;
    box-shadow: 0 4px 16px rgba(0,0,0,0.10);
    height: 200px; width: 100%;
    object-fit: cover; display: block;
}

/* LESSON CARD */
.lesson-card {
    background: white; border-radius: 16px; padding: 18px 14px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.07);
    border-top: 4px solid #58CC02; text-align: center;
    transition: transform 0.15s;
}
.lesson-card:hover { transform: translateY(-2px); }
.lesson-title { font-size: 0.95em; font-weight: 800; color: #1A1A1A; }
.lesson-count { font-size: 0.8em; color: #58CC02; font-weight: 700; margin-top: 3px; }

/* QUIZ */
.quiz-box {
    background: white; border-radius: 20px; padding: 32px 28px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.08); text-align: center;
}
.quiz-label { font-size: 0.8em; color: #aaa; font-weight: 700;
              text-transform: uppercase; letter-spacing: 2px; margin-bottom: 10px; }
.quiz-word  { font-size: 2.8em; font-weight: 900; color: #1A1A1A; line-height: 1.1; }
.quiz-sub   { font-size: 1em; color: #666; font-weight: 600; margin-top: 6px; }

/* FEEDBACK */
.feedback-ok {
    background: #D7FFB8; border: 2.5px solid #58CC02; border-radius: 16px;
    padding: 20px 24px; text-align: center; margin-top: 16px;
}
.feedback-ok h3   { color: #3a8c00; font-size: 1.4em; font-weight: 900; margin: 0; }
.feedback-ok p    { color: #58CC02; font-weight: 700; margin: 4px 0 0; font-size:0.95em; }

.feedback-ko {
    background: #FFD6D6; border: 2.5px solid #FF4B4B; border-radius: 16px;
    padding: 20px 24px; text-align: center; margin-top: 16px;
}
.feedback-ko h3   { color: #c00; font-size: 1.4em; font-weight: 900; margin: 0; }
.feedback-ko p    { color: #FF4B4B; font-weight: 700; margin: 4px 0 0; font-size:0.95em; }

/* PROGRESS */
.prog-wrap { margin: 12px 0; }
.prog-info { display:flex; justify-content:space-between;
             font-size:0.85em; font-weight:700; color:#aaa; margin-bottom:5px; }
.prog-bg   { background:#e8e8e8; border-radius:20px; height:12px; overflow:hidden; }
.prog-fg   { background:linear-gradient(90deg,#58CC02,#1CB0F6);
             border-radius:20px; height:12px; transition:width 0.3s; }

/* STREAK */
.streak {
    background: linear-gradient(135deg,#FF9600,#FFD600);
    border-radius: 12px; padding: 12px 20px; text-align: center;
    color: white; font-weight: 800; font-size: 1em; margin: 10px 0;
}

/* COMPLETION */
.done-card {
    background: linear-gradient(135deg,#58CC02,#1CB0F6);
    border-radius: 20px; padding: 40px 32px; text-align: center; color: white;
    box-shadow: 0 8px 28px rgba(88,204,2,0.25);
}
.done-card h2 { font-size: 2em; font-weight: 900; margin: 0; }
.done-card p  { font-size: 1em; opacity: 0.9; margin-top: 8px; }

/* FILL BLANK */
.fill-box {
    background: white; border-radius: 20px; padding: 28px 24px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.07); text-align: center;
}
.fill-sentence { font-size: 1.4em; font-weight: 700; color:#1A1A1A; line-height:1.9; }
.blank { display:inline-block; min-width:100px; border-bottom:3px solid #58CC02;
         color:#58CC02; font-weight:900; padding:0 8px; }

/* BADGES */
.badge-D { background:#D7FFB8;color:#3a8c00;padding:4px 14px;
           border-radius:20px;font-weight:800;font-size:0.85em; }
.badge-M { background:#FFF0B3;color:#b36b00;padding:4px 14px;
           border-radius:20px;font-weight:800;font-size:0.85em; }
.badge-A { background:#FFD6D6;color:#c00;padding:4px 14px;
           border-radius:20px;font-weight:800;font-size:0.85em; }

/* SIDEBAR */
section[data-testid="stSidebar"] { background:#111827 !important; }
section[data-testid="stSidebar"] * { color:white !important; }
section[data-testid="stSidebar"] .stRadio label { font-size:1em; font-weight:700; }

/* RESPONSIVE */
@media (max-width: 768px) {
    .hero h1 { font-size: 2em; }
    .word-yemba { font-size: 1.4em; }
    .quiz-word  { font-size: 2em; }
    .stat-number { font-size: 1.8em; }
}
</style>
"""

# הסוכנת שלי

| קובץ | מה יש בו | לשנות? |
|---|---|---|
| `brain.py` | איך הסוכנת חושבת ומדברת: הפרומפטים | **כן, זה הלב** |
| `questions.json` | שאלות השאלון | רשות. הדף והפרומפט מתעדכנים לבד. כל שאלה היא חובה, חוץ משאלה עם `"optional": true`. בחירה עם `"ask"` דורשת גם משפט |
| `rules.py` | משפטים מוכנים למקרה שה-LLM לא עונה | רשות |
| `quiz.html`, `knit.js`, `robots.js` | דף השאלון והעיצוב הסרוג | רשות |
| `arena_url.txt` | כתובת הזירה | המורה ממלאת לפני ה-Fork |
| `resident_agent.py` | תקשורת A2A, הצפנה ובדיקת הגבולות | לא צריך |
| `agent_config.json` | דמות לדוגמה. **לא לכתוב כאן פרטים אמיתיים**, הריפו ציבורי | לא |

## פריסה ב-Vercel
1. Fork לריפו, ואז Add New Project ← ייבוא ה-Fork.
2. **Root Directory: `student-agent`**.
3. Environment Variables: `AGENT_TOKEN` (סיסמה ארוכה שאת ממציאה) ומפתח AI אחד: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY` או `GEMINI_API_KEY`.
4. Deploy, ופותחים את הכתובת שקיבלת. השאלון מחכה שם.

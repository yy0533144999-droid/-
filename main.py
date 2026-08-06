import os
import requests
import sys

# המפתח שלך ל-XAI (גרוק)
API_KEY = "xai-cJOc8oKdHLjGqmniSZoLFcyeuii9g31WXdsDBjkZr3NPRMp7XUutdWTT4bkGIPanWIaOLSuX0BdYJ0RD"
BASE_URL = "https://api.x.ai/v1"

def clean_and_punctuate_text(input_text):
    headers = {"Authorization": f"Bearer {API_KEY}"}
    print("שולח את הנתונים למודל גרוק לצורך ניקוד, פיסוק ועריכה...")

    chat_url = f"{BASE_URL}/chat/completions"
    prompt = (
        "אתה עורך לשוני ונקדן מקצועי. לפניך טקסט גולמי שהתקבל מתמלול אודיו בעברית. "
        "תקן את שגיאות הכתיב, הוסף סימני פיסוק מלאים, חלק לפסקאות, והוסף ניקוד מדויק. "
        "החזר אך ורק את הטקסט המתוקן ללא הערות נוספות.\n\n"
        f"הטקסט לטיפול:\n{input_text}"
    )

    payload = {
        "model": "grok-beta",
        "messages": [
            {"role": "system", "content": "אתה עוזר מומחה לעיבוד טקסט בעברית, נקדן ועורך לשוני."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.3
    }

    try:
        response = requests.post(chat_url, json=payload, headers=headers)
        if response.status_code == 200:
            final_text = response.json()['choices'][0]['message']['content']
            
            output_file = "output_transcript.txt"
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(final_text)
            
            print("\n--- תוצאה סופית נשמרה בהצלחה ---")
            print(output_file)
            return final_text
        else:
            print(f"שגיאת API: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"אירעה שגיאה: {e}")
        return None

if __name__ == "__main__":
    # בדיקה האם המשתמש סיפק קובץ טקסט עם מילים גולמיות
    if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
        file_path = sys.argv[1]
        with open(file_path, "r", encoding="utf-8") as f:
            raw_data = f.read()
    else:
        # טקסט ברירת מחדל לבדיקה ראשונית
        raw_data = "שלום כאן נציג השירות רציתי לדעת האם קיבלת את ההודעה ששלחתי אתמול בקשר למערכת הטלפונית"

    clean_and_punctuate_text(raw_data)

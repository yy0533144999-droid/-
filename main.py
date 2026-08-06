import os
import requests
import sys

# המפתח שלך
API_KEY = "xai-cJOc8oKdHLjGqmniSZoLFcyeuii9g31WXdsDBjkZr3NPRMp7XUutdWTT4bkGIPanWIaOLSuX0BdYJ0RD"
BASE_URL = "https://api.x.ai/v1"

def process_audio_and_punctuate(audio_file_path):
    if not os.path.exists(audio_file_path):
        print(f"שגיאה: הקובץ '{audio_file_path}' לא נמצא.")
        input("לחץ Enter כדי לצאת...")
        return

    headers = {"Authorization": f"Bearer {API_KEY}"}

    print("מעבד את הקובץ ושולח למודל גרוק...")
    
    # טקסט לבדיקה (בהמשך נחבר את מנוע התמלול המלא)
    raw_transcript = "שלום לכולם היום נדבר על פיתוח תוכנות ואיך אפשר לעשות את זה בצורה חכמה ומהירה"

    chat_url = f"{BASE_URL}/chat/completions"
    prompt = (
        "אתה עורך לשוני ונקדן מקצועי. לפניך טקסט גולמי שהתקבל מתמלול אודיו בעברית. "
        "תקן את שגיאות הכתיב, הוסף סימני פיסוק מלאים, חלק לפסקאות, והוסף ניקוד. "
        f"הנה הטקסט:\n\n{raw_transcript}"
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
            
            print("\n--- תוצאה סופית ---")
            print(final_text)
            print(f"\nהקובץ נשמר בהצלחה ב: {output_file}")
        else:
            print(f"שגיאת API: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"אירעה שגיאה: {e}")
    
    input("\nלחץ Enter כדי לצאת...")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_to_process = sys.argv[1]
    else:
        file_to_process = "sample.mp3"
        
    process_audio_and_punctuate(file_to_process)

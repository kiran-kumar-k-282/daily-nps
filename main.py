import requests

# మీ టెలిగ్రామ్ బాట్ వివరాలు ఇక్కడ మార్చండి
TELEGRAM_BOT_TOKEN = '9184799578:AAHqe-kfxPcfN4y3qXV8fXW23qK2MO8AFwY'
CHAT_ID = '6115268506'


def get_nse_data():
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Accept-Language': 'en-US,en;q=0.5',
    })
    
    url = 'https://www.nseindia.com/api/live-market'
    try:
        # First request to establish session cookies
        session.get('https://www.nseindia.com')
        
        response = session.get(url)
        if response.status_code == 200:
            # ఇక్కడ డేటాను ప్రాసెస్ చేసి ముఖ్యమైన సమాచారం తీయాలి
            return "డేటా విజయవంతంగా సేకరించబడింది."
        else:
            return f"డేటా పొందడంలో సమస్య వచ్చింది. Status: {response.status_code}"
    except Exception as e:
        return f"లోపం జరిగింది: {e}"

def send_telegram_message(message):
    api_url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
    payload = {
        'chat_id': CHAT_ID,
        'text': message
    }
    requests.post(api_url, data=payload)

def main():
    nse_message = get_nse_data()
    send_telegram_message(nse_message)

if __name__ == '__main__':
    main()

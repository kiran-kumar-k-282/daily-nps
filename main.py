import requests

# మీ టెలిగ్రామ్ బాట్ వివరాలు ఇక్కడ మార్చండి
TELEGRAM_BOT_TOKEN = '9184799578:AAHqe-kfxPcfN4y3qXV8fXW23qK2MO8AFwY'
CHAT_ID = '6115268506'


def get_nse_data():
    # ఇది ఒక ఉదాహరణ URL, NSE నుండి డేటా పొందడానికి సరైన API ఎండ్‌పాయింట్ వాడాలి
    url = 'https://www.nseindia.com/api/live-market'

    headers = {
        'User-Agent': 'Mozilla/5.0'
    }

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return "డేటా సేకరించబడింది."  # ఇక్కడ మీ ప్రాసెసింగ్ లాజిక్ ఉంటుంది
        else:
            return "డేటా పొందడంలో సమస్య వచ్చింది."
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

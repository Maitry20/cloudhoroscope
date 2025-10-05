import json
from datetime import datetime

def lambda_handler(event, context):
    # Get name and DOB from event
    name = event.get('name', 'Cloud User')
    dob = event.get('dob', '2000-01-01')

    # Determine zodiac sign
    zodiac_sign = get_zodiac_sign(dob)

    # Generate fun cloud horoscope
    horoscope = generate_cloud_horoscope(name, zodiac_sign)

    # Return JSON response
    return {
        'statusCode': 200,
        'body': json.dumps({
            'name': name,
            'sign': zodiac_sign,
            'horoscope': horoscope
        })
    }

def get_zodiac_sign(dob):
    """Determine zodiac sign from date of birth (YYYY-MM-DD)."""
    date = datetime.strptime(dob, "%Y-%m-%d")
    day = date.day
    month = date.month

    signs = [
        ("Capricorn", (12, 22), (1, 19)),
        ("Aquarius", (1, 20), (2, 18)),
        ("Pisces", (2, 19), (3, 20)),
        ("Aries", (3, 21), (4, 19)),
        ("Taurus", (4, 20), (5, 20)),
        ("Gemini", (5, 21), (6, 20)),
        ("Cancer", (6, 21), (7, 22)),
        ("Leo", (7, 23), (8, 22)),
        ("Virgo", (8, 23), (9, 22)),
        ("Libra", (9, 23), (10, 22)),
        ("Scorpio", (10, 23), (11, 21)),
        ("Sagittarius", (11, 22), (12, 21)),
    ]

    for sign, start, end in signs:
        if (month == start[0] and day >= start[1]) or (month == end[0] and day <= end[1]):
            return sign

    return "Unknown"

def generate_cloud_horoscope(name, sign):
    """Generate a fun cloud-related horoscope."""
    messages = {
        "Aries": f"Hey {name}, your EC2 instances are scaling with fiery passion — just don't overrun your budget!",
        "Taurus": f"{name}, your stability rivals an S3 bucket — grounded yet endlessly expanding.",
        "Gemini": f"{name}, your dual nature is like multi-AZ deployment — always available, never boring.",
        "Cancer": f"{name}, you’re cozy like an Elastic Beanstalk environment — nurturing yet dynamic.",
        "Leo": f"{name}, you shine brighter than a new AWS region announcement — bold and unstoppable.",
        "Virgo": f"{name}, your attention to detail is like IAM policies — precise and secure.",
        "Libra": f"Hey {name}, your Libra energy is scaling like an EC2 cluster — balanced yet powerful.",
        "Scorpio": f"{name}, you’re deep like CloudWatch logs — mysterious and insightful.",
        "Sagittarius": f"{name}, you roam the clouds like CloudFront — adventurous and fast.",
        "Capricorn": f"{name}, your ambition is like an auto-scaling group — always reaching higher.",
        "Aquarius": f"{name}, you innovate like Lambda functions — serverless and spontaneous.",
        "Pisces": f"{name}, you flow through life like AWS Data Streams — intuitive and connected.",
    }

    return messages.get(sign, f"{name}, your cloud vibes are unclassified but definitely high-availability!")


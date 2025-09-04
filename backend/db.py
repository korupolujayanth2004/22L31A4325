from collections import defaultdict
from datetime import datetime, timedelta
import random
import string

class Storage:
    def __init__(self):
        self.urls = {}
        self.clicks = defaultdict(list)

    def new_shortcode(self, length=6):
        while True:
            code = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
            if code not in self.urls:
                return code

    def save_url(self, original_url, validity=30, shortcode=None):
        now = datetime.utcnow()
        expiry = now + timedelta(minutes=validity)
        if shortcode and shortcode in self.urls:
            return None
        if not shortcode:
            shortcode = self.new_shortcode()
        self.urls[shortcode] = {
            "url": original_url,
            "created": now,
            "expiry": expiry
        }
        return shortcode, expiry

    def get_url(self, shortcode):
        return self.urls.get(shortcode)

    def record_click(self, shortcode, referrer, geo):
        self.clicks[shortcode].append({
            "timestamp": datetime.utcnow().isoformat(),
            "referrer": referrer,
            "geo": geo
        })

    def get_stats(self, shortcode):
        if shortcode not in self.urls:
            return None
        data = self.urls[shortcode]
        return {
            "totalClicks": len(self.clicks[shortcode]),
            "originalUrl": data["url"],
            "createdAt": data["created"].isoformat(),
            "expiry": data["expiry"].isoformat(),
            "clickDetails": self.clicks[shortcode]
        }
